# Railway에 올리기 (claude.ai 커스텀 커넥터용)

사내 사용자가 claude.ai에서 G2B MCP를 쓰도록 Railway에 상시 실행 서버로 올리는 방법입니다. 서버 코드는 Vercel 배포와 같은 앱(`g2b_mcp.remote`)이고, 시작 방식만 다릅니다. Vercel 배포는 `docs/deploy-vercel.md`를 보세요.

> 이 문서의 Railway 쪽 내용(지역, 요금, 약관)은 작성 시점에 공식 문서로 확인하지 못했습니다. 배포 전에 [Railway 문서](https://docs.railway.com)에서 다시 확인하세요.

## 구성

- `railway.json`: 기존 `Dockerfile`로 빌드하고 `python -m g2b_mcp.remote`로 시작하며 헬스체크는 `/healthz`입니다. 공개 카탈로그용 `Dockerfile`의 `CMD`는 바꾸지 않았습니다.
- **주의(2026-12 실제 배포에서 확인):** 새로 만든 서비스는 이 `railway.json`을 읽지 않았습니다(Railway가 Config as Code를 더 이상 권장하지 않는다고 표시합니다). 그대로 두면 `Dockerfile`의 `CMD`인 **인증 없는 공개 카탈로그 서버**가 뜨고 `/healthz`가 404입니다. 아래 4-1처럼 서비스 설정 화면에 직접 입력하세요.
- 인스턴스는 1개로 고정(`numReplicas: 1`)입니다. 요청 제한 카운터가 프로세스 메모리에 있기 때문입니다.
- 포트는 Railway가 주입하는 `PORT`를 앱이 읽고, `HOST`는 `Dockerfile`의 `0.0.0.0`을 씁니다.

## 배포 순서

1. 비밀값 만들기 (로컬에서):

   ```bash
   python3 scripts/generate_remote_secrets.py
   ```

   출력된 `G2B_AUTH_SECRET`과 사용자별 접속 코드(`G2B_ACCESS_CODES`)를 따로 보관하세요. 저장소에 커밋하면 안 됩니다.
2. Railway에서 **New Project → Deploy from GitHub repo**로 `han-nakta/g2b-mcp`를 연결합니다. 브랜치는 배포할 브랜치(예: `main`)를 고르세요.
3. 서비스 **Settings → Networking → Generate Domain**으로 공개 도메인(`*.up.railway.app`)을 만듭니다. 도메인이 있어야 아래 URL 변수를 채울 수 있습니다.
4. **Variables**에 넣습니다.

   | 변수 | 값 |
   | --- | --- |
   | `G2B_AUTH_SECRET` | 1단계에서 만든 32자 이상 문자열 |
   | `G2B_ACCESS_CODES` | `이름:코드,이름:코드` |
   | `G2B_SERVICE_KEY` | 공공데이터포털 서비스 키(없으면 카탈로그 도구만 동작) |
   | `G2B_PUBLIC_URL` | `https://<생성된 도메인>` (생략하면 Railway가 주입하는 `RAILWAY_PUBLIC_DOMAIN`을 씁니다) |
   | `UPSTASH_REDIS_REST_URL`, `UPSTASH_REDIS_REST_TOKEN` | 선택. 재시작해도 유지되는 호출 한도 카운터 |

   한도 값(`G2B_LIMIT_*`)의 기본값은 Vercel Hobby 사용량에 맞춘 것입니다. Railway에서는 서비스 키의 호출 한도와 Railway 크레딧을 기준으로 다시 정하세요(`src/g2b_mcp/remote_limits.py`의 `LimitConfig` 참고).
4-1. 서비스 **Settings**에서 입력합니다.
   - Deploy → **Custom Start Command**: `python -m g2b_mcp.remote`
   - Deploy → **Healthcheck Path**: `/healthz`
   - Networking → 도메인의 **Target port**: Railway가 주입하는 `PORT` 값(실제 배포에서는 `8080`). 처음에 공개 카탈로그 서버가 떠 있으면 도메인이 8000으로 잡혀서 502가 납니다. 앱 로그의 `Uvicorn running on http://0.0.0.0:<포트>` 값과 맞추세요.
   - 지역은 **Southeast Asia (Singapore)**를 고릅니다.
5. 배포가 끝나면 확인합니다.

   ```bash
   curl https://<도메인>/healthz
   ```

   `{"status":"ok", ...}`가 나오고, `live_lookups`가 `true`(서비스 키 설정 시)인지 봅니다. `limit_store`가 `memory`이면 재시작 때 카운터가 0으로 돌아갑니다.
6. claude.ai **설정 → 커넥터 → 커스텀 커넥터 추가**에 `https://<도메인>/mcp`를 넣고, 로그인 화면에서 본인 접속 코드를 입력합니다.

## 꼭 확인할 것

- **지역:** Railway에는 서울 지역이 없는 것으로 알고 있습니다(가까운 곳은 싱가포르). 해외 IP에서 조달청/공공데이터포털 API가 정상 응답하고 지연이 괜찮은지, 배포 후 실제 조회 1건으로 확인하세요. 응답이 막히거나 느리면 이 방식은 맞지 않습니다.
- **재시작과 한도:** Upstash 없이 쓰면 재배포나 재시작 때 호출 카운터가 초기화됩니다. 공유 서비스 키를 쓰면 Upstash 설정을 권합니다.
- **Vercel과 병행:** 도메인마다 OAuth 발급자 URL이 달라서 claude.ai 커넥터는 각각 따로 등록해야 합니다. 같은 서비스 키를 쓰면 호출 한도를 함께 씁니다.
- **접속 코드 회수:** `G2B_ACCESS_CODES`에서 해당 사람을 지우면 그 사람의 토큰이 바로 막힙니다. 전체 토큰을 무효화하려면 `G2B_AUTH_EPOCH` 값을 바꾸세요.
- **비용과 약관:** Railway 요금제와 상업적 사용 조건은 직접 확인하세요.
