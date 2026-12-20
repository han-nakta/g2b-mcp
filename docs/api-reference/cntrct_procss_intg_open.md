# 나라장터 계약과정통합공개서비스 (`cntrct_procss_intg_open`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00003 · 엔드포인트: `https://apis.data.go.kr/1230000/ao/CntrctProcssIntgOpenService`
- 오퍼레이션 4개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 일반용역 · 단계: 계약
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129459](https://www.data.go.kr/data/15129459/openapi.do) · 수정일 2026-05-15
- 참고문서: 조달청_OpenAPI참고자료_나라장터_계약과정통합공개서비스_1.0.docx (최근 개정 1.0 2025 최초 개정)
- 조달데이터허브: 서비스번호 00003 · 갱신일자 20240830
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_CNTRCT_PROCSS_INTG_OPEN_API_KEY`)
- 공지: ※ 관련 법령에 따라 사전규격정보 또는 발주계획정보가 존재하지 않아 발주계획번호가 없거나 사전규격등록번호가 존재하지 않는 입찰 또는 계약건이 존재할 수 있습니다.
- 공지: ※ 기관담당자가 전자조달시스템(나라장터)에서 조달 업무 전체를 모두 처리하지 않은 경우가 존재할 수 있으므로 입찰공고가 없는 계약건이 존재하거나 낙찰정보, 개찰정보가 존재하지 않는 입찰공고가 존재할 수 있습니다.

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getCntrctProcssIntgOpenFrgcpt`](#getcntrctprocssintgopenfrgcpt--계약과정통합공개정보에-대한-외자조회) | 계약과정통합공개정보에 대한 외자조회 | - | 10 | 21 |
| [`getCntrctProcssIntgOpenThng`](#getcntrctprocssintgopenthng--계약과정통합공개정보에-대한-물품조회) | 계약과정통합공개정보에 대한 물품조회 | - | 10 | 21 |
| [`getCntrctProcssIntgOpenServc`](#getcntrctprocssintgopenservc--계약과정통합공개정보에-대한-용역조회) | 계약과정통합공개정보에 대한 용역조회 | - | 10 | 21 |
| [`getCntrctProcssIntgOpenCnstwk`](#getcntrctprocssintgopencnstwk--계약과정통합공개정보에-대한-공사조회) | 계약과정통합공개정보에 대한 공사조회 | - | 10 | 21 |

## 오퍼레이션 상세

### `getCntrctProcssIntgOpenFrgcpt` — 계약과정통합공개정보에 대한 외자조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/CntrctProcssIntgOpenService/getCntrctProcssIntgOpenFrgcpt`
- 설명: 사용자가 [입찰공고번호,사전규격등록번호,발주계획번호,조달요청번호] 중 한 번호를 알고 있는 경우 해당 외자입찰공고의 업무 진행과정(발주계획번호,사업명,발주기관명,사전규격등록번호,입찰공고명,낙찰업체명,낙찰금액,낙찰률,계약번호,계약건명 등)을 조회 단, 입찰공고번호는 입찰공고차수를 입력하지 않아도 관련 공고 정보조회 가능
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 실응답 미확인 (조회 결과 0건) (2026-11-10)
- 참고: 계약과정통합공개정보 조회. `inqryDiv=1`과 대표 입찰공고번호/차수 조합으로 live rows를 확인했다. 검증 가능한 샘플: `inqryDiv=1 bidNtceNo=20160312130` `bidNtceOrd=000`.
- 호출 조건: Looks up one procurement by identifier; a date range is not accepted. inqryDiv=1 with bidNtceNo, 2 with bfSpecRgstNo, 3 with orderPlanNo, 4 with prcrmntReqNo.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자 하는 조회구분 1.입찰공고번호(선택: 입찰공고차수), 2.사전규격등록번호, 3.발주계획번호, 4.조달요청번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 11 | 검색하고자 하는 입찰공고번호(조회구분 1인 경우 필수 |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 2 | 검색하고자 하는 입찰공고번호에 따른 공고 차수 (조회구분 1인 경우 선택 |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 10 | 검색하고자 하는 입찰공고내역의 사전규격등록번호(조회구분 2인 경우 필수) |
| `orderPlanNo` | 발주계획번호 | 선택 | 40 | 검색하고자 하는 입찰공고내역의 발주계획번호 (조회구분 3인 경우 필수) |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 13 | 검색하고자 하는 입찰공고내역의 조달요청번호(조회구분 4인 경우 필수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (21개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `orderPlanNo` | 발주계획번호 | 40 | 발주계획번호는 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주차수(2)로 구성(발주차수를 제외하면 발주계획통합번호임) |  |
| `orderBizNm` | 발주사업명 | 400 | 발주사업에 대한 사업 명 |  |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `orderYm` | 발주년월 | 7 | 발주 년월 "YYYY-MM" |  |
| `prcrmntMethdNm` | 조달방식명 | 200 | 조달 방식에 대한 명 |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 200 | 계약체결방법에 대한 명 | MCP 요약 노출(`contract_method`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 10 | 사전규격 등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `bfSpecBizNm` | 사전규격사업명 | 200 | 사전규격 사업명 |  |
| `bfSpecDminsttNm` | 사전규격수요기관명 | 200 | 사전규격 수요기관명 |  |
| `bfSpecNtceInsttNm` | 사전규격공고기관명 | 200 | 사전규격 공고기관명 |  |
| `opninRgstClseDt` | 의견등록마감일시 | 10 | 의견등록 마감일시 "YYYY-MM-DD HH:MM" |  |
| `bidNtceNo` | 입찰공고번호 | 11 | 입찰에 대한 공고번호 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 2 | 입찰공고번호에 따른 공고 차수 | MCP 요약 노출(`bidNtceOrd`) |
| `prcrmntReqNo` | 조달요청번호 | 13 | 조달요청번호 | MCP 요약 노출(`prcrmntReqNo`) |
| `bidNtceNm` | 입찰공고명 | 100 | 입찰공고의 명 | MCP 요약 노출(`title`) |
| `bidDminsttNm` | 입찰수요기관명 | 200 | 입찰공고 수요기관 명 |  |
| `bidMthdNm` | 입찰방법명 | 200 | 입찰방법명 예) 직찰, 우편, 상시 |  |
| `bidNtceDt` | 입찰공고일시 | 16 | 입찰 공고 일시 "YYYY-MM-DD HH:MM" | MCP 요약 노출(`notice_date`) |
| `bidwinrInfoList` | 낙찰자정보목록 | 4000 | 낙찰정보 [순번^낙찰업체명^낙찰업체사업자번호^대표자명^낙찰금액(원화,원)^낙찰률^참가업체수^개찰일시(YYYY-MM-DD HH:MM)] | 민감: 목록 안에 담당자/대표자/연락처 포함 |
| `cntrctInfoList` | 계약정보목록 | 4000 | 입찰공고의 입찰공고번호와 연관된 계약정보목록제공 [순번^계약번호^계약명^계약기관명^계약수요기관명^계약체결방법명^계약금액(원화,원)^계약일자(YYYY-MM-DD)] |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 40 | 발주계획통합번호는 발주계획번호에서 발주차수(2)를 제외한 번호임 | MCP 요약 노출(`orderPlanUntyNo`) |

### `getCntrctProcssIntgOpenThng` — 계약과정통합공개정보에 대한 물품조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/CntrctProcssIntgOpenService/getCntrctProcssIntgOpenThng`
- 설명: 사용자가 [입찰공고번호,사전규격등록번호,발주계획번호,조달요청번호] 중 한 번호를 알고 있는 경우 해당 물품입찰공고의 업무 진행과정(발주계획번호,사업명,발주기관명,사전규격등록번호,입찰공고명,낙찰업체명,낙찰금액,낙찰률,계약번호,계약건명 등)을 조회 단, 입찰공고번호는 입찰공고차수를 입력하지 않아도 관련 공고 정보조회 가능
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 계약과정통합공개정보 조회. `inqryDiv=1`과 대표 입찰공고번호/차수 조합으로 live rows를 확인했다. 검증 가능한 샘플: `inqryDiv=1 bidNtceNo=[PHONE_REDACTED]` `bidNtceOrd=000`.
- 호출 조건: Looks up one procurement by identifier; a date range is not accepted. inqryDiv=1 with bidNtceNo, 2 with bfSpecRgstNo, 3 with orderPlanNo, 4 with prcrmntReqNo.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자 하는 조회구분 1.입찰공고번호(선택: 입찰공고차수), 2.사전규격등록번호, 3.발주계획번호, 4.조달요청번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 11 | 검색하고자 하는 입찰공고번호(조회구분 1인 경우 필수 |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 2 | 검색하고자 하는 입찰공고번호에 따른 공고 차수 (조회구분 1인 경우 선택) |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 10 | 검색하고자 하는 입찰공고내역의 사전규격등록번호(조회구분 2인 경우 필수) |
| `orderPlanNo` | 발주계획번호 | 선택 | 40 | 검색하고자하는 입찰공고내역의 발주계획번호 (조회구분 3인 경우 필수) |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 13 | 검색하고자하는 입찰공고내역의 조달요청번호(조회구분 4인 경우 필수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (21개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `orderPlanNo` | 발주계획번호 | 40 | 발주계획번호는 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주차수(2)로 구성(발주차수를 제외하면 발주계획통합번호임) |  |
| `orderBizNm` | 발주사업명 | 400 | 발주사업에 대한 사업 명 |  |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `orderYm` | 발주년월 | 7 | 발주 년월 "YYYY-MM" |  |
| `prcrmntMethdNm` | 조달방식명 | 200 | 조달 방식에 대한 명 |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 200 | 계약체결방법에 대한 명 | MCP 요약 노출(`contract_method`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 10 | 사전규격 등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `bfSpecBizNm` | 사전규격사업명 | 200 | 사전규격 사업명 |  |
| `bfSpecDminsttNm` | 사전규격수요기관명 | 200 | 사전규격 수요기관명 |  |
| `bfSpecNtceInsttNm` | 사전규격공고기관명 | 200 | 사전규격 공고기관명 |  |
| `opninRgstClseDt` | 의견등록마감일시 | 10 | 의견등록 마감일시 "YYYY-MM-DD HH:MM" |  |
| `bidNtceNo` | 입찰공고번호 | 11 | 입찰에 대한 공고번호 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 2 | 입찰공고번호에 따른 공고 차수 | MCP 요약 노출(`bidNtceOrd`) |
| `prcrmntReqNo` | 조달요청번호 | 13 | 조달요청번호 | MCP 요약 노출(`prcrmntReqNo`) |
| `bidNtceNm` | 입찰공고명 | 100 | 입찰공고의 명 | MCP 요약 노출(`title`) |
| `bidDminsttNm` | 입찰수요기관명 | 200 | 입찰공고 수요기관 명 |  |
| `bidMthdNm` | 입찰방법명 | 200 | 입찰방법명 예) 직찰, 우편, 상시 |  |
| `bidNtceDt` | 입찰공고일시 | 16 | 입찰 공고 일시 "YYYY-MM-DD HH:MM" | MCP 요약 노출(`notice_date`) |
| `bidwinrInfoList` | 낙찰자정보목록 | 4000 | 입찰공고정보의 입찰공고번호와 연결된 낙찰자정보목록 [순번^낙찰업체명^낙찰업체사업자번호^대표자명^낙찰금액(원화,원)^낙찰률^참가업체수^개찰일시(YYYY-MM-DD)] | 민감: 목록 안에 담당자/대표자/연락처 포함 |
| `cntrctInfoList` | 계약정보목록 | 4000 | 입찰공고의 입찰공고번호와 연관된 계약정보목록제공 [순번^계약번호^계약명^계약기관명^계약수요기관명^계약체결방법명^계약금액(원화,원)^계약일자(YYYY-MM-DD)] |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 40 | 발주계획통합번호는 발주계획번호에서 발주차수(2)를 제외한 번호임 | MCP 요약 노출(`orderPlanUntyNo`) |

### `getCntrctProcssIntgOpenServc` — 계약과정통합공개정보에 대한 용역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/CntrctProcssIntgOpenService/getCntrctProcssIntgOpenServc`
- 설명: 사용자가 [입찰공고번호,사전규격등록번호,발주계획번호,조달요청번호] 중 한 번호를 알고 있는 경우 해당 용역입찰공고의 업무 진행과정(발주계획번호,사업명,발주기관명,사전규격등록번호,입찰공고명,낙찰업체명,낙찰금액,낙찰률,계약번호,계약건명 등)을 조회 단, 입찰공고번호는 입찰공고차수를 입력하지 않아도 관련 공고 정보조회 가능
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 실응답 미확인 (조회 결과 0건) (2026-11-10)
- 참고: 계약과정통합공개정보 조회. `inqryDiv=1`과 대표 입찰공고번호/차수 조합으로 live rows를 확인했다. 검증 가능한 샘플: `inqryDiv=1 bidNtceNo=20160318205` `bidNtceOrd=000`.
- 호출 조건: Looks up one procurement by identifier; a date range is not accepted. inqryDiv=1 with bidNtceNo, 2 with bfSpecRgstNo, 3 with orderPlanNo, 4 with prcrmntReqNo.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자 하는 조회구분 1.입찰공고번호 (선택: 입찰공고차수), 2.사전규격등록번호, 3.발주계획번호, 4.조달요청번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 11 | 검색하고자하는 입찰공고번호(조회구분 1인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 2 | 검색하고자하는 입찰공고번호에 따른 공고 차수 (조회구분 1인 경우 옵션) |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 10 | 검색하고자하는 입찰공고내역의 사전규격등록번호 (조회구분 2인 경우 필수) |
| `orderPlanNo` | 발주계획번호 | 선택 | 40 | 검색하고자하는 입찰공고내역의 발주계획번호 (조회구분 3인 경우 필수) |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 13 | 검색하고자하는 입찰공고내역의 조달요청번호 (조회구분 4인 경우 필수) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (21개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `orderPlanNo` | 발주계획번호 | 40 | 발주계획번호는 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주차수(2)로 구성(발주차수를 제외하면 발주계획통합번호임) |  |
| `orderBizNm` | 발주사업명 | 400 | 발주사업에 대한 사업 명 |  |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `orderYm` | 발주년월 | 7 | 발주 년월 "YYYY-MM" |  |
| `prcrmntMethdNm` | 조달방식명 | 200 | 조달 방식에 대한 명 |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 200 | 계약체결방법에 대한 명 | MCP 요약 노출(`contract_method`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 10 | 사전규격 등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `bfSpecBizNm` | 사전규격사업명 | 200 | 사전규격 사업명 |  |
| `bfSpecDminsttNm` | 사전규격수요기관명 | 200 | 사전규격 수요기관명 |  |
| `bfSpecNtceInsttNm` | 사전규격공고기관명 | 200 | 사전규격 공고기관명 |  |
| `opninRgstClseDt` | 의견등록마감일시 | 10 | 의견등록 마감일시 "YYYY-MM-DD HH:MM" |  |
| `bidNtceNo` | 입찰공고번호 | 11 | 입찰에 대한 공고번호 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 2 | 입찰공고번호에 따른 공고 차수 | MCP 요약 노출(`bidNtceOrd`) |
| `prcrmntReqNo` | 조달요청번호 | 13 | 조달요청번호 | MCP 요약 노출(`prcrmntReqNo`) |
| `bidNtceNm` | 입찰공고명 | 100 | 입찰공고의 명 | MCP 요약 노출(`title`) |
| `bidDminsttNm` | 입찰수요기관명 | 200 | 입찰공고 수요기관 명 |  |
| `bidMthdNm` | 입찰방법명 | 200 | 입찰방법명 예) 직찰, 우편, 상시 |  |
| `bidNtceDt` | 입찰공고일시 | 16 | 입찰 공고 일시 "YYYY-MM-DD HH:MM" | MCP 요약 노출(`notice_date`) |
| `bidwinrInfoList` | 낙찰자정보목록 | 4000 | 입찰공고정보의 입찰공고번호와 연결된 낙찰자정보목록 [순번^낙찰업체명^낙찰업체사업자번호^대표자명^낙찰금액(원화,원)^낙찰률^참가업체수^개찰일시(YYYY-MM-DD)] | 민감: 목록 안에 담당자/대표자/연락처 포함 |
| `cntrctInfoList` | 계약정보목록 | 4000 | 입찰공고의 입찰공고번호와 연관된 계약정보목록제공 [순번^계약번호^계약명^계약기관명^계약수요기관명^계약체결방법명^계약금액(원화,원)^계약일자(YYYY-MM-DD)] |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 40 | 발주계획통합번호는 발주계획번호에서 발주차수(2)를 제외한 번호임 | MCP 요약 노출(`orderPlanUntyNo`) |

### `getCntrctProcssIntgOpenCnstwk` — 계약과정통합공개정보에 대한 공사조회

- 호출 주소: `https://apis.data.go.kr/1230000/ao/CntrctProcssIntgOpenService/getCntrctProcssIntgOpenCnstwk`
- 설명: 사용자가 [입찰공고번호,사전규격등록번호,발주계획번호,조달요청번호] 중 한 번호를 알고 있는 경우 해당 공사입찰공고 업무 진행과정(발주계획번호,사업명,발주기관명,사전규격등록번호,입찰공고명,낙찰업체명,낙찰금액,낙찰률,계약번호,계약건명 등)을 조회 단, 입찰공고번호는 입찰공고차수를 입력하지 않아도 관련 공고 정보조회 가능
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 실응답 미확인 (조회 결과 0건) (2026-11-10)
- 참고: 계약과정통합공개정보 조회. `inqryDiv=1`과 대표 입찰공고번호/차수 조합으로 live rows를 확인했다. 검증 가능한 샘플: `inqryDiv=1 bidNtceNo=20160618729` `bidNtceOrd=000`.
- 호출 조건: Looks up one procurement by identifier; a date range is not accepted. inqryDiv=1 with bidNtceNo, 2 with bfSpecRgstNo, 3 with orderPlanNo, 4 with prcrmntReqNo.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자 하는 조회구분 1.입찰공고번호 (선택: 입찰공고차수), 2.사전규격등록번호, 3.발주계획번호, 4.조달요청번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 11 | 검색하고자 하는 입찰공고번호 (조회구분 1인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 2 | 검색하고자 하는 입찰공고번호에 따른 공고 차수 (조회구분 1인 경우 선택) |
| `bfSpecRgstNo` | 사전규격등록번호 | 선택 | 10 | 검색하고자하는 입찰공고내역의 사전규격등록번호 (조회구분 2인 경우 필수) |
| `orderPlanNo` | 발주계획번호 | 선택 | 40 | 검색하고자하는 입찰공고내역의 발주계획번호 (조회구분 3인 경우 필수) |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 13 | 검색하고자하는 입찰공고내역의 조달요청번호 (조회구분 4인 경우 필수) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (21개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `orderPlanNo` | 발주계획번호 | 40 | 발주계획번호는 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주차수(2)로 구성(발주차수를 제외하면 발주계획통합번호임) |  |
| `orderBizNm` | 발주사업명 | 400 | 발주사업에 대한 사업 명 |  |
| `orderInsttNm` | 발주기관명 | 200 | 발주기관의 명 |  |
| `orderYm` | 발주년월 | 7 | 발주 년월 "YYYY-MM" |  |
| `prcrmntMethdNm` | 조달방식명 | 200 | 조달 방식에 대한 명 |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 200 | 계약체결방법에 대한 명 | MCP 요약 노출(`contract_method`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 10 | 사전규격 등록번호 | MCP 요약 노출(`bfSpecRgstNo`) |
| `bfSpecBizNm` | 사전규격사업명 | 200 | 사전규격 사업명 |  |
| `bfSpecDminsttNm` | 사전규격수요기관명 | 200 | 사전규격 수요기관명 |  |
| `bfSpecNtceInsttNm` | 사전규격공고기관명 | 200 | 사전규격 공고기관명 |  |
| `opninRgstClseDt` | 의견등록마감일시 | 10 | 의견등록 마감일시 "YYYY-MM-DD HH:MM" |  |
| `bidNtceNo` | 입찰공고번호 | 11 | 입찰에 대한 공고번호 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 2 | 입찰공고번호에 따른 공고 차수 | MCP 요약 노출(`bidNtceOrd`) |
| `prcrmntReqNo` | 조달요청번호 | 13 | 조달요청번호 | MCP 요약 노출(`prcrmntReqNo`) |
| `bidNtceNm` | 입찰공고명 | 100 | 입찰공고의 명 | MCP 요약 노출(`title`) |
| `bidDminsttNm` | 입찰수요기관명 | 200 | 입찰공고 수요기관 명 |  |
| `bidMthdNm` | 입찰방법명 | 200 | 입찰방법명 예) 직찰, 우편, 상시 |  |
| `bidNtceDt` | 입찰공고일시 | 16 | 입찰 공고 일시 "YYYY-MM-DD HH:MM" | MCP 요약 노출(`notice_date`) |
| `bidwinrInfoList` | 낙찰자정보목록 | 4000 | 입찰공고정보의 입찰공고번호와 연결된 낙찰정보 [순번^낙찰업체명^낙찰업체사업자번호^대표자명^낙찰금액(원화,원)^낙찰률^참가업체수^개찰일시(YYYY-MM-DD)] | 민감: 목록 안에 담당자/대표자/연락처 포함 |
| `cntrctInfoList` | 계약정보목록 | 4000 | 입찰공고의 입찰공고번호와 연관된 계약정보목록제공 [순번^계약번호^계약명^계약기관명^계약수요기관명^계약체결방법명^계약금액(원화,원)#계약일자(YYYY-MM-DD)] |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 40 | 발주계획통합번호는 발주계획번호에서 발주차수(2)를 제외한 번호임 | MCP 요약 노출(`orderPlanUntyNo`) |
