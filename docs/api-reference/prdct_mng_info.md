# 조달청 물품관리정보서비스 (`prdct_mng_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00004 · 엔드포인트: `https://apis.data.go.kr/1230000/ao/PrdctMngInfoService`
- 오퍼레이션 1개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 기술용역 · 단계: 계약
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129470](https://www.data.go.kr/data/15129470/openapi.do) · 수정일 2026-05-15
- 참고문서: 조달청_OpenAPI참고자료_조달청_물품관리정보서비스_1.0.docx (최근 개정 1.0 2025 최초 개정)
- 조달데이터허브: 서비스번호 00004 · 갱신일자 20240805
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_PRDCT_MNG_INFO_API_KEY`)
- 공지: ※ 별도 조건을 설정하지 않는 경우 전체 데이터가 제공됩니다.
- 공지: ※ 모든 물품분류번호에 내용연수 정보가 반드시 존재하는 것은 아니며 조달청 고시 내용연수 규정을 참고하여 주시기 바랍니다.

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getPrdctClsfcNoUslfsvc`](#getprdctclsfcnouslfsvc--물품분류번호별-내용연수조회) | 물품분류번호별 내용연수조회 | - | 7 | 6 |

## 오퍼레이션 상세

### `getPrdctClsfcNoUslfsvc` — 물품분류번호별 내용연수조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PrdctMngInfoService/getPrdctClsfcNoUslfsvc`
- 설명: 조달청에서 고시하는 물품분류번호별 내용연수(service life, 견적된 가능 연수)를 제공하는 오퍼레이션으로 검색조건(물품분류번호시작번호, 물품분류번호종료번호, 품명)을 입력하면 물품분류번호, 품명, 내용년수, 등록일자 등이 조회된다 ▶ 조건 입력을 하지 않을 경우 전체 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 물품분류번호별 내용연수 조회. `prdctClsfcNoBgnNo=27112703` and `prdctClsfcNoEndNo=27112703` returned HTTP 200/resultCode 00/totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNoBgnNo` | 물품분류번호시작번호 | 선택 | 8 | 조회하고자 하는 물품분류번호 시작번호 |
| `prdctClsfcNoEndNo` | 물품분류번호종료번호 | 선택 | 8 | 조회하고자 하는 물품분류번호 종료번호 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 물품분류명으로 Like 검색 예)전기시스템 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `uslfsvc` | 내용연수 | 5 | 물품정보에 대한 내용 연수 |  |
| `rgstDate` | 등록일자 | 10 | 물품정보 사용 시작일자 "YYYY-MM-DD" |  |
| `endDate` | 종료일자 | 10 | 물품정보 사용 종료일자 "YYYY-MM-DD" |  |
| `chgRsn` | 변경사유 | 4000 | 물품목록정보에 대한 변경사유 |  |
