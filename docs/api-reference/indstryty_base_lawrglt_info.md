# 나라장터 업종 및 근거법규서비스 (`indstryty_base_lawrglt_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00006 · 엔드포인트: `https://apis.data.go.kr/1230000/ao/IndstrytyBaseLawrgltInfoService`
- 오퍼레이션 1개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 기술용역 · 단계: 이행
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129467](https://www.data.go.kr/data/15129467/openapi.do) · 수정일 2026-05-15
- 참고문서: 조달청_OpenAPI참고자료_나라장터_업종및근거법규서비스_1.1.docx (최근 개정 1.1 2026.3.17 수정)
- 조달데이터허브: 서비스번호 00006 · 갱신일자 20240805
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_INDSTRTYTY_BASE_LAWRGLT_INFO_API_KEY`)

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getIndstrytyBaseLawrgltInfoList`](#getindstrytybaselawrgltinfolist--업종-및-근거법규-정보-조회) | 업종 및 근거법규 정보 조회 | - | 10 | 12 |

## 오퍼레이션 상세

### `getIndstrytyBaseLawrgltInfoList` — 업종 및 근거법규 정보 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/IndstrytyBaseLawrgltInfoService/getIndstrytyBaseLawrgltInfoList`
- 설명: 업종 및 근거법규 정보 목록을 조회할 수 있다. - 조건 입력을 하지 않을 경우 전체 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 업종 및 근거법규 정보 조회. Verified with `indstrytyClsfcCd=41`, `indstrytyCd=4161`, `inqryBgnDt=201801010000`, `inqryEndDt=201807312359`, `indstrytyUseYn=Y`: HTTP 200/resultCode 00/totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `indstrytyClsfcCd` | 업종분류코드 | 선택 | 23 | 검색하고자하는 업종을 분류하는 코드 |
| `indstrytyNm` | 업종명 | 선택 | 200 | 검색하고자하는 업종에 대한 분류 명 |
| `indstrytyCd` | 업종코드 | 선택 | 4 | 검색하고자하는 업종을 분류하는 코드(코드값) |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 업종등록일 기준 조회시작일시 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 업종등록일 기준 조회종료일시 |
| `indstrytyUseYn` | 업종사용여부 | 선택 | 1 | 업종사용여부, 값이 없을 경우 전체 조회 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (12개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `indstrytyClsfcCd` | 업종분류코드 | 3 | 분류코드는 법제처의 「법분야」에 따라 업종 분류(단,분류코드 ="99" : 근거법령 및 관련규정이 없는 임의로 부여한 업종) |  |
| `indstrytyClsfcNm` | 업종분류명 | 100 | 업종에 대한 분류 명 |  |
| `indstrytyCd` | 업종코드 | 20 | 업종코드: 국가종합전자조달시스템(나라장터) 입찰참가자격등록규정에 따라 조달청이 업종DB분류체계에 의하여 법령분야별로 업종을 분류한 4자리 숫자 코드 | MCP 요약 노출(`indstrytyCd`) |
| `indstrytyNm` | 업종명 | 200 | 업종에 대한 명 | MCP 요약 노출(`indstrytyNm`) |
| `baseLawordNm` | 근거법령명 | 220 | 근거법령 |  |
| `baseLawordArtclClauseNm` | 근거법령조항명 | 220 | 근거법령 |  |
| `baseLawordUrl` | 근거법령URL | 250 | 관련법령PDF 파일 URL링크 |  |
| `rltnRgltCntnts` | 관련규정내용 | 500 | 관련 규정 내용 |  |
| `inclsnLcns` | 포함면허 | 2000 | "업종의 제한업종과 허용업종에 관한 서브데이터셋 [순번^제한업종코드^제한업종명^허용업종코드^허용업종명]" |  |
| `indstrytyUseYn` | 업종사용여부 | 1 | 업종사용여부 |  |
| `indstrytyRgstDt` | 업종등록일시 | 20 | 업종의 등록일시 YYYY-MM-DD HH:MM |  |
| `indstrytyChgDt` | 업종변경일시 | 20 | 업종의 변경일시 YYYY-MM-DD HH:MM |  |
