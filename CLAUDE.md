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

## 진행 상황 (2026-12-20)
- 로컬 `main`을 GitHub `main`(`460c55a`)과 맞춤. 테스트 통과 확인.
- 브랜치 `feat/railway-deploy`: Railway 배포 설정 추가(`railway.json`, `RAILWAY_PUBLIC_DOMAIN` 대체값, 문서, 테스트). PR은 아직 만들지 않음.
- 미완료: Railway 계정 가입·프로젝트 생성·배포, 해외(싱가포르) 지역에서 조달청 API 응답과 지연 확인, `G2B_LIMIT_*` 값을 Railway에 맞게 조정, claude.ai 커스텀 커넥터 등록.
- 미확인: Vercel에 배포된 `g2b-mcp` 프로젝트의 배포 상태와 도메인.
