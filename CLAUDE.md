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
- 테스트: `PYTHONPATH=src python -m pytest tests -q` (현재 105개 통과, 네트워크 불필요).

## 진행 상황 (2026-12-20, 갱신)
- Railway 배포 완료: 프로젝트 `authentic-spirit`(싱가포르), 서비스 `g2b-mcp`, 브랜치 `main`에서 자동 배포(2026-12-20에 `feat/railway-deploy`에서 전환). `https://g2b-mcp-production-a7d0cde1.up.railway.app`에서 `/healthz` 200, 인증 없는 `/mcp`는 401, OAuth 메타데이터 정상, 응답 약 0.23초(한국에서).
- Railway가 `railway.json`을 읽지 않아 시작 명령(`python -m g2b_mcp.remote`)·헬스체크(`/healthz`)·도메인 포트(8080)는 Railway 설정 화면에 직접 입력했음. 비밀값 3개는 Railway Variables에만 있음.
- claude.ai 커스텀 커넥터 등록·로그인 완료(개인 계정). 실제 조회 1건 성공: `g2b_search_bid_notices`(노트북, 2026-12-14~12-20, 물품, 3건) → `result_code` 00, 총 17건, 호출 왕복 약 3.1초(Claude Code 세션 기준 상한, 1회 측정). 싱가포르에서 조달청 API 호출이 막히지 않음을 확인.
- PR #1(Railway 배포, 로그인 수정)과 PR #2(공고일·개찰일 분리)를 `main`에 병합하고 Railway에 배포함(`b9d22d8`). 배포 후 `/healthz` 200, 인증 없는 `/mcp` 401, 같은 조회에서 `notice_date`(공고일)와 `opening_date`(개찰일)가 따로 나오는 것을 확인.
- 아직 안 한 것: Upstash 설정(없으면 재시작 때 호출 카운터 초기화), `G2B_LIMIT_*` 조정, Vercel 배포에서 로그인 확인.

## API 전체 점검 (2026-12-21)
- `scripts/g2b_catalog_live_check.py`로 195개를 MCP 코드 경로에서 호출: 데이터 168, 정상 0건 27, 실패 0. 상세는 `docs/catalog-verification.md`.
- 고친 것: 물품·외자 등 검색 `category`(모르는 값은 거절), 요약에 조회용 식별자·품목/업종/지역 정보 표시(담당자·업체명·파일 URL·정확한 금액은 계속 제외), 버려진 입력 `ignored_params`, 조건부 필수값 `call_hints`, 느린 API의 개별 대기 시간, 검증 도구의 `numOfRows`/`pageNo` 오탐, 잘못된 필수 표시와 `PageNo`, 금액대를 `estimated_price_band`·`budget_band`·`base_price_band`·`contract_amount_band`로 분리.
- Railway MCP 커넥터 연결됨(claude.ai 커넥터 "Railway"). 배포 상태·로그 확인은 브라우저 없이 가능. 비밀값은 Railway 화면에서 직접 관리.

## 다음 작업
- 1) Upstash 설정과 `G2B_LIMIT_*` 조정 여부 결정.
- 2) 조달통계 14개는 제공기관 일시 중단. 재개되면 다시 점검.
- 3) `getBidPblancIncntvRgnListInfo02`는 제공기관이 느려 1일 범위만 현실적.
- 4) `feat/railway-deploy`는 이제 배포에 쓰지 않으므로 삭제해도 됨.
- 접속 코드는 Railway Variables의 `G2B_ACCESS_CODES`에서 콜론 뒤 값만 사용하고, 사람이 직접 입력함(Claude는 입력하지 않음).

## 로그인 멈춤 버그 (2026-12-20, 개인 계정 세션)
- 증상: 맞는 접속 코드를 넣고 "연결"을 눌러도 화면이 그대로임. 원인: 로그인 성공 응답이 302였는데, 브라우저가 로그인 페이지의 CSP `form-action 'self'` 때문에 폼 제출 뒤 claude.ai로 가는 리다이렉트를 막음. 로컬 브라우저에서 재현함.
- 수정: 성공하면 302 대신 자동 이동 페이지(meta refresh)를 돌려줌(`remote_auth.py`의 `_continue_page`). CSP는 그대로 둠. 로컬 브라우저에서 콜백까지 이동 확인. 배포 후 실제 claude.ai 연결도 확인함.

## 이전 진행 상황 (2026-12-20)
- 로컬 `main`을 GitHub `main`(`460c55a`)과 맞춤. 테스트 통과 확인.
- 브랜치 `feat/railway-deploy`: Railway 배포 설정 추가(`railway.json`, `RAILWAY_PUBLIC_DOMAIN` 대체값, 문서, 테스트). PR은 아직 만들지 않음.
- 미완료: Railway 계정 가입·프로젝트 생성·배포, 해외(싱가포르) 지역에서 조달청 API 응답과 지연 확인, `G2B_LIMIT_*` 값을 Railway에 맞게 조정, claude.ai 커스텀 커넥터 등록.
- 미확인: Vercel에 배포된 `g2b-mcp` 프로젝트의 배포 상태와 도메인.
