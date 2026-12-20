# g2b-mcp 작업 안내 (회사/개인 워크스페이스 공용)

이 파일은 회사 계정과 개인 계정의 Claude Code 세션이 같은 맥락으로 이어서 작업하도록 저장소에 둔 인수인계 문서입니다. 대화 내역은 계정끼리 공유되지 않으므로, 진행 상황은 여기와 Git 이력에 남깁니다.

## 작업 위치와 동기화 규칙
- 기준 폴더: 맥미니 `~/Documents/HARO/g2b-mcp` (원격: `https://github.com/han-nakta/g2b-mcp`).
- 세션을 시작할 때 먼저 `git fetch`로 원격 상태를 확인하고, 로컬 변경이 없을 때만 `git pull --ff-only`로 맞춥니다.
- 세션을 끝낼 때는 커밋하고 현재 브랜치를 푸시합니다. 한 번에 한 워크스페이스에서만 작업합니다.
- `main`에는 직접 푸시하지 말고 브랜치에서 작업한 뒤 PR로 합칩니다.
- 비밀값(`G2B_SERVICE_KEY`, `G2B_AUTH_SECRET`, `G2B_ACCESS_CODES`)은 저장소에 커밋하지 않습니다. 호스팅 서비스의 환경 변수에만 둡니다.

## 구조
- `src/g2b_mcp/server.py`: 공개 카탈로그 MCP 서버. `src/g2b_mcp/remote*.py`: 호스팅용 앱(OAuth, 접속 코드, 요청 제한, `/healthz`).
- 배포: Vercel(`api/index.py`, `vercel.json`, `docs/deploy-vercel.md`), Railway(`railway.json`, `docs/deploy-railway.md`).
- 테스트: `PYTHONPATH=src python -m pytest tests -q` (현재 89개 통과, 네트워크 불필요).

## 진행 상황 (2026-12-20, 갱신)
- Railway 배포 완료: 프로젝트 `authentic-spirit`(싱가포르), 서비스 `g2b-mcp`, 브랜치 `feat/railway-deploy`에서 자동 배포. `https://g2b-mcp-production-a7d0cde1.up.railway.app`에서 `/healthz` 200, 인증 없는 `/mcp`는 401, OAuth 메타데이터 정상, 응답 약 0.23초(한국에서).
- Railway가 `railway.json`을 읽지 않아 시작 명령(`python -m g2b_mcp.remote`)·헬스체크(`/healthz`)·도메인 포트(8080)는 Railway 설정 화면에 직접 입력했음. 비밀값 3개는 Railway Variables에만 있음.
- 아직 안 한 것: claude.ai 커스텀 커넥터 등록과 실제 조회 1건으로 싱가포르 → 조달청 API 응답 확인, Upstash 설정(없으면 재시작 때 호출 카운터 초기화), `G2B_LIMIT_*` 조정, PR 생성·`main` 병합.

## 다음 작업 (개인 계정 세션에서 이어서)
- 회사 계정은 claude.ai 커스텀 커넥터를 등록할 수 없어서, 개인 계정으로 이어서 진행함.
- 1) 개인 계정 claude.ai에서 커스텀 커넥터 추가: 이름 `g2b-mcp`, 주소 `https://g2b-mcp-production-a7d0cde1.up.railway.app/mcp`. 서버 로그인 화면의 접속 코드는 사람이 직접 입력(Claude는 입력하지 않음).
- 2) 연결 후 실제 조회 1건(예: 입찰공고 검색)으로 싱가포르 → 조달청 API 응답과 지연을 확인하고 결과를 이 파일에 기록.
- 3) 결과가 좋으면 `feat/railway-deploy`를 PR로 `main`에 병합하고, Railway 배포 브랜치를 `main`으로 되돌림. 느리거나 막히면 Vercel(서울) 쪽을 다시 검토.
- claude.ai 화면은 Claude가 클릭·입력할 수 없으므로 커넥터 등록은 사람이 직접 함.

## 로그인 멈춤 버그 (2026-12-20, 개인 계정 세션)
- 증상: 맞는 접속 코드를 넣고 "연결"을 눌러도 화면이 그대로임. 원인: 로그인 성공 응답이 302였는데, 브라우저가 로그인 페이지의 CSP `form-action 'self'` 때문에 폼 제출 뒤 claude.ai로 가는 리다이렉트를 막음. 로컬 브라우저에서 재현함.
- 수정: 성공하면 302 대신 자동 이동 페이지(meta refresh)를 돌려줌(`remote_auth.py`의 `_continue_page`). CSP는 그대로 둠. 로컬 브라우저에서 콜백까지 이동 확인. 배포 후 실제 claude.ai 연결은 아직 확인 전.

## 이전 진행 상황 (2026-12-20)
- 로컬 `main`을 GitHub `main`(`460c55a`)과 맞춤. 테스트 통과 확인.
- 브랜치 `feat/railway-deploy`: Railway 배포 설정 추가(`railway.json`, `RAILWAY_PUBLIC_DOMAIN` 대체값, 문서, 테스트). PR은 아직 만들지 않음.
- 미완료: Railway 계정 가입·프로젝트 생성·배포, 해외(싱가포르) 지역에서 조달청 API 응답과 지연 확인, `G2B_LIMIT_*` 값을 Railway에 맞게 조정, claude.ai 커스텀 커넥터 등록.
- 미확인: Vercel에 배포된 `g2b-mcp` 프로젝트의 배포 상태와 도메인.
