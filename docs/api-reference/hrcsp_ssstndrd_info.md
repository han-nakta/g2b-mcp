# 나라장터 사전규격정보서비스 (`hrcsp_ssstndrd_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00010 · 엔드포인트: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService`
- 오퍼레이션 20개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 기술용역 · 단계: 이행
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129437](https://www.data.go.kr/data/15129437/openapi.do) · 수정일 2026-08-10
- 참고문서: 조달청_OpenAPI참고자료_나라장터_사전규격정보서비스_1.0.docx (최근 개정 1.0 2026.08 현행화)
- 조달데이터허브: 서비스번호 00010 · 갱신일자 20240805
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_HRCSP_SSSTNDRD_INFO_API_KEY`)

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getPublicPrcureThngInfoThng`](#getpublicprcurethnginfothng--사전규격-물품-목록-조회) | 사전규격 물품 목록 조회 | 366일 | 8 | 23 |
| [`getInsttAcctoThngListInfoThng`](#getinsttacctothnglistinfothng--사전규격-물품-기관별-목록-조회) | 사전규격 물품 기관별 목록 조회 | - | 8 | 23 |
| [`getThngDetailMetaInfoThng`](#getthngdetailmetainfothng--사전규격-물품-품목별-목록-조회) | 사전규격 물품 품목별 목록 조회 | - | 9 | 23 |
| [`getPublicPrcureThngInfoFrgcpt`](#getpublicprcurethnginfofrgcpt--사전규격-외자-목록-조회) | 사전규격 외자 목록 조회 | 366일 | 8 | 22 |
| [`getInsttAcctoThngListInfoFrgcpt`](#getinsttacctothnglistinfofrgcpt--사전규격-외자-기관별-목록-조회) | 사전규격 외자 기관별 목록 조회 | - | 8 | 22 |
| [`getThngDetailMetaInfoFrgcpt`](#getthngdetailmetainfofrgcpt--사전규격-외자-품목별-목록-조회) | 사전규격 외자 품목별 목록 조회 | - | 7 | 22 |
| [`getPublicPrcureThngInfoServc`](#getpublicprcurethnginfoservc--사전규격-용역-목록-조회) | 사전규격 용역 목록 조회 | 366일 | 8 | 23 |
| [`getInsttAcctoThngListInfoServc`](#getinsttacctothnglistinfoservc--사전규격-용역-기관별-목록-조회) | 사전규격 용역 기관별 목록 조회 | - | 8 | 23 |
| [`getThngDetailMetaInfoServc`](#getthngdetailmetainfoservc--사전규격-용역-품목별-목록-조회) | 사전규격 용역 품목별 목록 조회 | - | 9 | 23 |
| [`getPublicPrcureThngInfoCnstwk`](#getpublicprcurethnginfocnstwk--사전규격-공사-목록-조회) | 사전규격 공사 목록 조회 | 366일 | 8 | 22 |
| [`getInsttAcctoThngListInfoCnstwk`](#getinsttacctothnglistinfocnstwk--사전규격-공사-기관별-목록-조회) | 사전규격 공사 기관별 목록 조회 | - | 8 | 22 |
| [`getThngDetailMetaInfoCnstwk`](#getthngdetailmetainfocnstwk--사전규격-공사-품목별-목록-조회) | 사전규격 공사 품목별 목록 조회 | - | 7 | 22 |
| [`getPublicPrcureThngInfoThngPPSSrch`](#getpublicprcurethnginfothngppssrch--나라장터-검색조건에-의한-사전규격-물품-목록-조회) | 나라장터 검색조건에 의한 사전규격 물품 목록 조회 | 366일 | 16 | 23 |
| [`getPublicPrcureThngInfoFrgcptPPSSrch`](#getpublicprcurethnginfofrgcptppssrch--나라장터-검색조건에-의한-사전규격-외자-목록-조회) | 나라장터 검색조건에 의한 사전규격 외자 목록 조회 | 366일 | 15 | 22 |
| [`getPublicPrcureThngInfoServcPPSSrch`](#getpublicprcurethnginfoservcppssrch--나라장터-검색조건에-의한-사전규격-용역-목록-조회) | 나라장터 검색조건에 의한 사전규격 용역 목록 조회 | 366일 | 16 | 23 |
| [`getPublicPrcureThngInfoCnstwkPPSSrch`](#getpublicprcurethnginfocnstwkppssrch--나라장터-검색조건에-의한-사전규격-공사-목록-조회) | 나라장터 검색조건에 의한 사전규격 공사 목록 조회 | 366일 | 14 | 22 |
| [`getPublicPrcureThngOpinionInfoThng`](#getpublicprcurethngopinioninfothng--나라장터-사전규격-물품-규격서-의견-목록-조회) | 나라장터 사전규격 물품 규격서 의견 목록 조회 | - | 8 | 16 |
| [`getPublicPrcureThngOpinionInfoFrgcpt`](#getpublicprcurethngopinioninfofrgcpt--나라장터-사전규격-외자-규격서-의견-목록-조회) | 나라장터 사전규격 외자 규격서 의견 목록 조회 | - | 7 | 16 |
| [`getPublicPrcureThngOpinionInfoServc`](#getpublicprcurethngopinioninfoservc--나라장터-사전규격-용역-규격서-의견-목록-조회) | 나라장터 사전규격 용역 규격서 의견 목록 조회 | - | 8 | 16 |
| [`getPublicPrcureThngOpinionInfoCnstwk`](#getpublicprcurethngopinioninfocnstwk--나라장터-사전규격-공사-규격서-의견-목록-조회) | 나라장터 사전규격 공사 규격서 의견 목록 조회 | - | 8 | 16 |

## 오퍼레이션 상세

### `getPublicPrcureThngInfoThng` — 사전규격 물품 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoThng`
- 설명: 검색조건을 조회구분, 등록일시범위, 변경일시범위, 사전규격등록번호로 입력하여 물품에 대한 사전규격등록번호, 품명, 발주기관명, 수요기관명, 관련 규격문서파일 등 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 변경일시 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 'YYYYMMDDHHMM' 조회구분이 1과 3인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 'YYYYMMDDHHMM' 조회구분이 1과 3인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관의 명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 200 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 200 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 200 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 200 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 200 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 ‘입찰공고번호1,입찰공고번호2’ |  |

### `getInsttAcctoThngListInfoThng` — 사전규격 물품 기관별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getInsttAcctoThngListInfoThng`
- 설명: 물품에 대한 사전규격정보를 기관별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 발주기관명, 실수요기관명 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 물품에 대한 나라장터 사전규격정보 기관별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 접수일시 기준 조회시작 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 등록일시 기준 조회종료 ‘YYYYMMDDHHMM' * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `orderInsttNm` | 발주기관명 | 선택 | 200 | 검색하고자 하는 발주기관명 |
| `rlDminsttNm` | 실수요기관명 | 선택 | 200 | 검색하고자 하는 실수요기관명 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관의 명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 200 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 200 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 200 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 200 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 200 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 |  | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getThngDetailMetaInfoThng` — 사전규격 물품 품목별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getThngDetailMetaInfoThng`
- 설명: 물품에 대한 사전규격정보를 품목별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 품명으로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 물품에 대한 나라장터 사전규격정보 품목별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 접수일시 기준 조회시작 “YYYYMMDDHHMM”* 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 접수일시 기준 조회종료 “YYYYMMDDHHMM”* 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 검색하고자하는 세부품명번호 |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 200 | 검색하고자하는 세부품명 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자 하는 품명(사업명)/물품분류명 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관의 명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 200 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 200 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 200 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 200 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 200 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 |  | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getPublicPrcureThngInfoFrgcpt` — 사전규격 외자 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoFrgcpt`
- 설명: 검색조건을 조회구분, 등록일시범위, 변경일시범위, 사전규격등록번호로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 외자에 대한 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 변경일시 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회시작 ‘YYYYMMDDHHMM' * 입력값이 없을 경우 현재일로부터 하루기준 조회 조회구분이 1인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 ‘YYYYMMDDHHMM' * 입력값이 없을 경우 현재일로부터 하루기준 조회 조회구분이 1인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(달러) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getInsttAcctoThngListInfoFrgcpt` — 사전규격 외자 기관별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getInsttAcctoThngListInfoFrgcpt`
- 설명: 외자에 대한 사전규격정보를 기관별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 발주기관명, 수요기관명으로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 외자에 대한 나라장터 사전규격정보 기관별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회시작 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `orderInsttNm` | 발주기관명 | 선택 | 200 | 검색하고자하는 발주기관명 |
| `rlDminsttNm` | 실수요기관명 | 선택 | 200 | 검색하고자하는 실수요기관명 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(달러) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getThngDetailMetaInfoFrgcpt` — 사전규격 외자 품목별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getThngDetailMetaInfoFrgcpt`
- 설명: 외자에 대한 사전규격정보를 품목별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 품명으로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 외자에 대한 나라장터 사전규격정보 품목별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회시작 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자하는 품명(사업명)/물품분류명 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(달러) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getPublicPrcureThngInfoServc` — 사전규격 용역 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoServc`
- 설명: 검색조건을 조회구분, 등록일시범위, 변경일시범위, 사전규격등록번호로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 용역에 대한 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 변경일시 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getInsttAcctoThngListInfoServc` — 사전규격 용역 기관별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getInsttAcctoThngListInfoServc`
- 설명: 용역에 대한 사전규격정보를 기관별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 발주기관명, 수요기관명으로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 용역에 대한 나라장터 사전규격정보 기관별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회시작 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `orderInsttNm` | 발주기관명 | 선택 | 200 | 검색하고자하는 발주기관명 |
| `rlDminsttNm` | 실수요기관명 | 선택 | 200 | 검색하고자하는 실수요기관명 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getThngDetailMetaInfoServc` — 사전규격 용역 품목별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getThngDetailMetaInfoServc`
- 설명: 용역에 대한 사전규격정보를 품목별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 품명, 세부품명, 세부품명번호로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 용역에 대한 나라장터 사전규격정보 품목별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회시작 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 검색하고자하는 세부품명번호 |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 200 | 검색하고자하는 세부품명 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자하는 품명(사업명)/물품분류명 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getPublicPrcureThngInfoCnstwk` — 사전규격 공사 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoCnstwk`
- 설명: 검색조건을 조회구분, 등록일시범위, 변경일시범위, 사전규격등록번호로 입력하여 공사에 대한 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 변경일시 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 등록일시 기준 조회시작 ‘YYYYMMDDHHMM' * 입력값이 없을 경우 현재일로부터 하루기준 조회 조회구분이 1인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 ‘YYYYMMDDHHMM' * 입력값이 없을 경우 현재일로부터 하루기준 조회 조회구분이 1인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getInsttAcctoThngListInfoCnstwk` — 사전규격 공사 기관별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getInsttAcctoThngListInfoCnstwk`
- 설명: 공사에 대한 사전규격정보를 기관별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 발주기관명, 수요기관명으로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 공사에 대한 나라장터 사전규격정보 기관별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회시작 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `orderInsttNm` | 발주기관명 | 선택 | 200 | 검색하고자하는 발주기관명 |
| `rlDminsttNm` | 실수요기관명 | 선택 | 200 | 검색하고자하는 실수요기관명 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getThngDetailMetaInfoCnstwk` — 사전규격 공사 품목별 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getThngDetailMetaInfoCnstwk`
- 설명: 공사에 대한 사전규격정보를 품목별로 조회할 수 있는 오퍼레이션으로 검색조건을 등록일시범위, 품명으로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 공사에 대한 나라장터 사전규격정보 품목별 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 메타데이터 기준으로 요청변수와 제공자료 컬럼을 반영했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회시작 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 접수일시 기준 조회종료 “YYYYMMDDHHMM” * 입력값이 없을 경우 현재일로부터 하루기준 조회 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자하는 품명(사업명)/물품분류명 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 “YYYY-MM-DD HH:MM:SS” |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규걱서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getPublicPrcureThngInfoThngPPSSrch` — 나라장터 검색조건에 의한 사전규격 물품 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoThngPPSSrch`
- 설명: 검색조건을 조회구분, 접수일시범위, 사전규격등록번호, 참조번호, 공고기관코드, 공고기관명, 수요기관코드, 수요기관명, 품명, SW사업대상여부, 세부품명번호로 입력하여 물품에 대한 사전규격등록번호, 품명, 발주기관명, 수요기관명, 관련 규격문서파일 등 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 나라장터 검색조건형 operation으로 기관/수요기관/품목/SW사업여부 등 추가 검색조건을 지원한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 참조번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수시작일자 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수종료일자 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격의 등록번호 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 검색하고자하는 품명 분류번호 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `ntceInsttNm` | 공고기관명 | 선택 | 200 | 검색하고자하는 공고기관명 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자하는 품명(사업명)/물품분류명 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `swBizObjYn` | SW사업대상여부 | 선택 | 1 | 검색하고자하는 SW사업대상여부 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관의 명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 200 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 200 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 200 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 200 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 200 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 ‘입찰공고번호1,입찰공고번호2’ |  |

### `getPublicPrcureThngInfoFrgcptPPSSrch` — 나라장터 검색조건에 의한 사전규격 외자 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoFrgcptPPSSrch`
- 설명: 검색조건을 조회구분, 접수일시범위, 사전규격등록번호, 참조번호, 공고기관코드, 공고기관명, 수요기관코드, 수요기관명, 품명, SW사업대상여부로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 외자에 대한 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 나라장터 검색조건형 operation으로 기관/수요기관/품목/SW사업여부 등 추가 검색조건을 지원한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 참조번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수시작일자 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수종료일자 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격의 등록번호 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `ntceInsttNm` | 공고기관명 | 선택 | 200 | 검색하고자하는 공고기관명 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자하는 품명(사업명)/물품분류명 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `swBizObjYn` | SW사업대상여부 | 선택 | 1 | 검색하고자하는 SW사업대상여부 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(달러) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 ‘입찰공고번호1,입찰공고번호2’ |  |

### `getPublicPrcureThngInfoServcPPSSrch` — 나라장터 검색조건에 의한 사전규격 용역 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoServcPPSSrch`
- 설명: 검색조건을 조회구분, 접수일시범위, 사전규격등록번호, 참조번호, 공고기관코드, 공고기관명, 수요기관코드, 수요기관명, 품명, SW사업대상여부, 세부품명번호 로 입력하여 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 용역에 대한 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 나라장터 검색조건형 operation으로 기관/수요기관/품목/SW사업여부 등 추가 검색조건을 지원한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 참조번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수시작일자 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수종료일자 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격의 등록번호 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 검색하고자하는 품명 분류번호 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `ntceInsttNm` | 공고기관명 | 선택 | 200 | 검색하고자하는 공고기관명 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자하는 품명(사업명)/물품분류명 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `swBizObjYn` | SW사업대상여부 | 선택 | 1 | 검색하고자하는 SW사업대상여부 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `prdctDtlList` | 물품상세목록 | 4000 | 물품상세목록 [사전규격물품순번^세부품명번호^세부품명],[사전규격물품순번^세부품명번호^세부품명] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 |  |

### `getPublicPrcureThngInfoCnstwkPPSSrch` — 나라장터 검색조건에 의한 사전규격 공사 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngInfoCnstwkPPSSrch`
- 설명: 검색조건을 조회구분, 접수일시범위, 사전규격등록번호, 참조번호, 공고기관코드, 공고기관명, 수요기관코드, 수요기관명, 품명으로 입력하여 공사에 대한 사전규격등록번호, 품명, 발주기관, 수요기관, 관련 규격문서파일 등 나라장터 사전규격정보목록을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 나라장터 검색조건형 operation으로 기관/수요기관/품목/SW사업여부 등 추가 검색조건을 지원한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 3. 참조번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수시작일자 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 사전규격의 접수종료일자 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격의 등록번호 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `ntceInsttNm` | 공고기관명 | 선택 | 200 | 검색하고자하는 공고기관명 |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 검색하고자하는 품명(사업명)/물품분류명 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 20 | 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `refNo` | 참조번호 | 105 | 참조번호 |  |
| `prdctClsfcNoNm` | 품명 | 200 | 품명(사업명)/물품분류명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관명 |  |
| `rlDminsttNm` | 실수요기관명 | 200 | 실수요기관명 |  |
| `asignBdgtAmt` | 배정예산금액 | 22 | 배정예산액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `rcptDt` | 접수일시 | 19 | 접수일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `opninRgstClseDt` | 의견등록마감일시 | 19 | 의견등록마감일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `ofclTelNo` | 담당자전화번호 | 25 | 사전규격정보의 담당자전화번호 | 민감: 전화/팩스/담당자 |
| `ofclNm` | 담당자명 | 35 | 사전규격정보의 담당자명 | 민감: 담당자 |
| `swBizObjYn` | SW사업대상여부 | 1 | SW사업대상여부 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 납품기한일시 ‘YYYY-MM-DD HH:MM:SS’ |  |
| `dlvrDaynum` | 납품일수 | 5 | 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `specDocFileUrl1` | 규격문서파일URL1 | 255 | 규격서화일1 |  |
| `specDocFileUrl2` | 규격문서파일URL2 | 255 | 규격서화일2 |  |
| `specDocFileUrl3` | 규격문서파일URL3 | 255 | 규격서화일3 |  |
| `specDocFileUrl4` | 규격문서파일URL4 | 255 | 규격서화일4 |  |
| `specDocFileUrl5` | 규격문서파일URL5 | 255 | 규격서화일5 |  |
| `rgstDt` | 등록일시 | 19 | 등록일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 19 | 변경일시 ‘YYYY-MM-DD HH:MM:SS’ | MCP 요약 노출(`chgDt`) |
| `bidNtceNoList` | 입찰공고번호목록 | 1000 | 관련된 입찰공고번호 목록 입찰공고번호1,입찰공고번호2 |  |

### `getPublicPrcureThngOpinionInfoThng` — 나라장터 사전규격 물품 규격서 의견 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngOpinionInfoThng`
- 설명: 검색조건을 조회구분, 등록일시범위, 사전규격등록번호로 입력하여 사전규격등록번호, 참조번호, 의견제목, 작성업체명, 작성자명, 입력일시, 작성자전화번호, 작성자이메일, 관련 규격서의견파일, 의견내용 등 나라장터 사전규격 물품 규격서 의견 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 규격서 의견 목록 조회 operation이며 bfSpecRgstNo 기준 조회가 중요하다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (16개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `refNo` | 참조번호 | 6 | 참조번호 |  |
| `opninNo` | 의견번호 | 10 | 사전규격정보의 의견번호 | MCP 요약 노출(`opninNo`) |
| `rplyNo` | 답변번호 | 10 | 사전규격정보의 답변번호 |  |
| `opninTitl` | 의견제목 | 300 | 사전규격정보 의견/답변 제목 |  |
| `mkngCorpNm` | 작성업체명 | 100 | 사전규격정보 의견/답변 제출 업체명 |  |
| `mkrNm` | 작성자명 | 35 | 사전규격정보 의견/답변 작성자명 |  |
| `inptDt` | 입력일시 | 19 | 사전규격정보 의견/답변 등록일시 | MCP 요약 노출(`inptDt`) |
| `mkrTel` | 작성자전화번호 | 25 | 사전규격정보 의견/답변 제출 작성자 전화번호 | 민감: 전화/팩스 |
| `mkrEmail` | 작성자이메일 | 100 | 사전규격정보 의견/답변 작성자 이메일 주소 | 민감: 이메일 |
| `specDocOpninFileUrl1` | 규격서의견파일URL1 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일1 |  |
| `specDocOpninFileUrl2` | 규격서의견파일URL2 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일2 |  |
| `specDocOpninFileUrl3` | 규격서의견파일URL3 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일3 |  |
| `specDocOpninFileUrl4` | 규격서의견파일URL4 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일4 |  |
| `specDocOpninFileUrl5` | 규격서의견파일URL5 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일5 |  |
| `opninCntnts` | 의견내용 | 800 | 사전규격정보 의견/답변 내용 |  |

### `getPublicPrcureThngOpinionInfoFrgcpt` — 나라장터 사전규격 외자 규격서 의견 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngOpinionInfoFrgcpt`
- 설명: 검색조건을 조회구분, 등록일시범위, 사전규격등록번호로 입력하여 사전규격등록번호, 참조번호, 의견제목, 작성업체명, 작성자명, 입력일시, 작성자전화번호, 작성자이메일, 관련 규격서의견파일, 의견내용 등 나라장터 사전규격 외자 규격서 의견 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 규격서 의견 목록 조회 operation이며 bfSpecRgstNo 기준 조회가 중요하다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (16개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `refNo` | 참조번호 | 6 | 참조번호 |  |
| `opninNo` | 의견번호 | 10 | 사전규격정보의 의견번호 | MCP 요약 노출(`opninNo`) |
| `rplyNo` | 답변번호 | 10 | 사전규격정보의 답변번호 |  |
| `opninTitl` | 의견제목 | 300 | 사전규격정보 의견/답변 제목 |  |
| `mkngCorpNm` | 작성업체명 | 100 | 사전규격정보 의견/답변 제출 업체명 |  |
| `mkrNm` | 작성자명 | 35 | 사전규격정보 의견/답변 작성자명 |  |
| `inptDt` | 입력일시 | 19 | 사전규격정보 의견/답변 등록일시 | MCP 요약 노출(`inptDt`) |
| `mkrTel` | 작성자전화번호 | 25 | 사전규격정보 의견/답변 제출 작성자 전화번호 | 민감: 전화/팩스 |
| `mkrEmail` | 작성자이메일 | 100 | 사전규격정보 의견/답변 작성자 이메일 주소 | 민감: 이메일 |
| `specDocOpninFileUrl1` | 규격서의견파일URL1 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일1 |  |
| `specDocOpninFileUrl2` | 규격서의견파일URL2 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일2 |  |
| `specDocOpninFileUrl3` | 규격서의견파일URL3 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일3 |  |
| `specDocOpninFileUrl4` | 규격서의견파일URL4 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일4 |  |
| `specDocOpninFileUrl5` | 규격서의견파일URL5 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일5 |  |
| `opninCntnts` | 의견내용 | 800 | 사전규격정보 의견/답변 내용 |  |

### `getPublicPrcureThngOpinionInfoServc` — 나라장터 사전규격 용역 규격서 의견 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngOpinionInfoServc`
- 설명: 검색조건을 조회구분, 등록일시범위, 사전규격등록번호로 입력하여 사전규격등록번호, 참조번호, 의견제목, 작성업체명, 작성자명, 입력일시, 작성자전화번호, 작성자이메일, 관련 규격서의견파일, 의견내용 등 나라장터 사전규격 용역 규격서 의견 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 규격서 의견 목록 조회 operation이며 bfSpecRgstNo 기준 조회가 중요하다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (16개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `refNo` | 참조번호 | 6 | 참조번호 |  |
| `opninNo` | 의견번호 | 10 | 사전규격정보의 의견번호 | MCP 요약 노출(`opninNo`) |
| `rplyNo` | 답변번호 | 10 | 사전규격정보의 답변번호 |  |
| `opninTitl` | 의견제목 | 300 | 사전규격정보 의견/답변 제목 |  |
| `mkngCorpNm` | 작성업체명 | 100 | 사전규격정보 의견/답변 제출 업체명 |  |
| `mkrNm` | 작성자명 | 35 | 사전규격정보 의견/답변 작성자명 |  |
| `inptDt` | 입력일시 | 19 | 사전규격정보 의견/답변 등록일시 | MCP 요약 노출(`inptDt`) |
| `mkrTel` | 작성자전화번호 | 25 | 사전규격정보 의견/답변 제출 작성자 전화번호 | 민감: 전화/팩스 |
| `mkrEmail` | 작성자이메일 | 100 | 사전규격정보 의견/답변 작성자 이메일 주소 | 민감: 이메일 |
| `specDocOpninFileUrl1` | 규격서의견파일URL1 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일1 |  |
| `specDocOpninFileUrl2` | 규격서의견파일URL2 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일2 |  |
| `specDocOpninFileUrl3` | 규격서의견파일URL3 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일3 |  |
| `specDocOpninFileUrl4` | 규격서의견파일URL4 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일4 |  |
| `specDocOpninFileUrl5` | 규격서의견파일URL5 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일5 |  |
| `opninCntnts` | 의견내용 | 800 | 사전규격정보 의견/답변 내용 |  |

### `getPublicPrcureThngOpinionInfoCnstwk` — 나라장터 사전규격 공사 규격서 의견 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService/getPublicPrcureThngOpinionInfoCnstwk`
- 설명: 검색조건을 조회구분, 등록일시범위, 사전규격등록번호로 입력하여 사전규격등록번호, 참조번호, 의견제목, 작성업체명, 작성자명, 입력일시, 작성자전화번호, 작성자이메일, 관련 규격서의견파일, 의견내용 등 나라장터 사전규격 공사 규격서 의견 목록을 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: inqryDiv=1은 접수일시 기준 기간 조회, inqryDiv=2는 사전규격등록번호(bfSpecRgstNo) 기준 조회 패턴이다. 규격서 의견 목록 조회 operation이며 bfSpecRgstNo 기준 조회가 중요하다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1. 접수일시 2. 사전규격등록번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 'YYYYMMDDHHMM' 조회구분이 1인 경우 필수 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 13 | 검색하고자하는 사전규격등록번호 조회구분이 2인 경우 필수 |

**응답항목** (16개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bfSpecRgstNo` | 사전규격등록번호 | 13 | 사전규격등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `refNo` | 참조번호 | 6 | 참조번호 |  |
| `opninNo` | 의견번호 | 10 | 사전규격정보의 의견번호 | MCP 요약 노출(`opninNo`) |
| `rplyNo` | 답변번호 | 10 | 사전규격정보의 답변번호 |  |
| `opninTitl` | 의견제목 | 300 | 사전규격정보 의견/답변 제목 |  |
| `mkngCorpNm` | 작성업체명 | 100 | 사전규격정보 의견/답변 제출 업체명 |  |
| `mkrNm` | 작성자명 | 35 | 사전규격정보 의견/답변 작성자명 |  |
| `inptDt` | 입력일시 | 19 | 사전규격정보 의견/답변 등록일시 | MCP 요약 노출(`inptDt`) |
| `mkrTel` | 작성자전화번호 | 25 | 사전규격정보 의견/답변 제출 작성자 전화번호 | 민감: 전화/팩스 |
| `mkrEmail` | 작성자이메일 | 100 | 사전규격정보 의견/답변 작성자 이메일 주소 | 민감: 이메일 |
| `specDocOpninFileUrl1` | 규격서의견파일URL1 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일1 |  |
| `specDocOpninFileUrl2` | 규격서의견파일URL2 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일2 |  |
| `specDocOpninFileUrl3` | 규격서의견파일URL3 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일3 |  |
| `specDocOpninFileUrl4` | 규격서의견파일URL4 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일4 |  |
| `specDocOpninFileUrl5` | 규격서의견파일URL5 | 200 | 사전규격정보 의견/답변 등록시 첨부한 파일5 |  |
| `opninCntnts` | 의견내용 | 800 | 사전규격정보 의견/답변 내용 |  |
