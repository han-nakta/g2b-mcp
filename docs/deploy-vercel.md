# Vercel 배포 가이드 (사내 시범 운영)

사내 사용자가 claude.ai 웹에서 G2B MCP를 쓰도록 Vercel 무료(Hobby) 플랜에 올리는 방법입니다.
공용 키 1개로 실시간 조회를 제공하고, 접속은 사람별 접속 코드(OAuth)로 제한하며, 사용량은 Vercel 무료 플랜 한도 안에 들도록 제한합니다.

## 구성

```text
claude.ai (웹)  --OAuth--> Vercel 함수 (api/index.py)  --공용 키--> apis.data.go.kr
                              |  접속 코드 확인, 사용량 제한
                              +--> Upstash Redis (사용량 카운터, 선택)
```

- 서버는 이 리포의 `g2b_mcp.remote`입니다. 로컬 사용(`g2b-mcp --mode stdio`)에는 영향이 없습니다.
- OAuth는 데이터베이스 없이 서명된 토큰으로 동작합니다(`G2B_AUTH_SECRET`으로 서명). 로그인 화면에서 접속 코드를 입력하면 그 코드의 주인 이름이 사용자로 기록됩니다.
- 공용 키(`G2B_SERVICE_KEY`)는 서버 환경변수에만 있고 응답에 나가지 않습니다.

## 1. 준비

1. Vercel 계정과 이 리포(GitHub)를 연결합니다.
2. (권장) Vercel Marketplace에서 **Upstash Redis** 무료 플랜을 프로젝트에 연결합니다. 하루·한 달 전체 한도를 여러 서버 인스턴스에 걸쳐 정확히 세려면 필요합니다. 연결하면 `KV_REST_API_URL`, `KV_REST_API_TOKEN`(또는 `UPSTASH_REDIS_REST_*`)이 자동으로 들어갑니다. 연결하지 않으면 한도가 인스턴스별로만 적용됩니다.
3. 접속 코드와 서명 비밀키를 만듭니다. 값은 화면에만 출력되고 파일로 저장되지 않습니다.

```bash
python3 scripts/generate_remote_secrets.py hong kim lee
```

출력된 `G2B_AUTH_SECRET=...`, `G2B_ACCESS_CODES=...` 두 줄을 아래 환경변수로 넣습니다. 이름(hong, kim, lee)은 사용 로그에 남는 라벨이고, 한 사람에 코드 하나를 줍니다. 코드를 여러 사람이 같이 쓰면 사용자별 한도와 개별 차단이 의미가 없어집니다.

## 2. 환경변수 (Vercel 프로젝트 설정 > Environment Variables)

| 이름 | 필수 | 설명 |
|---|---|---|
| `G2B_SERVICE_KEY` | 필수 | 공용 공공데이터포털 인증키(Decoding 키). 없으면 카탈로그 도구만 동작합니다 |
| `G2B_AUTH_SECRET` | 필수 | 서명 비밀키(32자 이상). 바꾸면 모든 접속이 끊깁니다 |
| `G2B_ACCESS_CODES` | 필수 | `이름:코드,이름:코드` 형식. 코드는 12자 이상이고 서로 달라야 합니다 |
| `G2B_PUBLIC_URL` | 권장 | `https://<프로덕션 도메인>`. 없으면 Vercel이 넣어 주는 프로덕션 URL을 씁니다 |
| `G2B_LIMIT_USER_PER_MINUTE` | 선택 | 사용자별 분당 한도(units). 기본 20 |
| `G2B_LIMIT_USER_PER_DAY` | 선택 | 사용자별 일 한도. 기본 200 |
| `G2B_LIMIT_GLOBAL_PER_DAY` | 선택 | 전체 일 한도. 기본 1,500 |
| `G2B_LIMIT_GLOBAL_PER_MONTH` | 선택 | 전체 월 한도. 기본 30,000 |
| `G2B_LIMIT_LOGIN_ATTEMPTS` | 선택 | IP당 10분 내 로그인 시도 수. 기본 10 |
| `G2B_LIMIT_MAX_CONCURRENT_LIVE` | 선택 | 인스턴스당 동시 실시간 조회 수. 기본 8 |
| `G2B_FETCH_TIMEOUT` / `G2B_FETCH_RETRIES` | 선택 | 공공데이터포털 호출 제한시간(초, 기본 15)과 재시도 횟수(기본 1) |
| `G2B_AUTH_EPOCH` | 선택 | 값을 바꾸면 모든 로그인이 무효가 됩니다. 기본 1 |
| `G2B_EXTRA_REDIRECT_URIS` | 선택 | 허용할 추가 OAuth 콜백(쉼표 구분). 기본은 claude.ai/claude.com 콜백뿐입니다 |
| `G2B_ALLOWED_HOSTS` | 선택 | 허용할 추가 Host 이름(쉼표 구분). 커스텀 도메인을 쓸 때 |

한도 값 0은 해당 한도를 끕니다. 환경변수를 바꾼 뒤에는 재배포해야 적용됩니다.

## 3. 배포

1. Vercel에서 이 리포를 새 프로젝트로 가져옵니다. Python 프로젝트로 자동 감지되고, `vercel.json`과 `api/index.py`가 이미 들어 있습니다. 의존성(`mcp`)은 `pyproject.toml`의 `dependencies`에서 설치됩니다. Vercel은 `pyproject.toml`이 있으면 `requirements.txt`를 읽지 않습니다.
   - `vercel.json`에 `rewrites`를 넣지 마세요. Python 백엔드 프로젝트는 모든 경로를 진입점으로 보내 주는데, 재작성(rewrite)을 하면 앱이 받는 경로가 바뀌어 `/mcp`와 OAuth 경로가 404가 됩니다.
2. 환경변수를 넣고 배포합니다. 첫 배포 로그에서 `mcp` 설치와 Python 함수 생성이 성공했는지 확인합니다.
3. **프로덕션 URL이 로그인 없이 열려야 합니다.** Vercel의 Deployment Protection(Vercel Authentication)이 프로덕션 주소에 걸려 있으면 claude.ai가 접근하지 못합니다. 설정을 확인하세요.
4. 점검:

```bash
curl -s https://<프로덕션 도메인>/healthz
curl -s -o /dev/null -w "%{http_code}\n" -X POST https://<프로덕션 도메인>/mcp
```

   첫 명령은 `"status":"ok"`와 `limit_store`(upstash 또는 memory)를 보여 주고, 두 번째는 인증이 없으므로 `401`이 나와야 합니다. `limit_store`가 `memory`면 Upstash가 연결되지 않은 것입니다.

`vercel.json`의 `regions`는 서울(`icn1`)입니다. 무료 플랜에서 지역을 바꿀 수 없다는 오류가 나면 이 줄을 지우고 배포하세요.

## 4. claude.ai에서 연결

1. claude.ai 설정의 커넥터에서 **커스텀 커넥터 추가**를 엽니다. 팀·엔터프라이즈 요금제는 조직 관리자가 커스텀 커넥터를 허용해야 할 수 있습니다.
2. 이름은 `G2B`, 주소는 `https://<프로덕션 도메인>/mcp`로 입력하고 추가합니다.
3. **연결**을 누르면 열리는 로그인 창에 담당자에게 받은 접속 코드를 입력합니다.
4. 대화에서 G2B 커넥터를 켜고 "최근 7일 노트북 입찰공고 찾아줘"처럼 물어봅니다.

claude.ai는 서버가 알려 주는 OAuth 정보를 읽어 클라이언트를 스스로 등록합니다. 서버는 claude.ai의 콜백 주소(`https://claude.ai/api/mcp/auth_callback`, `https://claude.com/api/mcp/auth_callback`)만 허용합니다.

## 5. 요청 제한과 그 근거

모든 도구 호출은 units로 계산합니다. 카탈로그 도구는 1, 실시간 조회는 2, 시장 스캔(입찰·낙찰·계약 3건)은 6입니다. 한도를 넘으면 도구가 `[FAILED] RATE_LIMITED`와 다시 시도할 수 있는 시각을 돌려줍니다. 일 한도는 UTC 기준이라 한국 시간 오전 9시에 초기화됩니다.

| 한도 | 기본값 | 실시간 조회로 환산 |
|---|---|---|
| 사용자별 분당 | 20 units | 분당 10회 |
| 사용자별 일 | 200 units | 일 100회 |
| 전체 일 | 1,500 units | 일 750회 |
| 전체 월 | 30,000 units | 월 15,000회 |
| 로그인 시도 | IP당 10분에 10회 | |

Vercel 무료(Hobby) 플랜의 포함 사용량은 [공식 문서](https://vercel.com/docs/plans/hobby) 기준(2026-12 확인)으로 Active CPU 4시간, Provisioned Memory 360 GB-시간, 함수 호출 100만 회이고, 함수 최대 실행시간은 300초입니다. 한도를 넘으면 최대 30일 동안 사용이 막힐 수 있어서 아래처럼 여유를 두었습니다.

- **메모리(가장 빠듯한 한도):** 월 15,000회 조회가 모두 최악(호출당 31초 = 15초 제한시간 두 번, 메모리 2GB)이어도 15,000 × 31 × 2 = 930,000 GB-초 = 약 258 GB-시간으로 한도의 72%입니다. 보통 3~5초면 끝나서 실제로는 40 GB-시간 안팎입니다.
- **CPU:** 카탈로그 캐시를 적용해 호출당 약 7ms입니다(인증과 프로토콜 처리 포함, 테스트 환경 측정). 월 15,000회라도 2분 안팎이라 4시간 한도의 1% 미만입니다.
- **호출 수:** 인증된 도구 호출은 월 30,000 units 이하이므로 100만 회에 한참 못 미칩니다. 다만 인터넷에서 오는 인증 없는 요청은 이 한도로 막을 수 없습니다. 걱정되면 Vercel Firewall에서 요청 수 제한 규칙을 추가하세요.
- **공공데이터포털 키:** 카탈로그 기준 운영계정은 오퍼레이션당 하루 100,000회입니다. 전체 일 한도(실시간 조회 750회)는 그 안에 충분히 들어옵니다. 개발계정 키라면 오퍼레이션당 1,000회/일이므로 확인하세요.

사용량이 한도의 70%를 넘으면 Vercel 대시보드 Usage에서 확인하고 `G2B_LIMIT_*` 값을 낮추세요.

## 6. 운영

| 할 일 | 방법 |
|---|---|
| 사용자 추가 | 코드를 새로 만들어 `G2B_ACCESS_CODES`에 추가하고 재배포 |
| 사용자 차단 | `G2B_ACCESS_CODES`에서 해당 이름을 지우고 재배포. 그 사람의 토큰은 바로 무효가 됩니다 |
| 모두 로그아웃 | `G2B_AUTH_EPOCH` 값을 바꾸고 재배포 |
| 코드 유출 | 해당 사람의 코드를 새로 발급해 교체하고 재배포 |
| 사용 기록 확인 | Vercel Logs에서 `tool=... user=... units=...` 줄을 봅니다. 키와 토큰은 기록되지 않습니다 |

## 7. 알려진 한계

- **Hobby 플랜 약관:** Hobby는 개인·비상업 용도로 제한됩니다([Fair Use Guidelines](https://vercel.com/docs/limits/fair-use-guidelines)). 회사 업무로 쓰는 서버라면 팀 계정이나 유료 플랜이 필요한지 확인하세요.
- **공용 키:** 서버에 접속한 모든 사람이 같은 키의 한도를 나눠 씁니다. 키는 응답에 나오지 않지만, 접속 코드를 가진 사람은 이 키로 허용된 모든 조회를 할 수 있습니다.
- **개별 토큰 폐기 불가:** 토큰은 서명된 값이라 하나씩 취소할 수 없습니다. 사용자 삭제나 `G2B_AUTH_EPOCH`로 대신합니다. 접속 코드는 한 번만 쓰는 값이 아니지만 PKCE가 걸려 있어 코드만으로는 토큰을 받을 수 없습니다.
- **프로덕션 URL 고정:** 미리보기 배포는 주소가 달라 OAuth 발급 주소와 맞지 않습니다. 커넥터에는 프로덕션 도메인만 등록하세요.
- **내년 이전:** 사용량이 늘면 같은 코드를 컨테이너(`HOST=0.0.0.0 python -m g2b_mcp.remote`)나 유료 플랜, 국내 클라우드로 옮길 수 있습니다. 공용 키 한도와 로그인 방식(사내 SSO 등)은 그때 다시 정하면 됩니다.

## 8. 로컬에서 먼저 확인

claude.ai는 로컬 주소에 접속할 수 없어 전체 연결은 배포 후에 확인합니다. 서버 동작은 로컬에서 볼 수 있습니다.

```bash
G2B_PUBLIC_URL=http://localhost:8000 G2B_AUTH_SECRET=<32자 이상> G2B_ACCESS_CODES=hong:<12자 이상 코드> python3 -m g2b_mcp.remote
```

자동 테스트(`tests/test_remote.py`)가 등록, 로그인, 토큰 발급, 도구 호출, 한도 초과까지 같은 흐름을 검증합니다.
