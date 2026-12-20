# 조달청 물품목록정보서비스 (`thng_list_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00005 · 엔드포인트: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02`
- 오퍼레이션 13개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 일반용역 · 단계: 계약
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129417](https://www.data.go.kr/data/15129417/openapi.do) · 수정일 2026-07-07
- 참고문서: 조달청_OpenAPI참고자료_물품목록정보서비스_1.2.docx (최근 개정 1.2 2026.05 항목추가)
- 조달데이터허브: 서비스번호 00005 · 갱신일자 20240805
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_THNG_LIST_INFO_API_KEY`)

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getPrdctIndvAtrbInfoList02`](#getprdctindvatrbinfolist02--품목개별속성정보-조회) | 품목개별속성정보 조회 | - | 5 | 6 |
| [`getThngGuidanceMapInfo02`](#getthngguidancemapinfo02--목록정보일반검색-물품안내지도-조회) | 목록정보(일반검색) 물품안내지도 조회 | - | 5 | 7 |
| [`getThngPrdnmLocplcAccotListInfoInfoPrdlstSearch02`](#getthngprdnmlocplcaccotlistinfoinfoprdlstsearch02--목록정보일반검색-품목-목록-조회) | 목록정보(일반검색) 품목 목록 조회 | - | 13 | 17 |
| [`getThngPrdnmLocplcAccotListInfoInfoPrdnmSearch02`](#getthngprdnmlocplcaccotlistinfoinfoprdnmsearch02--목록정보일반검색-품명-목록-조회) | 목록정보(일반검색) 품명 목록 조회 | - | 8 | 8 |
| [`getThngPrdnmLocplcAccotListInfoInfoLocplcSearch02`](#getthngprdnmlocplcaccotlistinfoinfolocplcsearch02--목록정보일반검색-소재지-목록-조회) | 목록정보(일반검색) 소재지 목록 조회 | - | 9 | 14 |
| [`getThngListClChangeHistInfo02`](#getthnglistclchangehistinfo02--목록정보일반검색-분류변경이력-조회) | 목록정보(일반검색) 분류변경이력 조회 | 12개월 | 8 | 10 |
| [`getLsfgdNdPrdlstChghstlnfoSttus02`](#getlsfgdndprdlstchghstlnfosttus02--목록정보일반검색-품목변경이력-조회) | 목록정보(일반검색) 품목변경이력 조회 | 1개월 | 8 | 7 |
| [`getPrdctClsfcNoUnit2Info02`](#getprdctclsfcnounit2info02--물품분류2단위-내역조회) | 물품분류2단위 내역조회 | - | 8 | 6 |
| [`getPrdctClsfcNoUnit4Info02`](#getprdctclsfcnounit4info02--물품분류4단위-내역조회) | 물품분류4단위 내역조회 | - | 8 | 6 |
| [`getPrdctClsfcNoUnit6Info02`](#getprdctclsfcnounit6info02--물품분류6단위-내역조회) | 물품분류6단위 내역조회 | - | 8 | 6 |
| [`getPrdctClsfcNoUnit8Info02`](#getprdctclsfcnounit8info02--물품분류8단위-내역조회) | 물품분류8단위 내역조회 | - | 8 | 6 |
| [`getPrdctClsfcNoUnit10Info02`](#getprdctclsfcnounit10info02--물품분류10단위-내역조회) | 물품분류10단위 내역조회 | - | 8 | 6 |
| [`getPrdctClsfcNoChgHstry02`](#getprdctclsfcnochghstry02--물품분류변경-이력조회) | 물품분류변경 이력조회 | - | 7 | 12 |

## 오퍼레이션 상세

### `getPrdctIndvAtrbInfoList02` — 품목개별속성정보 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getPrdctIndvAtrbInfoList02`
- 설명: 품목(물품식별)정보에 해당되는 개별 속성 및 속성값 , 측정단위 정보 제공
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 실응답 미확인 (조회 결과 0건) (2026-11-10)
- 참고: Added in the 02 service version; request parameters captured from data.go.kr 활용신청 현황 and response fields from the provider reference document on 2026-11-09.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | ServiceKey | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 조회하고자 하는 물품식별번호 검색(필수) |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | UNSPSC에서 분류된 세뷴류의 품명보다 세분화가 필요한 품명에 부여한 10자리 번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목 고유번호인 8자리 번호 | MCP 요약 노출(`prdctIdntNo`) |
| `prdctIdntNoNm` | 물품규격명 | 500 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본전인 규격사항등이 기록된 품목의 명칭 | MCP 요약 노출(`prdctIdntNoNm`) |
| `attrNm` | 속성명 | 200 | 규격에 대한 속성명 | MCP 요약 노출(`attrNm`) |
| `attrVal` | 속성값 | 4000 | 규격에 대한 속성의 값 | MCP 요약 노출(`attrVal`) |
| `attrUnit` | 측정단위 | 150 | 규격에 대한 속성의 측정 단위 | MCP 요약 노출(`attrUnit`) |

### `getThngGuidanceMapInfo02` — 목록정보(일반검색) 물품안내지도 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getThngGuidanceMapInfo02`
- 설명: 상위 물품분류번호로 검색을 하면 목록정보시스템(일반검색)에서 상위 물품분류번호에 속하는 하위 물품분류번호, 품명, 물품분류관련 설명 등이 조회된다. ▶최상위물품분류ID(upPrdctClsfcNo)가 "root"이며 이 조건으로 조회시 2단위 물품분류번호가 조회됩니다. 2단위의 물품분류ID가 4단위 물품분류번호의 상위 물품분류번호가 됩니다. ex) [1010 : 산동물]의 상위물품번호는 [10: 산동식물및동식물성생산품] ▶검색조건이 없을 경우 최상위 상위물품분류ID=root 데이터가 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: `upPrdctClsfcNo=1111` returned totalCount 4.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `upPrdctClsfcNo` | 상위 물품분류번호 | 선택 | 10 | 상위 물품분류ID Ex) [1111 : 토사석] 입력시 물품분류 토사석의 하위분류인 [111115 : 흙 및 토양] 등에 대한 물품분류정보 제공 |

**응답항목** (7개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctClsfcNo` | 물품분류번호 | 10 | 결과메세지 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 전체 결과 수 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcRltnDscrpt` | 물품분류관련설명 | 4000 | 품명에 대한 분류번호 |  |
| `prdctClsfcNoAplYn` | 물품분류번호적용여부 | 1 | 물품분류번호의 적용여부 |  |
| `prdctClsfcNoUseYn` | 물품분류번호사용여부 | 1 | 물품분류번호의 사용여부 |  |
| `prdctClsfcNoDltYn` | 물품분류번호삭제여부 | 1 | 물품분류번호의 삭제여부 |  |
| `prdctClsfcDivCd` | 물품분류구분코드 | 2 | 물품분류번호 2,4,6,8 단위일 경우에는 물품분류구분코드가 'sp'이고 10단위 물품분류번호(세부품명번호)일 경우는 물품분류코드가 "sn" |  |

### `getThngPrdnmLocplcAccotListInfoInfoPrdlstSearch02` — 목록정보(일반검색) 품목 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getThngPrdnmLocplcAccotListInfoInfoPrdlstSearch02`
- 설명: 목록정보(일반검색) 품목 목록 조회의 검색조건(세부품명번호,물품식별번호,품명 등)을 입력하면 물품이미지(대),물품분류번호,물품식별번호,세부품명번호,품명,영문품명,한글품목명,삭제유무,사용여부,조달업체등록번호,제조업체명 등 조회된다 ▶ 입력변수가 하나라도 있어야 데이터 조회 됨
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: `dtilPrdctClsfcNo=3015159901` and `prdctIdntNo=23060722` returned totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 조회하고자 하는 세부품명번호 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 조회하고자 하는 물품식별번호 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `prdctClsfcNoEngNm` | 영문품명 | 선택 | 200 | 조회하고자 하는 영문품명 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 품명 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `krnPrdctNm` | 한글품목명 | 선택 | 200 | 조회하고자 하는 한글품목명 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 조회시작일시로 조회일시는 물품식별번호 등록일시. 조회종료일시와 같이 입력해야 결과값이 추출됨 "YYYYMMDDHHMM" *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 조회종료일시로 조회일시는 물품식별번호 등록일시. 조회시작일시와 같이 입력해야 결과값이 추출됨 "YYYYMMDDHHMM" *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `chgPrdBgnDt` | 변경기간시작일시 | 선택 | 12 | 변경일시 범위 (시작일시) 'YYYYMMDDHHMM' |
| `chgPrdEndDt` | 변경기간종료일시 | 선택 | 12 | 변경일시 범위 (종료일시) 'YYYYMMDDHHMM' |

**응답항목** (17개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `sno` | 순번 | 5 | 순번 |  |
| `prdctImgLrge` | 물품이미지(대) | 256 | 물품이미지(대) |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 품명에 대한 분류번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명 | 200 | 한글품명에 대한 영문이름 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `prdlstDiv` | 품목구분 | 4 | 품목에 대한 구분 |  |
| `cmpntYn` | 부품여부 | 1 | 부품여부 |  |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `dltYn` | 삭제유무 | 1 | 삭제유무 |  |
| `useYn` | 사용여부 | 1 | 사용여부 | MCP 요약 노출(`useYn`) |
| `prcrmntCorpRgstNo` | 조달업체등록번호 | 8 | 조달업체등록번호 |  |
| `mnfctCorpNm` | 제조업체명 | 4000 | 물품의 제조업체명 |  |
| `rgstDt` | 등록일시 | 19 | 물품식별번호에 대한 정보 등록일시 'YYYY-MM-DD HH24:MI' | MCP 요약 노출(`rgstDt`) |
| `prodctCertList` | 제품인증목록 | 4000 | 해당 제품이 취득한 인증목록 |  |
| `chgDt` | 변경일시 | 19 | 물품식별번호에 대한 정보 변경일시 'YYYY-MM-DD HH24:MI' | MCP 요약 노출(`chgDt`) |

### `getThngPrdnmLocplcAccotListInfoInfoPrdnmSearch02` — 목록정보(일반검색) 품명 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getThngPrdnmLocplcAccotListInfoInfoPrdnmSearch02`
- 설명: 목록정보(일반검색) 품명 목록 조회의 검색조건(물품분류번호, 세부품명번호,영문품명, 품명)을 입력하면 물품분류번호,품명,영문품명,세부품명번호 등 조회된다
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: `prdctClsfcNo=12142106` and `dtilPrdctClsfcNo=1214210601` returned totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 10 | 조회하고자 하는 물품분류번호 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 8 | 조회하고자 하는 세부품명번호 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `prdctClsfcNoEngNm` | 영문품명 | 선택 | 200 | 조회하고자 하는 영문품명 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 품명 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (8개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `sno` | 순번 | 5 | 순번 |  |
| `prdctClsfcNo` | 물품분류번호 | 10 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명 | 200 | 한글품명에 대한 영문이름 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 품명에 대한 분류번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `dtilPrdctClsfcNoEngNm` | 세부영문품명 | 200 | 세부품명번호 10자리에 대한 영문명 |  |
| `dtilPrdctClsfcNoNum` | 세부품명번호건수 | 5 | 세부품명번호 10자리에 대한 매핑건수 |  |

### `getThngPrdnmLocplcAccotListInfoInfoLocplcSearch02` — 목록정보(일반검색) 소재지 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getThngPrdnmLocplcAccotListInfoInfoLocplcSearch02`
- 설명: 목록정보(일반검색) 소재지 목록조회의 검색조건(세부품명번호, 물품식별번호,제조업체명, 제조업체의 지역코드 등)을 입력하면 물품분류번호,품명,영문품명,세부품명번호,지역코드 등 조회된다
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: `dtilPrdctClsfcNo=2611160701` and `prdctIdntNo=23062106` returned totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 조회하고자 하는 세부품명번호 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 조회하고자 하는 물품식별번호 (G2B물품번호) *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `mnfctCorpNm` | 제조업체명 | 선택 | 100 | 조회하고자 하는 물품의 제조업체명 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `krnPrdctNm` | 한글품목명 | 선택 | 200 | 조회하고자 하는 한글품목명 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `rgnCd` | 지역코드 | 선택 | 2 | 조회하고자 하는 제조업체의 지역코드 11 : 서울특별시 26 : 부산광역시 27 : 대구광역시 28 : 인천광역시 29 : 광주광역시 30 : 대전광역시 31 : 울산광역시 36 : 세종특별자치시 41 : 경기도 42 : 강원도 43 : 충청북도 44 : 충청남도 45 : 전라북도 46 : 전라남도 47 : 경상북도 48 : 경상남도 50 : 제주도 51 : 강원특별자치도 52 : 전북특별자치도 12 : 전남광주통합특별시 99 : 기타 *입력값이 없을 경우 현재일로 부터 하루기준 조회. |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (14개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `sno` | 순번 | 5 | 순번 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 품명에 대한 고유번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명 | 100 | 한글품명에 대한 영문이름 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본전인 규격사항등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `dltYn` | 삭제여부 | 1 | 삭제유무 |  |
| `useYn` | 사용여부 | 1 | 사용여부 | MCP 요약 노출(`useYn`) |
| `mnfctCorpNm` | 제조업체명 | 100 | 물품의 제조업체명 |  |
| `rgnCd` | 지역코드 | 10 | 제조업체의 지역코드 |  |
| `rgnNm` | 지역명 | 200 | 제조업체의 지역명 | MCP 요약 노출(`rgnNm`) |
| `rgstDt` | 등록일시 | 19 | 물품식별번호에 대한 정보 등록일시 'YYYY-MM-DD HH24:MI' | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 10 | 물품식별번호에 대한 정보 변경일자 'YYYY-MM-DD HH24:MI' | MCP 요약 노출(`chgDt`) |

### `getThngListClChangeHistInfo02` — 목록정보(일반검색) 분류변경이력 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getThngListClChangeHistInfo02`
- 설명: 목록정보(일반검색) 분류변경이력 조회의 검색조건(현재 물품분류번호)을 입력하면 변경전후물품분류번호,변경전후품명 등 물품분류변경 이력이 조회된다
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 12개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: `inqryDiv=1`, `prdctClsfcNo=811015`, and sample date window returned totalCount 7.
- 호출 조건: inqryDiv=1 searches by prdctClsfcNo; inqryDiv=2 searches by change date (inqryBgnDt/inqryEndDt). Dates with inqryDiv=1 return 08.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 현재 물품분류번호 /변경후물품분류번호로 확인 가능 조회구분 1 일경우 필수 |
| `inqryBgnDt` | 조회기준시작일시 | 선택 | 12 | 검색하고자하는 검색기준시작일시 입력 "YYYYMMDDHHMM" 조회구분 2 일경우 필수 (조회 범위는 최대 12개월로 제한)) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 물품분류번호 기준검색 2: 변경 일시 기준 검색 |
| `inqryEndDt` | 조회기준종료일시 | 선택 | 12 | 검색하고자하는 검색기준종료일시 입력 "YYYYMMDDHHMM" 조회구분 2일경우 필수 (조회 범위는 최대 12개월로 제한) |

**응답항목** (10개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `sno` | 순번 | 5 | 순번 |  |
| `prdctClsfcDiv` | 물품분류구분 | 10 | "물품분류" |  |
| `bfchgPrdctClsfcNo` | 변경전물품분류번호 | 10 | 변경전 물품분류번호 | MCP 요약 노출(`bfchgPrdctClsfcNo`) |
| `bfchgPrdctClsfcNoNm` | 번경전품명 | 200 | 번경전 품명 | MCP 요약 노출(`bfchgPrdctClsfcNoNm`) |
| `afchgPrdctClsfcNo` | 변경후물품분류번호 | 10 | 현재 물품분류번호 | MCP 요약 노출(`afchgPrdctClsfcNo`) |
| `afchgPrdctClsfcNm` | 변경후품명 | 200 | 현재 품명 | MCP 요약 노출(`afchgPrdctClsfcNm`) |
| `chgDivNm` | 변경구분명 | 50 | N:품명변경, C:분류이동 | MCP 요약 노출(`chgDivNm`) |
| `prdctChgreqNo` | 물품변경요청번호 | 13 | 물품변경 요청번호 |  |
| `prdctClsfcDivCd` | 물품분류구분코드 | 2 | "물품분류구분코드 sp:8단위이하품목분류, sn:10단위품목분류" |  |
| `chgDivCd` | 변경구분코드 | 4 | 변경구분코드 |  |

### `getLsfgdNdPrdlstChghstlnfoSttus02` — 목록정보(일반검색) 품목변경이력 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getLsfgdNdPrdlstChghstlnfoSttus02`
- 설명: 목록정보(일반검색) 품목변경이력 조회의 검색조건(물품식별번호)을 입력하면 변경전후물품분류번호,변경전후품명,변경전물품속성값 등 품목변경이력이 조회된다
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 1개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: `inqryDiv=1`, `prdctIdntNo=10001136`, and sample date window returned totalCount 5.
- 호출 조건: inqryDiv=1 searches by prdctIdntNo; inqryDiv=2 searches by change date (inqryBgnDt/inqryEndDt).

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 조회하고자 조회구분 1일경우 필수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자 하는 조회구분 입력 1: 물품식별번호 기준검색 2: 변경 일시 기준 검색 |
| `inqryBgnDt` | 조회기준시작일시 | 선택 | 12 | 검색하고자 하는 검색기준시작일시 입력 "YYYYMMDDHHMM" 조회구분 2일경우 필수 (조회 범위는 최대 1개월로 제한) |
| `inqryEndDt` | 조회기준종료일시 | 선택 | 12 | 검색하고자 하는 검색기준종료일시 입력 "YYYYMMDDHHMM" 조회구분 2일경우 필수 (조회 범위는 최대 1개월로 제한) |

**응답항목** (7개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `sno` | 순번 | 5 | 순번 |  |
| `prdctIdntNo` | 물품식별번호 | 8 | 물품식별번호(품목에 대한 고유번호로서 8자리로 표시) | MCP 요약 노출(`prdctIdntNo`) |
| `bfchgPrdctClsfcNo` | 변경전물품분류번호 | 11 | 변경전 물품분류번호 | MCP 요약 노출(`bfchgPrdctClsfcNo`) |
| `afchgPrdctClsfcNo` | 변경후물품분류번호 | 11 | 변경후 물품분류번호 | MCP 요약 노출(`afchgPrdctClsfcNo`) |
| `bfchgPrdctAttrbtVal` | 변경전물품속성값 | 2000 | 변경전 물품 속성 값 |  |
| `afchgPrdctAttrbtVal` | 변경후물품속성값 | 2000 | 변경후 물품 속성 값 |  |
| `prdctInfoChgDate` | 물품정보변경일자 | 10 | 물품분류 정보의 변경일자 "YYYY-MM-DD" |  |

### `getPrdctClsfcNoUnit2Info02` — 물품분류2단위 내역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getPrdctClsfcNoUnit2Info02`
- 설명: 물품분류2단위 내역조회의 검색조건(물품분류번호시작번호, 물품분류번호종료번호,품명,영문품명)을 입력하면 물품분류번호(2단위),품명(2단위),영문품명(2단위),품명해설 등이 조회된다 ▶ 조달청 물품분류번호는 대분류(Segment) - 중분류(Family) - 소분류(Class) - 세분류(Commodity) 4단계의 계층구조로 구성되며, 각 단계별 2자리의 코드를 가지고 있는 총 8자리의 번호로 되어 있으며 물품분류2단위는 대분류에 해당됨 ▶ 조건 입력을 하지 않을 경우 물품분류2단위 전체 조회.
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: class range `10`-`11` returned totalCount 2.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNoBgnNo` | 물품분류번호시작번호 | 선택 | 2 | 조회하고자 하는 물품분류2단위 시작번호 |
| `prdctClsfcNoEndNo` | 물품분류번호종료번호 | 선택 | 2 | 조회하고자 하는 물품분류2단위 종료번호 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 물품분류명으로 Like 검색 예)조약돌 |
| `prdctClsfcNoEngNm` | 영문품명 | 선택 | 200 | 조회하고자 하는 영문품명 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctClsfcNo` | 물품분류번호(2단위) | 2 | 2단위 물품 분류번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명(2단위) | 200 | 물품에 대한 2단위 물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명(2단위) | 100 | 물품에 대한 2단위 물품분류 영문명 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `prdctClsfcNoNmDscrpt` | 품명해설 | 4000 | 물품 분류에 대한 상세설명 |  |
| `useYn` | 사용여부 | 1 | 물품분류번호의 사용여부 | MCP 요약 노출(`useYn`) |
| `chgDate` | 변경일자 | 10 | 물품분류번호에 대한 정보 변경일자 "YYYY-MM-DD" | MCP 요약 노출(`chgDate`) |

### `getPrdctClsfcNoUnit4Info02` — 물품분류4단위 내역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getPrdctClsfcNoUnit4Info02`
- 설명: 물품분류4단위 내역조회의 검색조건(물품분류번호시작번호, 물품분류번호종료번호, 품명,영문품명 )을 입력하면 물품분류번호(4단위),품명(4단위),영문품명(4단위),품명해설 등이 조회된다 ▶ 조달청 물품분류번호는 대분류(Segment) - 중분류(Family) - 소분류(Class) - 세분류(Commodity) 4단계의 계층구조로 구성되며, 각 단계별 2자리의 코드를 가지고 있는 총 8자리의 번호로 되어 있으며 물품분류4단위는 중분류에 해당됨 ▶ 조건 입력을 하지 않을 경우 물품분류4단위 전체 조회.
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: class range `1010`-`1013` returned totalCount 4.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNoBgnNo` | 물품분류번호시작번호 | 선택 | 4 | 조회하고자 하는 물품분류4단위 시작번호 |
| `prdctClsfcNoEndNo` | 물품분류번호종료번호 | 선택 | 4 | 조회하고자 하는 물품분류4단위 종료번호 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 물품분류명으로 Like 검색 예)조약돌 |
| `prdctClsfcNoEngNm` | 영문품명 | 선택 | 200 | 조회하고자 하는 영문품명 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctClsfcNo` | 물품분류번호(4단위) | 4 | 4단위 물품 분류번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명(4단위) | 200 | 물품에 대한 4단위 물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명(4단위) | 100 | 물품에 대한 4단위 물품분류 영문명 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `prdctClsfcNoNmDscrpt` | 품명해설 | 4000 | 물품 분류에 대한 상세설명 |  |
| `useYn` | 사용여부 | 1 | 물품분류번호의 사용여부 | MCP 요약 노출(`useYn`) |
| `chgDate` | 변경일자 | 10 | 물품분류번호에 대한 정보 변경일자 "YYYY-MM-DD" | MCP 요약 노출(`chgDate`) |

### `getPrdctClsfcNoUnit6Info02` — 물품분류6단위 내역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getPrdctClsfcNoUnit6Info02`
- 설명: 물품분류6단위 내역조회의 검색조건(물품분류번호시작번호,물품분류번호종료번호,품명,영문품명)을 입력하면 물품분류번호(6단위),품명(6단위),영문품명(6단위),품명해설 등이 조회된다 ▶ 조달청 물품분류번호는 대분류(Segment) - 중분류(Family) - 소분류(Class) - 세분류(Commodity) 4단계의 계층구조로 구성되며, 각 단계별 2자리의 코드를 가지고 있는 총 8자리의 번호로 되어 있으며 물품분류6단위는 소분류에 해당됨 ▶ 조건 입력을 하지 않을 경우 물품분류6단위 전체 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: class range `101316`-`101316` returned totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNoBgnNo` | 물품분류번호시작번호 | 선택 | 6 | 조회하고자 하는 물품분류6단위 시작번호 |
| `prdctClsfcNoEndNo` | 물품분류번호종료번호 | 선택 | 6 | 조회하고자 하는 물품분류6단위 종료번호 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 물품분류명으로 Like 검색 예)조약돌 |
| `prdctClsfcNoEngNm` | 영문품명 | 선택 | 200 | 조회하고자 하는 영문품명 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctClsfcNo` | 물품분류번호(6단위) | 6 | 6단위 물품 분류번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명(6단위) | 200 | 물품에 대한 6단위 물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명(6단위) | 100 | 물품에 대한 6단위 물품분류 영문명 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `prdctClsfcNoNmDscrpt` | 품명해설 | 4000 | 물품 분류에 대한 상세설명 |  |
| `useYn` | 사용여부 | 1 | 물품분류번호의 사용여부 | MCP 요약 노출(`useYn`) |
| `chgDate` | 변경일자 | 10 | 물품분류번호에 대한 정보 변경일자 "YYYY-MM-DD" | MCP 요약 노출(`chgDate`) |

### `getPrdctClsfcNoUnit8Info02` — 물품분류8단위 내역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getPrdctClsfcNoUnit8Info02`
- 설명: 물품분류8단위 내역조회의 검색조건(물품분류번호시작번호, 물품분류번호종료번호, 품명,영문품명)을 입력하면 물품분류번호,품명영문품명,품명해설 등이 조회된다 ▶ 조달청 물품분류번호는 대분류(Segment) - 중분류(Family) - 소분류(Class) - 세분류(Commodity) 4단계의 계층구조로 구성되며, 각 단계별 2자리의 코드를 가지고 있는 총 8자리의 번호로 되어 있으며 물품분류8단위는 세분류에 해당됨 ▶ 조건 입력을 하지 않을 경우 물품분류번호 전체 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: class range `10131601`-`10131702` returned totalCount 3.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNoBgnNo` | 물품분류번호시작번호 | 선택 | 8 | 조회하고자 하는 물품분류8단위 시작번호 |
| `prdctClsfcNoEndNo` | 물품분류번호종료번호 | 선택 | 8 | 조회하고자 하는 물품분류8단위 종료번호 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 물품분류명으로 Like 검색 예)조약돌 |
| `prdctClsfcNoEngNm` | 영문품명 | 선택 | 200 | 조회하고자 하는 영문품명 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명 | 100 | 한글품명에 대한 영문이름 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `prdctClsfcNoNmDscrpt` | 품명해설 | 4000 | 물품 분류에 대한 상세설명 |  |
| `useYn` | 사용여부 | 1 | 물품분류번호의 사용여부 | MCP 요약 노출(`useYn`) |
| `chgDate` | 변경일자 | 10 | 물품분류번호에 대한 정보 변경일자 "YYYY-MM-DD" | MCP 요약 노출(`chgDate`) |

### `getPrdctClsfcNoUnit10Info02` — 물품분류10단위 내역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getPrdctClsfcNoUnit10Info02`
- 설명: 물품분류10단위 내역조회의 검색조건(물품분류번호시작번호, 물품분류번호종료번호, 품명, 영문품명)을 입력하면 세부품명번호,세부품명,세부영문품명,세부품명해설,사용여부 등이 조회된다 ▶ 물품분류번호10단위는 세부품명번호로 세분류(Commodity)의 품명보다 세분화가 필요한 품명을 세부품명으로 분류하며, 이에 대응하는 세부품명번호는 물품분류번호 다음에 2자리를 추가하여 10자리 숫자로 이루어짐 ▶ 조건 입력을 하지 않을 경우 물품분류10단위(세부품명분류) 전체 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: detail class range `1013160101`-`1013160102` returned totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `dtilPrdctClsfcNoBgnNo` | 세부품명번호시작번호 | 선택 | 10 | 조회하고자 하는 물품분류10단위 시작번호 |
| `dtilPrdctClsfcNoEndNo` | 세부품명번호종료번호 | 선택 | 10 | 조회하고자 하는 물품분류10단위 종료번호 |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 200 | 조회하고자 하는 물품분류명으로 Like 검색 예)조약돌 |
| `dtilPrdctClsfcNoEngNm` | 세부영문품명 | 선택 | 200 | 조회하고자 하는 세부영문품명 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 10단위 물품 분류번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `dtilPrdctClsfcNoEngNm` | 세부영문품명 | 100 | 세부품명에 대한 영문명 |  |
| `dtilPrdctClsfcNoNmDscrpt` | 세부품명해설 | 100 | 세부품명에 대한 상세설명 |  |
| `useYn` | 사용여부 | 1 | 물품분류번호의 사용여부 | MCP 요약 노출(`useYn`) |
| `chgDate` | 변경일자 | 10 | 물품분류번호에 대한 정보 변경일자 "YYYY-MM-DD" | MCP 요약 노출(`chgDate`) |

### `getPrdctClsfcNoChgHstry02` — 물품분류변경 이력조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02/getPrdctClsfcNoChgHstry02`
- 설명: 물품목록분류(물품분류2단위, 4단위, 6단위, 8단위) 변경이력조회의 검색조건(변경기간시작일자,변경기간종료일자,물품분류번호)을 입력하면 물품분류번호,품명, 변경전후물품분류번호,변경전후물품분류번호명, 변경사유내용 등이 조회된다
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 조달청 물품목록정보 조회. Live verification: `chgPrdBgnDt=20160501`, `chgPrdEndDt=20160719`, `prdctClsfcNo=53102503` returned totalCount 1.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `chgPrdBgnDt` | 변경기간시작일자 | 필수 | 16 | 변경일자 범위 (시작일자) "YYYYMMDD" |
| `chgPrdEndDt` | 변경기간종료일자 | 필수 | 16 | 변경일자 범위 (종료일자) "YYYYMMDD" |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 조회하고자 하는 물품분류번호 (물품분류번호는 2단위, 4단위, 6단위, 8단위로 입력 가능) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (12개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `chgTyCd` | 변경유형코드 | 1 | 변경유형 타입 신규추가시 "I", 변경시 "U", 삭제시 "D" |  |
| `prdctClsfcNo` | 물품분류번호 | 10 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `prdctClsfcNoEngNm` | 영문품명 | 200 | 물품에 대한 분류 영문명 | MCP 요약 노출(`prdctClsfcNoEngNm`) |
| `prdctClsfcNoNmDscrpt` | 품명해설 | 4000 | 물품 분류에 대한 상세설명 |  |
| `rgstDt` | 등록일시 | 10 | 물품분류번호에 대한 정보 등록일자 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 10 | 물품분류번호에 대한 정보 변경일자 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`chgDt`) |
| `afchgPrdctClsfcNo` | 변경후물품분류번호 | 8 | 변경 후 물품분류번호 | MCP 요약 노출(`afchgPrdctClsfcNo`) |
| `afchgPrdctClsfcNoNm` | 변경후물품분류번호명 | 200 | 변경 후 물품분류명 | MCP 요약 노출(`afchgPrdctClsfcNoNm`) |
| `bfchgPrdctClsfcNo` | 변경전물품분류번호 | 8 | 변경 전 물품분류번호 | MCP 요약 노출(`bfchgPrdctClsfcNo`) |
| `bfchgPrdctClsfcNoNm` | 변경전물품분류번호명 | 200 | 변경 전 물품분류명 | MCP 요약 노출(`bfchgPrdctClsfcNoNm`) |
| `chgRsnCntnts` | 변경사유내용 | 4000 | 물품분류번호나 물품분류명이 변경된 사유 |  |
