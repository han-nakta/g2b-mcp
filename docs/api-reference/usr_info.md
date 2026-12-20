# 나라장터 사용자정보서비스 (`usr_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00015 · 엔드포인트: `https://apis.data.go.kr/1230000/ao/UsrInfoService02`
- 오퍼레이션 5개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 공사 · 단계: 이행
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129466](https://www.data.go.kr/data/15129466/openapi.do) · 수정일 2026-05-15
- 참고문서: 조달청_OpenAPI참고자료_나라장터_사용자정보서비스_1.1.docx (최근 개정 1.1 2025.12.19 기능 추가)
- 조달데이터허브: 서비스번호 00015 · 갱신일자 20240805
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_USR_INFO_API_KEY`)
- 공지: ※ 코드정보시스템(code.go.kr)에 등록되지 않은 수요기관이 나라장터에 수요기관으로 등록하는 경우 나라장터 자체 수요기관코드가 채번됩니다.

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getUnptRsttCorpInfo02`](#getunptrsttcorpinfo02--부정당제재업체정보조회) | 부정당제재업체정보조회 | - | 8 | 17 |
| [`getDminsttInfo02`](#getdminsttinfo02--수요기관정보조회) | 수요기관정보조회 | 366일 | 10 | 28 |
| [`getPrcrmntCorpBasicInfo02`](#getprcrmntcorpbasicinfo02--조달업체-기본정보-조회) | 조달업체 기본정보 조회 | 366일 | 9 | 23 |
| [`getPrcrmntCorpIndstrytyInfo02`](#getprcrmntcorpindstrytyinfo02--조달업체업종정보조회) | 조달업체업종정보조회 | 31일 | 8 | 10 |
| [`getPrcrmntCorpSplyPrdctInfo02`](#getprcrmntcorpsplyprdctinfo02--조달업체공급물품정보조회) | 조달업체공급물품정보조회 | 31일 | 8 | 7 |

## 오퍼레이션 상세

### `getUnptRsttCorpInfo02` — 부정당제재업체정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/UsrInfoService02/getUnptRsttCorpInfo02`
- 설명: 부정당 제재 업체 정보를 사업자등록번호, 재재시작일자 검색조건으로 사업자등록번호, 업체명,법인등록번호, 제재시작일자, 재재종료일자, 재재기관명, 계약법구분,제재근거법률,조항호, 조항호코드, 조항호코드명,시행규칙코드, 시행규칙코드명 목록을 조회. (나라장터미등록업체 , 개인에 대한 부정당제재는 미제공) [국가계약법] –조회시점에 제재만료,해제된 것은 제공되지 않습니다. [지방계약법]-조회시점에 정지,제재만료,해제된 것은 제공되지 않습니다.
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 1,000,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.go.kr v2에서 추가 확인된 부정당제재업체정보조회 operation. ServiceKey 대문자 파라미터를 사용한다. inqryDiv=1은 bizno 기준, 날짜 범위 조회는 제재시작일자 기준으로 사용한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 타입, 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 사업자등록번호 기준검색 2: 재재시작일자 검색 |
| `bizno` | 사업자등록번호 | 선택 | 10 | 사업자등록번호, 검색하고자 하는 사업자등록번호 조회구분 1인 경우 필수 |
| `inqryBgnDt` | 조회기준시작일시 | 선택 | 12 | 검색하고자하는 검색기준시작일시 "YYYYMMDDHHMM" 조회구분 2인 경우 필수 국가계약법: 최초제재시작일자(201609030000) 지방계약법: 최초제재시작일자(201609030000) |
| `inqryEndDt` | 조회기준종료일시 | 선택 | 12 | 검색하고자하는 검색기준종료일시 "YYYYMMDDHHMM" 조회구분 2인 경우 필수 국가계약법: 최초제재시작일자(201609030000) 지방계약법: 최초제재시작일자(201609030000) |

**응답항목** (17개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bizno` | 사업자등록번호 | 10 | 사업자등록번호 | 민감: 사업자/등록번호 |
| `corpNm` | 업체명 | 200 | 업체명 |  |
| `unptRsttDocNm` | 제재문서명 | 200 | 제재문서명 |  |
| `rsttBgnDate` | 제재시작일자 | 10 | 제재시작일자 |  |
| `rsttEndDate` | 제재종료일자 | 10 | 제재종료일자 |  |
| `insttCd` | 수요기관코드 | 7 | 수요기관코드 |  |
| `insttNm` | 수요기관명 | 400 | 수요기관명 |  |
| `lawordNm` | 근거법령명 | 500 | 근거법령명 |  |
| `lawordArtclClause` | 조항호 | 50 | 조항호 |  |
| `lawordArtclClauseCd` | 조항호코드 | 50 | 조항호코드 |  |
| `lawordArtclClauseCdNm` | 조항호코드명 | 4000 | 조항호코드명 |  |
| `enfcAtcsCd` | 시행규칙코드 | 200 | 시행규칙코드 |  |
| `enfcPrvNm` | 시행규칙코드명 | 500 | 시행규칙코드명 |  |
| `ntfcnDt` | 게재일시 | 19 | 게재일시 |  |
| `rsttPrdMonthNum` | 제재기간개월수 | 22 | 제재기간개월수 |  |
| `rsttPrdDayNum` | 제재기간일수 | 22 | 제재기간일수 |  |
| `rsttProgrsNm` | 제재상태명 | 500 | 제재상태명 |  |

### `getDminsttInfo02` — 수요기관정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/UsrInfoService02/getDminsttInfo02`
- 설명: 수요기관코드, 사업자등록번호, 수요기관명을 입력하여 수요기관명, 유효기간,법인등록번호, 사업자등록번호, 소관구분명, 기관유형명, 업태명, 업종명, 주소,등록일시 등 수요기관정보 목록을 조회.
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 1,000,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 수요기관 정보 조회. data.go.kr v2는 auth 파라미터가 serviceKey 소문자다. inqryDiv=1/2는 날짜 범위, 기관코드/기관명 선택조건을 사용하고, 3은 bizno 기준이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `serviceKey` | 공공데이터포털에서 받은 인증키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 등록일기준 검색 2: 변경일기준 검색 3: 사업자등록번호 기준검색 |
| `inqryBgnDt` | 조회기준시작일시 | 선택 | 12 | 검색하고자하는 검색기준시작일시 입력 "YYYYMMDDHHMM" 조회구분 1,2인 경우 필수 |
| `inqryEndDt` | 조회기준종료일시 | 선택 | 12 | 검색하고자하는 검색기준종료일시 입력 "YYYYMMDDHHMM" 조회구분 1,2인 경우 필수 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 조회구분 1,2인 경우 선택 |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 조회구분 1,2인 경우 선택 |
| `bizno` | 사업자등록번호 | 선택 | 10 | 검색하고자하는 사업자등록번호 조회구분 3인 경우 필수 |

**응답항목** (28개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `dminsttCd` | 수요기관코드 | 7 | 수요기관코드 | MCP 요약 노출(`dminsttCd`) |
| `vldPrdBgnDt` | 유효기간시작일시 | 19 | 유효기간시작일시 |  |
| `vldPrdEndDt` | 유효기간종료일시 | 19 | 유효기간종료일시 |  |
| `dminsttNm` | 수요기관명 | 200 | 수요기관명 | MCP 요약 노출(`demand_org`) |
| `dminsttAbrvtNm` | 수요기관약어명 | 100 | 수요기관약어명 |  |
| `dminsttEngNm` | 수요기관영문명 | 400 | 수요기관영문명 |  |
| `corprtRgstNo` | 법인등록번호 | 13 | 법인등록번호 |  |
| `bizno` | 사업자등록번호 | 10 | 사업자등록번호 | 민감: 사업자/등록번호 |
| `jrsdctnDivNm` | 소관구분명 | 200 | 소관구분명 |  |
| `insttTyCdLrgclsfcNm` | 기관유형코드대분류명 | 200 | 기관유형코드대분류명 |  |
| `insttTyCdMidclsfcNm` | 기관유형코드중분류명 | 200 | 기관유형코드중분류명 |  |
| `insttTyCdSmlclsfcNm` | 기관유형코드소분류명 | 200 | 기관유형코드소분류명 |  |
| `bizcndtnNm` | 업태명 | 50 | 업태명 |  |
| `indstrytyNm` | 업종명 | 50 | 업종명 | MCP 요약 노출(`indstrytyNm`) |
| `ofclFaxNo` | 담당자팩스번호 | 25 | 담당자팩스번호 | 민감: 전화/팩스/담당자 |
| `rgnCd` | 지역코드 | 10 | 지역코드 |  |
| `rgnNm` | 지역명 | 200 | 지역명 | MCP 요약 노출(`rgnNm`) |
| `zip` | 우편번호 | 6 | 우편번호 |  |
| `adrs` | 주소 | 100 | 주소 | 민감: 주소 |
| `dtlAdrs` | 상세주소 | 100 | 상세주소 | 민감: 주소 |
| `telNo` | 전화번호 | 25 | 전화번호 | 민감: 전화/팩스 |
| `faxNo` | 팩스번호 | 25 | 팩스번호 | 민감: 전화/팩스 |
| `hmpgAdrs` | 홈페이지주소 | 255 | 홈페이지주소 | 민감: 주소 |
| `dltYn` | 삭제여부 | 1 | 삭제여부 |  |
| `toplvlInsttCd` | 최상위기관코드 | 7 | 최상위기관코드 |  |
| `toplvlInsttNm` | 최상위기관명 | 200 | 최상위기관명 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 | MCP 요약 노출(`chgDt`) |

### `getPrcrmntCorpBasicInfo02` — 조달업체 기본정보 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/UsrInfoService02/getPrcrmntCorpBasicInfo02`
- 설명: 검색조건에 사업자등록번호와 업체명을 입력하여 사업자등록번호, 업체명, 영문업체명, 개업일시, 지역코드, 지역명, 우편번호, 주소, 상세주소, 전화번호, 팩스번호, 국가명, 홈페이지주소, 제조구분코드, 제조구분명, 종업원수, 업체업무구분코드, 업체업무구분명, 본사구분명, 등록일시, 변경일시, 고유번호증명등록여부, 대표자명 등 조달업체 기본정보 목록을 조회.
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 1,000,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달업체 기본정보 조회. data.go.kr v2는 auth 파라미터가 serviceKey 소문자다. inqryDiv=1/2는 날짜 범위와 업체명 선택조건, 3은 bizno 기준이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `serviceKey` | 공공데이터포털에서 받은 인증키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 등록일기준 검색 2: 변경일기준검색 3: 사업자등록번호 기준검색 |
| `inqryBgnDt` | 조회기준시작일시 | 선택 | 12 | 검색하고자하는 검색기준시작일시 입력 "YYYYMMDDHHMM" 조회구분 1,2인 경우 필수 |
| `inqryEndDt` | 조회기준종료일시 | 선택 | 12 | 검색하고자하는 검색기준종료일시 입력 "YYYYMMDDHHMM" 조회구분 1,2인 경우 필수 |
| `corpNm` | 업체명 | 선택 | 100 | 검색하고자 하는 업체명 조회구분 1,2인 경우 선택 |
| `bizno` | 사업자등록번호 | 선택 | 10 | 검색하고자 하는 사업자등록번호 조회구분 3인 경우 필수 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bizno` | 사업자등록번호 | 10 | 사업자등록번호 | 민감: 사업자/등록번호 |
| `corpNm` | 업체명 | 100 | 업체명 |  |
| `engCorpNm` | 영문업체명 | 100 | 영문업체명 |  |
| `opbizDt` | 개업일시 | 19 | 개업일시 |  |
| `rgnCd` | 지역코드 | 10 | 지역코드 |  |
| `rgnNm` | 지역명 | 200 | 지역명 | MCP 요약 노출(`rgnNm`) |
| `zip` | 우편번호 | 6 | 우편번호 |  |
| `adrs` | 주소 | 100 | 주소 | 민감: 주소 |
| `dtlAdrs` | 상세주소 | 100 | 상세주소 | 민감: 주소 |
| `telNo` | 전화번호 | 25 | 전화번호 | 민감: 전화/팩스 |
| `faxNo` | 팩스번호 | 25 | 팩스번호 | 민감: 전화/팩스 |
| `cntryNm` | 국가명 | 200 | 국가명 |  |
| `hmpgAdrs` | 홈페이지주소 | 255 | 홈페이지주소 | 민감: 주소 |
| `mnfctDivCd` | 제조구분코드 | 2 | 제조구분코드 |  |
| `mnfctDivNm` | 제조구분명 | 200 | 제조구분명 | MCP 요약 노출(`mnfctDivNm`) |
| `emplyeNum` | 종업원수 | 10 | 종업원수 |  |
| `corpBsnsDivCd` | 업체업무구분코드 | 20 | 업체업무구분코드 |  |
| `corpBsnsDivNm` | 업체업무구분명 | 200 | 업체업무구분명 | MCP 요약 노출(`corpBsnsDivNm`) |
| `hdoffceDivNm` | 본사구분명 | 100 | 본사구분명 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 | MCP 요약 노출(`chgDt`) |
| `esntlNoCertRgstYn` | 고유번호증명등록여부 | 1 | 고유번호증명등록여부 |  |
| `ceoNm` | 대표자명 | 35 | 대표자명 |  |

### `getPrcrmntCorpIndstrytyInfo02` — 조달업체업종정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/UsrInfoService02/getPrcrmntCorpIndstrytyInfo02`
- 설명: 검색조건에 사업자등록번호를 입력하여 사업자등록번호, 업종코드, 업종명, 등록일시, 유효기간만료일시, 시스템등록일시, 변경일시, 업종상태명, 대표업종여부 등 조달업체 업종정보 목록을 조회.
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 31일 (실측 확인)
- 트래픽: 일일 1,000,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달업체 업종정보 조회. inqryDiv=1은 bizno 기준, 2/3은 시스템등록/변경일 기준이다.
- 호출 조건: inqryDiv=1 searches by bizno (business number); inqryDiv=2 by registration date and 3 by change date (inqryBgnDt/inqryEndDt). Dates with inqryDiv=1 return 08.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `serviceKey` | 공공데이터포털에서 받은 인증키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 사업자등록번호 기준검색 2: 시스템등록일기준 검색 3:시스템변경일기준검색 |
| `inqryBgnDt` | 조회기준시작일시 | 선택 | 12 | 검색하고자하는 검색기준시작일시 입력 "YYYYMMDDHHMM" 조회구분 2,3인 경우 필수 |
| `inqryEndDt` | 조회기준종료일시 | 선택 | 12 | 검색하고자하는 검색기준종료일시 입력 "YYYYMMDDHHMM" 조회구분 2,3인 경우 필수 |
| `bizno` | 사업자등록번호 | 선택 | 10 | 검색하고자 하는 사업자등록번호 조회구분 1 일경우 필수 |

**응답항목** (10개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bizno` | 사업자등록번호 | 10 | 사업자등록번호 | 민감: 사업자/등록번호 |
| `indstrytyNm` | 업종명 | 200 | 업종명 | MCP 요약 노출(`indstrytyNm`) |
| `indstrytyCd` | 업종코드 | 4 | 업종코드 | MCP 요약 노출(`indstrytyCd`) |
| `rgstDt` | 등록일시 | 19 | 등록일시 | MCP 요약 노출(`rgstDt`) |
| `vldPrdExprtDt` | 유효기간만료일시 | 19 | 유효기간만료일시 | MCP 요약 노출(`vldPrdExprtDt`) |
| `systmRgstDt` | 시스템등록일시 | 19 | 시스템등록일시 |  |
| `chgDt` | 변경일시 | 19 | 변경일시 | MCP 요약 노출(`chgDt`) |
| `indstrytyStatsNm` | 업종상태명 | 200 | 업종상태명 | MCP 요약 노출(`indstrytyStatsNm`) |
| `rprsntIndstrytyYn` | 대표업종여부 | 1 | 대표업종여부 | 민감: 대표자 |
| `systmChgDt` | 시스템변경일시 | 19 | 시스템변경일시 |  |

### `getPrcrmntCorpSplyPrdctInfo02` — 조달업체공급물품정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/UsrInfoService02/getPrcrmntCorpSplyPrdctInfo02`
- 설명: 검색조건에 사업자등록번호를 입력하여 사업자등록번호, 세부품명, 세부품명번호, 등록일시, 변경일시, 대표품명여부 등 조달업체 공급물품정보 목록을 조회.
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 31일 (실측 확인)
- 트래픽: 일일 1,000,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달업체 공급물품정보 조회. inqryDiv=1은 bizno 기준, 2/3은 등록/변경일 기준이다. data.go.kr swagger의 response schema가 업종정보 필드처럼 중복 표기되어 있어 실제 JSON 응답 기준 공급물품 필드(dtilPrdctClsfcNoNm, dtilPrdctClsfcNo 등)로 보정했다.
- 호출 조건: inqryDiv=1 searches by bizno (business number); inqryDiv=2 by registration date and 3 by change date (inqryBgnDt/inqryEndDt). Dates with inqryDiv=1 return 08.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `serviceKey` | 공공데이터포털에서 받은 인증키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 사업자등록번호 기준검색 2: 등록일기준 검색 3: 변경일기준검색 |
| `inqryBgnDt` | 조회기준시작일시 | 선택 | 12 | 검색하고자하는 검색기준시작일시 입력 "YYYYMMDDHHMM" 조회구분 2,3인 경우 필수 |
| `inqryEndDt` | 조회기준종료일시 | 선택 | 12 | 검색하고자하는 검색기준종료일시 입력 "YYYYMMDDHHMM" 조회구분 2,3인 경우 필수 |
| `bizno` | 사업자등록번호 | 선택 | 10 | 검색하고자 하는 사업자등록번호 |

**응답항목** (7개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bizno` | 사업자등록번호 | 10 | 사업자등록번호 | 민감: 사업자/등록번호 |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 세부품명번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `rgstDt` | 등록일시 | 19 | 등록일시 | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 | MCP 요약 노출(`chgDt`) |
| `rprsntPrdctClsfcNoNmYn` | 대표품명여부 | 1 | 대표품명여부 | 민감: 대표자 |
| `mnfctYn` | 제조여부 | 1 | 제조여부 | MCP 요약 노출(`mnfctYn`) |
