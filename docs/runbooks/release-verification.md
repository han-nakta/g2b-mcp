# 릴리스 검증 체크리스트 (Windows + Claude Desktop)

배포 전에 실제 배포물(wheel)을 새 가상환경에 설치하고, Claude Desktop에서 MCP 도구를 직접 호출해 확인합니다.
모든 단계는 사용자 본인의 PC와 본인 API 키로 진행하며, 키 값은 어디에도 기록하지 않습니다.

## 준비물

- Python 3.11 이상, Git
- 최신 Claude Desktop
- 공공데이터포털 조달청 API 일반 인증키 (**Decoding 키**)

## 1단계. 배포물 그대로 설치 (약 10분)

소스 폴더에 바로 설치하면 패키징 누락(예: 카탈로그 파일 미포함)을 놓칠 수 있으므로, wheel을 빌드해 새 가상환경에 설치합니다.

```bash
git clone https://github.com/han-nakta/g2b-mcp.git
```

```bash
cd g2b-mcp && python -m pip install build && python -m build
```

```bash
python -m venv C:\g2b-test\venv
```

```bash
C:\g2b-test\venv\Scripts\pip install "dist\g2b_procurement_intelligence-<버전>-py3-none-any.whl[mcp]"
```

```bash
C:\g2b-test\venv\Scripts\g2b-mcp --setup-api-key
```

- 키는 입력이 화면에 보이지 않는 프롬프트로 받아 `%USERPROFILE%\.config\g2b-mcp\.env`에 저장됩니다.
- **통과 기준:** 설치 오류 없음, `.env` 파일 생성.

## 2단계. Claude Desktop 연결 전 자동 점검 (약 5분)

```bash
C:\g2b-test\venv\Scripts\g2b-live-smoke --days 7 --limit 2
```

- **통과 기준:** 5개 케이스 모두 `pass`, `privacy_passed: true`, 종료 코드 0.
- 여기서 실패하면 Claude Desktop 문제가 아니라 키나 네트워크 문제입니다.

## 3단계. Claude Desktop 연결 (약 5분)

`%APPDATA%\Claude\claude_desktop_config.json`에 추가합니다. Claude Desktop은 PATH를 상속하지 않을 수 있으므로 `command`에 절대경로를 씁니다.

```json
{
  "mcpServers": {
    "g2b": {
      "command": "C:\\g2b-test\\venv\\Scripts\\g2b-mcp.exe",
      "args": ["--mode", "stdio", "--enable-live-fetch"]
    }
  }
}
```

- Claude Desktop을 완전히 종료(트레이 아이콘 포함)한 뒤 다시 실행합니다.
- **통과 기준:** 도구 목록에 g2b 도구 21개가 보임.
- 실패하면 `%APPDATA%\Claude\logs\mcp-server-g2b.log`를 확인합니다.

## 4단계. 시나리오 테스트 (약 30~40분)

Claude Desktop에 질문을 입력하고 결과를 기록합니다. 날짜는 테스트 당일 기준 최근 7일 이내로 잡습니다.

| # | 영역 | 질문 예시 | 기대 결과 | 결과 |
|---|---|---|---|---|
| A1 | 카탈로그 | "조달청 API 서비스 목록 보여줘" | 18개, 공공조달통계는 `suspended` | |
| A2 | 카탈로그 | "계약정보 검색 오퍼레이션 조회기간 제한 알려줘" | `query_windows` 7일 | |
| B1 | 라이브 | "최근 7일 노트북 물품 입찰공고 찾아줘" | 노트북 관련 공고만, 오퍼레이션 `...PPSSrch02` | |
| B2 | 라이브 | "같은 기간 노트북 낙찰 결과랑 계약 현황도" | 낙찰·계약 각각 결과 | |
| B3 | 라이브 | "최근 일주일 용역 입찰 시장 훑어줘" | market scan 3단계 결과 | |
| C1 | 경계 | "지난 한 달 노트북 입찰공고" | `INVALID_DATE_RANGE` 후 Claude가 7일씩 나눠 재조회하는지 관찰 | |
| C2 | 경계 | 개방표준 계약정보를 2일 범위로 조회 요청 | 1일 제한으로 거부 | |
| C3 | 경계 | 공공조달통계 조회 요청 | 중단 공지 표시 | |
| C4 | 경계 | 존재하지 않는 키워드("zzqqxx") | `ZERO_RESULTS` | |
| C5 | 경계 | config에서 `--enable-live-fetch`를 빼고 재시작 후 B1 | `LIVE_FETCH_DISABLED`, 네트워크 호출 없음 | |
| D1 | 개인정보 | B1~B3 응답 전체 | 키, 인증 URL, 전화번호, 사업자번호, 담당자명 없음 | |

**판정 기준:** A·B·D는 전부 통과해야 합니다. C는 표의 마커가 정확히 나와야 합니다. C1에서 Claude가 범위를 스스로 나누는지는 품질 관찰 항목으로 따로 적습니다.

## 5단계. 결과 정리와 릴리스 결정

- 항목별로 통과/실패를 적고, 실패한 항목은 질문, 응답 일부, 로그 일부를 남깁니다. 키 값은 지웁니다.
- 실패 항목을 수정한 뒤 해당 단계부터 다시 검증합니다.
- 전부 통과하면 버전을 올리고 변경 내역을 작성한 뒤 배포합니다.
