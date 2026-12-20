# 종합 쇼핑몰 품목정보 서비스 (`shopping_mall_prdct_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00001 · 엔드포인트: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService`
- 오퍼레이션 9개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 일반용역,기술용역 · 단계: 계약
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129471](https://www.data.go.kr/data/15129471/openapi.do) · 수정일 2026-08-10
- 참고문서: 조달청_OpenAPI참고자료_조달청_나라장터쇼핑몰품목정보서비스_1.3.docx (최근 개정  2026.08.04 항목설명 추가)
- 조달데이터허브: 서비스번호 00001 · 갱신일자 20160928
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_SHOPPING_MALL_PRDCT_INFO_API_KEY`)
- 공지: ※ 다수공급자계약이란? 각 공공기관의 다양한 수요를 충족하기 위하여 동등, 유사한 종류의 물품을 수요기관이 선택할 수 있도록 2인 이상을 계약상대자로 하는 계약방법

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getMASCntrctPrdctInfoList`](#getmascntrctprdctinfolist--다수공급자계약-품목정보) | 다수공급자계약 품목정보 | 366일; 366일 | 13 | 89 |
| [`getUcntrctPrdctInfoList`](#getucntrctprdctinfolist--일반단가계약-품목정보) | 일반단가계약 품목정보 | 366일; 366일 | 13 | 88 |
| [`getThptyUcntrctPrdctInfoList`](#getthptyucntrctprdctinfolist--제3자단가계약-품목정보) | 제3자단가계약 품목정보 | 366일; 366일 | 13 | 88 |
| [`getDlvrReqInfoList`](#getdlvrreqinfolist--종합쇼핑몰-납품요구정보-현황-목록조회) | 종합쇼핑몰 납품요구정보 현황 목록조회 | 1개월 | 11 | 32 |
| [`getDlvrReqDtlInfoList`](#getdlvrreqdtlinfolist--종합쇼핑몰-납품요구상세-현황-목록조회) | 종합쇼핑몰 납품요구상세 현황 목록조회 | 1개월 | 12 | 39 |
| [`getShoppingMallPrdctInfoList`](#getshoppingmallprdctinfolist--종합쇼핑몰-품목-등록-내역-조회) | 종합쇼핑몰 품목 등록 내역 조회 | 12개월 | 15 | 33 |
| [`getVntrPrdctOrderDealDtlsInfoList`](#getvntrprdctorderdealdtlsinfolist--벤처나라-물품-주문거래-내역-조회) | 벤처나라 물품 주문거래 내역 조회 | 36개월 | 12 | 14 |
| [`getSpcifyPrdlstPrcureInfoList`](#getspcifyprdlstprcureinfolist--특정품목조달내역-목록-조회) | 특정품목조달내역 목록 조회 | 12개월 | 22 | 40 |
| [`getSpcifyPrdlstPrcureTotList`](#getspcifyprdlstprcuretotlist--특정품목조달집계-목록-조회) | 특정품목조달집계 목록 조회 | 12개월 | 26 | 23 |

## 오퍼레이션 상세

### `getMASCntrctPrdctInfoList` — 다수공급자계약 품목정보

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getMASCntrctPrdctInfoList`
- 설명: 나라장터 쇼핑몰의 다수공급자계약 품목정보(계약정보, 업체정보, 규격서첨부파일) 등을 조회. 단, 거래정지 및 해지 건은 제공되지 않음 다수공급자계약이란 각 공공기관의 다양한 수요를 충족하기 위하여 품질, 성능, 효율 등에서 동등하거나 유사한 종류의 물품을 수요기관이 선택할 수 있도록 2인 이상을 계약상대자로 하는 계약방법으로 납품실적, 경영상태 등이 일정한 기준에 적합한 자를 대상으로 협상을 통해 계약을 체결하고 수요고객이 직접 나라장터 쇼핑몰(https://shopping.g2b.go.kr/) 에서 자유롭게 물품을 선택하여 사용 *파라미터 미입력 및 파라미터 오류시 등록일시 기준 현재 시점부터 하루분 데이터가 조회
- 조회기간 제한: `rgstDtBgnDt`~`rgstDtEndDt` 최대 366일 (실측 확인); `chgDtBgnDt`~`chgDtEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 등록/변경 일시 범위와 품명/물품식별번호/계약업체명으로 종합쇼핑몰 계약 품목을 조회한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `rgstDtBgnDt` | 등록일시시작일시 | 선택 | 12 | 계약상품의 등록일시범위 (시작일시) 'YYYYMMDDHH24M' (등록일시 범위는 1년 로 제한) |
| `rgstDtEndDt` | 등록일시종료일시 | 선택 | 12 | 계약상품의 등록일시범위 (종료일시) 'YYYYMMDDHH24M' (등록일시 범위는 1년 로 제한) |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 품명 검색 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 조회하고자 하는 물품식별번호 검색 |
| `cntrctCorpNm` | 계약업체명 | 선택 | 100 | 조회하고자 하는 계약업체명으로 Like 검색 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `chgDtBgnDt` | 변경일시시작일시 | 선택 | 12 | 계약상품의 변경일시범위 (시작일시) 'YYYYMMDDHH24M' (변경일시 범위는 1년 로 제한) |
| `chgDtEndDt` | 변경일시종료일시 | 선택 | 12 | 계약상품의 변경일시범위 (종료일시) 'YYYYMMDDHH24M' (변경일시 범위는 1년 로 제한) |
| `prodctCertYn` | 제품인증여부 | 선택 | 1 | 계약상품의 제품인증존재 여부(등록일시 시작일시,등록일시 종료일시 필수) |
| `inqryDiv` | 조회구분 | 선택 |  | 조회구분 (활용신청 현황 기준 선택 파라미터) |

**응답항목** (89개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctImgUrl` | 상품이미지URL | 500 | 계약상품 이미지 링크로 제공(물품대이미지파일명) |  |
| `cntrctCorpNm` | 계약업체명 | 100 | 상품의 계약업체명 |  |
| `entrprsDivNm` | 기업구분명 | 100 | 기업구분을 대기업,중소기업,비영리법인및기타,중견기업의 분류로 표기 |  |
| `drctPrdctnCnfrmCertHoldCorpYn` | 직접생산확인증명서보유업체여부 | 1 | 직접생산확인증명서보유업체여부 |  |
| `entrprsDivInfrmtn` | 기업구분안내 | 100 | 기업규모(대기업, 중견기업, 중소기업, 비영리법인 등 기타)는 실시간 정보와 상이할 수 있으므로 |  |
| `cntrctMthdNm` | 계약방법명 | 100 | 계약방법 : 일반계약, 다수공급자계약,제3자계약 |  |
| `prdctSpecNm` | 물품규격명 | 500 | 물품규격명 |  |
| `exclncPrcrmntPrdctYn` | 우수조달물품여부 | 1 | 우수조달물품여부 |  |
| `bndeFlawGrntyPrdctYn` | 일괄하자보증물품여부 | 1 | 일괄하자보증물품여부 |  |
| `smetprCmptProdctYn` | 중소기업자간경쟁제품여부 | 1 | 중소기업자간경쟁제품여부 |  |
| `cntrctPrceAmt` | 계약가격금액 | 30 | 계약가격금액의 원화금액 |  |
| `orderCalclPrceAmt` | 주문산정가격금액 | 30 | 주문산정가격금액의 원화금액 세부품명번호가 6012149901,3912110301,3912110101, 3912110401 일경우 |  |
| `dscntAmt` | 할인금액 | 30 | 할인금액이 있을 경우 표기 |  |
| `prdctUnit` | 물품단위 | 100 | 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctOrgplceNm` | 물품원산지명 | 50 | 물품의 원산지명 |  |
| `orgplceMainCmpnt1Cntnts` | 원산지주요부품1내용 | 100 | 물품의 원산지 주요부품1내용 |  |
| `orgplceMainCmpnt1Nm` | 원산지주요부품1명 | 100 | 물품의 원산지 주요부품1명 |  |
| `orgplceMainCmpnt2Cntnts` | 원산지주요부품2내용 | 100 | 물품의 원산지 주요부품2내용 |  |
| `orgplceMainCmpnt2Nm` | 원산지주요부품2명 | 100 | 주요부품2의 원산지명 |  |
| `orgplceCoreCmpntCntnts` | 원산지핵심부품내용 | 100 | 물품의 원산지 주요부품2내용 |  |
| `orgplceCoreCmpntNm` | 원산지핵심부품명 | 100 | 핵심부품의 원산지명 |  |
| `assmblCntryMainCmpnt1Cntnts` | 조립국가주요부품1내용 | 100 | 물품의 원산지 주요부품1내용 |  |
| `assmblCntryMainCmpnt1Nm` | 조립국가주요부품1명 | 100 | 주요부품1의 조립국가명 |  |
| `assmblCntryMainCmpnt2Cntnts` | 조립국가주요부품2내용 | 100 | 물품의 원산지 주요부품2내용 |  |
| `assmblCntryMainCmpnt2Nm` | 조립국가주요부품2명 | 100 | 주요부품2의 조립국가명 |  |
| `assmblCntryCoreCmpntCntnts` | 조립국가핵심부품내용 | 100 | 물품의 원산지 핵심부품내용 |  |
| `assmblCntryCoreCmpntNm` | 조립국가핵심부품명 | 100 | 핵심부품의 조립국가명 |  |
| `prdctMakrNm` | 물품제조사명 | 200 | 물품의 제조사명 |  |
| `prdctDlvrPlceNm` | 물품납품장소명 | 500 | 물품의 납품장소명 |  |
| `prdctDlvryCndtnNm` | 물품인도조건명 | 200 | 물품의 인도조건명 |  |
| `prdctSplyRgnNm` | 물품공급지역명 | 200 | 물품의 공급지역명 |  |
| `vatAplDivNm` | 부가가치세적용구분명 | 100 | 부가가치세 적용 구분명 |  |
| `dlvrTmlmtDate` | 납품기한일수 | 10 | 납품기한은 일(DAY)단위 임 |  |
| `dlvrTmlmtDscrpt` | 납품기한설명 | 50 | 세부물품분류번호에 따라 "소요량 통보서 접수일로 부터", "납품요구일로부터-실제납품기한은 과업지시서에 한함", 나머지는 "납품요구일로부터" 표기됨 |  |
| `prcrmntFeeInclsnCntnts` | 조달수수료포함내용 | 100 | 부가가치세에 대한 구분 명 예) 부가가치세 별도 , 부가가치세포함(특소,교육세면세) |  |
| `dscntBgnDate` | 할인시작일자 | 10 | 할인 진행 중 일 경우 이벤트시작일자("YYYY-MM-DD") |  |
| `dscntEndDate` | 할인종료일자 | 10 | 할인 진행 중 일 경우 이벤트종료일자("YYYY-MM-DD") |  |
| `remndrQty` | 잔여수량 | 100 | 할인적용수량에서 주문수량을 뺀 값을 표기함 |  |
| `specDocAtchFileNm1` | 규격문서첨부파일명1 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm2` | 규격문서첨부파일명2 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm3` | 규격문서첨부파일명3 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm4` | 규격문서첨부파일명4 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm5` | 규격문서첨부파일명5 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNmUrl1` | 규격문서첨부파일명URL1 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl2` | 규격문서첨부파일명URL2 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl3` | 규격문서첨부파일명URL3 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl4` | 규격문서첨부파일명URL4 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl5` | 규격문서첨부파일명URL5 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `prdctLrgclsfcCd` | 물품대분류코드 | 5 | 계약상품의 물품대분류코드 |  |
| `prdctLrgclsfcNm` | 물품대분류명 | 100 | 계약상품의 물품대분류코드명 |  |
| `prdctMidclsfcCd` | 물품중분류코드 | 5 | 계약상품의 물품중분류코드 |  |
| `prdctMidclsfcNm` | 물품중분류명 | 100 | 계약상품의 물품중분류코드명 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | UNSPSC 물품분류체계를 기반으로 하는 4단계 계층구조로 이루어진 8자리 번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | UNSPSC에서 분류된 세뷴류의 품명보다 세분화가 필요한 품명에 부여한 10자리 번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목 고유번호인 8자리 번호 | MCP 요약 노출(`prdctIdntNo`) |
| `shopngCntrctNo` | 쇼핑계약번호 | 17 | 쇼핑계약번호는 쇼핑계약번호(9자리)+차수(2자리)로 구성됨 ※ 데이터의 유일성을 보장하는 키는 쇼핑계약번호_+쇼핑계약순번 | MCP 요약 노출(`shopngCntrctNo`) |
| `shopngCntrctSno` | 쇼핑계약순번 | 22 | 쇼핑계약순번 |  |
| `levDivNm` | 징수구분명 | 100 | 징수구분코드가 1:선징수 나머지는 후징수 |  |
| `qltyRltnCertInfo` | 품질관련인증정보 | 400 | 품질관련인증정보(우선구매대상인증과중복될 수 있음) |  |
| `avrgDlvyTime` | 평균배송일 | 300 | 평균배송일 |  |
| `prefrpurchsObjCertNm` | 우선구매대상인증명 | 400 | 우선구매대상이 되는 인증명 |  |
| `dutyPurchsObjCertNm` | 의무구매대상인증명 | 400 | 의무구매대상이 되는 인증명 |  |
| `qltyMngmtPrgnCorpYn` | 품질경영모범업체여부 | 1 | 품질경영 모범업체여부 |  |
| `hdoffceLocplc` | 본사소재지 | 300 | 계약업체의 본사소재지 |  |
| `fctryLocplc` | 공장소재지 | 300 | 계약업체의 공장소재지 |  |
| `refeMtr` | 참고사항 | 4000 | 물품계약의 참고사항 |  |
| `cntrctDate` | 계약일자 | 10 | 물품의 계약일자는 "YYYY-MM-DD" |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 관할지역 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `cntrctBgnDate` | 계약시작일자 | 10 | 계약시작일자("YYYY-MM-DD") |  |
| `cntrctEndDate` | 계약종료일자 | 10 | 계약종료일자("YYYY-MM-DD") |  |
| `cntrctDeptNm` | 계약부서명 | 100 | 조달청의 계약부서명 |  |
| `cntrctDeptTelNo` | 계약부서전화번호 | 40 | 조달청의 계약부서전화번호 | 민감: 전화/팩스 |
| `cntrctOfclNm` | 계약담당자명 | 100 | 조달청의 계약담당자명 | 민감: 담당자 |
| `cntrctOfclEmail` | 계약담당자이메일 | 200 | 조달청의 계약담당자이메일 | 민감: 이메일/담당자 |
| `splyTmlmtCntnts` | 공급기한내용 | 100 | 물품의 공급기한내용 |  |
| `splyCorpChrgDeptNm` | 공급업체담당부서명 | 100 | 물품 공급업체의 담당부서명 | 민감: 담당자 |
| `splyCorpChrgDeptTelNo` | 공급업체담당부서전화번호 | 40 | 물품 공급부서의 전화번호 | 민감: 전화/팩스/담당자 |
| `acptncInsttNm` | 검수기관명 | 200 | 물품의 검수기관명 |  |
| `inspctInsttNm` | 검사기관명 | 200 | 물품의 검사기관명 |  |
| `publicProcurementOfficeInfrmtn` | 조달청안내 | 500 | 조달업체가 등록한 "상품상세정보"의 내용(제품에 대한 기능, 성능, 품질 등)이 위 "제품상세정보"의 "첨부화일"에 있는 "규격문서(시방서)"의 내용과 일치하지 않아 허위 또는 과장 광고로 판명될 경우, 조달청은 관련규정에 의거 종합쇼핑몰의 상품등록을 정지시킵니다. |  |
| `prdctDtlInfo` | 물품상세정보(상품상세정보) | 4000 | 물품의 상세정보 내용 중 는 ">" 로 전환 |  |
| `cntrctSpcmntMtr` | 계약특기사항 | 4000 | 계약상품설명정보 |  |
| `prodctChrInfoIntrcn` | 제품특성정보소개 | 2000 | 물품관리시스템의 계약상품설명 |  |
| `prodctCertList` | 제품인증목록 | 4000 | 나라장터 종합쇼핑몰에 등록된 해당 제품이 취득한 인증목록 |  |
| `cntrctCorpNo` | 계약업체번호 | 15 | 조달업체를 관리하기 위한 식별번호 |  |
| `rgstDt` | 등록일시 | 16 | 물품계약건이 등록된 일시 | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 16 | 물품계약건이 변경된 일시 | MCP 요약 노출(`chgDt`) |
| `dlvrTmlmtDaynum` | 납품기한일수 |  | 납품기한은 일(DAY)단위 임 |  |

### `getUcntrctPrdctInfoList` — 일반단가계약 품목정보

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getUcntrctPrdctInfoList`
- 설명: 나라장터 쇼핑몰의 일반단가계약 품목정보(계약정보, 업체정보, 규격서첨부파일) 등을 조회. 단, 거래정지 및 해지 건은 제공되지 않음 일반단가계약은 다수 기관에서 공통적으로 사용하고 수요빈도가 많은 품목에 대하여 단가에 의하여 입찰 및 수의시담 하고 예정 수량을 명시하여 체결하는 계약[국가계약법 제22조]방법으로 단가계약물품은 정형화된 규격에 의하여 제조∙공급되는 물품. (철근, 시멘트, 레미콘, 아스콘 등 계약물량을 조정.통제할 필요가 있는 물품) *파라미터 미입력 및 파라미터 오류시 등록일시 기준 현재 시점부터 하루분 데이터가 조회
- 조회기간 제한: `rgstDtBgnDt`~`rgstDtEndDt` 최대 366일 (실측 확인); `chgDtBgnDt`~`chgDtEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 등록/변경 일시 범위와 품명/물품식별번호/계약업체명으로 종합쇼핑몰 계약 품목을 조회한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `rgstDtBgnDt` | 등록일시시작일시 | 선택 | 12 | 계약상품의 등록일시범위 (시작일시) 'YYYYMMDDHH24M' (등록일시 범위는 1년 로 제한) |
| `rgstDtEndDt` | 등록일시종료일시 | 선택 | 12 | 계약상품의 등록일시범위 (종료일시) 'YYYYMMDDHH24M' (등록일시 범위는 1년 로 제한) |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 품명 검색 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 조회하고자 하는 물품식별번호 검색 |
| `cntrctCorpNm` | 계약업체명 | 선택 | 100 | 조회하고자 하는 계약업체명으로 Like 검색 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `chgDtBgnDt` | 변경일시시작일시 | 선택 | 12 | 계약상품의 변경일시범위 (시작일시) 'YYYYMMDDHH24M' (변경일시 범위는 1년 로 제한) |
| `chgDtEndDt` | 변경일시종료일시 | 선택 | 12 | 계약상품의 변경일시범위 (종료일시) 'YYYYMMDDHH24M' (변경일시 범위는 1년 로 제한) |
| `prodctCertYn` | 제품인증여부 | 선택 | 1 | 계약상품의 제품인증존재 여부(등록일시 시작일시,등록일시 종료일시 필수) |
| `inqryDiv` | 조회구분 | 선택 |  | 조회구분 (활용신청 현황 기준 선택 파라미터) |

**응답항목** (88개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctImgUrl` | 상품이미지URL | 500 | 계약상품 이미지 링크로 제공(물품대이미지파일명) |  |
| `cntrctCorpNm` | 계약업체명 | 100 | 상품의 계약업체명 |  |
| `entrprsDivNm` | 기업구분명 | 100 | 기업구분을 대기업,중소기업,비영리법인및기타,중견기업의 분류로 표기 |  |
| `drctPrdctnCnfrmCertHoldCorpYn` | 직접생산확인증명서보유업체여부 | 1 | 직접생산확인증명서보유업체여부 |  |
| `entrprsDivInfrmtn` | 기업구분안내 | 100 | 기업규모(대기업, 중견기업, 중소기업, 비영리법인 등 기타)는 실시간 정보와 상이할 수 있으므로 신용정보사에 재확인 후 업무처리하시기 바랍니다. |  |
| `cntrctMthdNm` | 계약방법명 | 100 | 계약방법 : 일반계약, 다수공급자계약,제3자계약 |  |
| `prdctSpecNm` | 물품규격명 | 500 | 물품규격명 |  |
| `exclncPrcrmntPrdctYn` | 우수조달물품여부 | 1 | 우수조달물품여부 |  |
| `bndeFlawGrntyPrdctYn` | 일괄하자보증물품여부 | 1 | 일괄하자보증물품여부 |  |
| `smetprCmptProdctYn` | 중소기업자간경쟁제품여부 | 1 | 중소기업자간경쟁제품여부 |  |
| `cntrctPrceAmt` | 계약가격금액 | 30 | 계약가격금액의 원화금액 |  |
| `orderCalclPrceAmt` | 주문산정가격금액 | 30 | 주문산정가격금액의 원화금액 세부품명번호가 6012149901,3912110301,3912110101, 3912110401 일경우 |  |
| `dscntAmt` | 할인금액 | 30 | 할인금액이 있을 경우 표기 |  |
| `prdctUnit` | 물품단위 | 100 | 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctOrgplceNm` | 물품원산지명 | 50 | 물품의 원산지명 |  |
| `orgplceMainCmpnt1Cntnts` | 원산지주요부품1내용 | 100 | 물품의 원산지 주요부품1내용 |  |
| `orgplceMainCmpnt1Nm` | 원산지주요부품1명 | 100 | 주요부품1의 원산지명 |  |
| `orgplceMainCmpnt2Cntnts` | 원산지주요부품2내용 | 100 | 물품의 원산지 주요부품2내용 |  |
| `orgplceMainCmpnt2Nm` | 원산지주요부품2명 | 100 | 주요부품2의 원산지명 |  |
| `orgplceCoreCmpntCntnts` | 원산지핵심부품내용 | 100 | 물품의 원산지 핵심부품내용 |  |
| `orgplceCoreCmpntNm` | 원산지핵심부품명 | 100 | 핵심부품명의 원산지명 |  |
| `assmblCntryMainCmpnt1Cntnts` | 조립국가주요부품1내용 | 100 | 물품의 원산지 주요부품1내용 |  |
| `assmblCntryMainCmpnt1Nm` | 조립국가주요부품1명 | 100 | 주요부품1의 조립국가명 |  |
| `assmblCntryMainCmpnt2Cntnts` | 조립국가주요부품2내용 | 100 | 물품의 원산지 주요부품2내용 |  |
| `assmblCntryMainCmpnt2Nm` | 조립국가주요부품2명 | 100 | 주요부품2의 조립국가명 |  |
| `assmblCntryCoreCmpntCntnts` | 조립국가핵심부품내용 | 100 | 물품의 원산지 핵심부품내용 |  |
| `assmblCntryCoreCmpntNm` | 조립국가핵심부품명 | 100 | 핵심부품의 조립국가명 |  |
| `prdctMakrNm` | 물품제조사명 | 200 | 물품의 제조사명 |  |
| `prdctDlvrPlceNm` | 물품납품장소명 | 500 | 물품의 납품장소명 |  |
| `prdctDlvryCndtnNm` | 물품인도조건명 | 200 | 물품의 인도조건명 |  |
| `prdctSplyRgnNm` | 물품공급지역명 | 200 | 물품의 공급지역명 |  |
| `vatAplDivNm` | 부가가치세적용구분명 | 100 | 부가가치세 적용 구분명 |  |
| `dlvrTmlmtDaynum` | 납품기한일수 | 10 | 납품기한은 일(DAY)단위 임 |  |
| `dlvrTmlmtDscrpt` | 납품기한설명 | 50 | 세부물품분류번호에 따라 "소요량 통보서 접수일로 부터", "납품요구일로부터-실제납품기한은 과업지시서에 한함", 나머지는 "납품요구일로부터" 표기됨 |  |
| `prcrmntFeeInclsnCntnts` | 조달수수료포함내용 | 100 | 부가가치세에 대한 구분 명 예) 부가가치세 별도 , 부가가치세포함(특소,교육세면세) |  |
| `dscntBgnDate` | 할인시작일자 | 10 | 할인 진행 중 일 경우 이벤트시작일자("YYYY-MM-DD") |  |
| `dscntEndDate` | 할인종료일자 | 10 | 할인 진행 중 일 경우 이벤트종료일자("YYYY-MM-DD") |  |
| `remndrQty` | 잔여수량 | 100 | 할인적용수량에서 주문수량을 뺀 값을 표기함 |  |
| `specDocAtchFileNm1` | 규격문서첨부파일명1 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm2` | 규격문서첨부파일명2 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm3` | 규격문서첨부파일명3 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm4` | 규격문서첨부파일명4 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm5` | 규격문서첨부파일명5 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNmUrl1` | 규격문서첨부파일명URL1 | 500 | 규격문서첨부파일명URL1 |  |
| `specDocAtchFileNmUrl2` | 규격문서첨부파일명URL2 | 500 | 규격문서첨부파일명URL2 |  |
| `specDocAtchFileNmUrl3` | 규격문서첨부파일명URL3 | 500 | 규격문서첨부파일명URL3 |  |
| `specDocAtchFileNmUrl4` | 규격문서첨부파일명URL4 | 500 | 규격문서첨부파일명URL4 |  |
| `specDocAtchFileNmUrl5` | 규격문서첨부파일명URL5 | 500 | 규격문서첨부파일명URL5 |  |
| `prdctLrgclsfcCd` | 물품대분류코드 | 5 | 계약상품의 물품대분류코드 |  |
| `prdctLrgclsfcNm` | 물품대분류명 | 100 | 계약상품의 물품대분류코드명 |  |
| `prdctMidclsfcCd` | 물품중분류코드 | 5 | 계약상품의 물품중분류코드 |  |
| `prdctMidclsfcNm` | 물품중분류명 | 100 | 계약상품의 물품중분류코드명 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | UNSPSC 물품분류체계를 기반으로 하는 4단계 계층구조로 이루어진 8자리 번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | UNSPSC에서 분류된 세뷴류의 품명보다 세분화가 필요한 품명에 부여한 10자리 번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목 고유번호인 8자리 번호 | MCP 요약 노출(`prdctIdntNo`) |
| `shopngCntrctNo` | 쇼핑계약번호 | 17 | 쇼핑계약번호는 쇼핑계약번호(9자리)+차수(2자리)로 구성됨 ※ 데이터의 유일성을 보장하는 키는 쇼핑계약번호_+쇼핑계약순번 | MCP 요약 노출(`shopngCntrctNo`) |
| `shopngCntrctSno` | 쇼핑계약순번 | 22 | 쇼핑계약순번 ※ 데이터의 유일성을 보장하는 키는 쇼핑계약번호_+쇼핑계약순번 |  |
| `levDivNm` | 징수구분명 | 100 | 징수구분코드가 1:선징수 나머지는 후징수 |  |
| `qltyRltnCertInfo` | 품질관련인증정보 | 400 | 품질관련인증정보(우선구매대상인증과중복될 수 있음) |  |
| `avrgDlvyTime` | 평균배송일 | 300 | 평균배송일 |  |
| `prefrpurchsObjCertNm` | 우선구매대상인증명 | 400 | 우선구매대상이 되는 인증명 |  |
| `dutyPurchsObjCertNm` | 의무구매대상인증명 | 400 | 의무구매대상이 되는 인증명 |  |
| `qltyMngmtPrgnCorpYn` | 품질경영모범업체여부 | 1 | 품질경영 모범업체여부 |  |
| `hdoffceLocplc` | 본사소재지 | 300 | 계약업체의 본사소재지 |  |
| `fctryLocplc` | 공장소재지 | 300 | 계약업체의 공장소재지 |  |
| `refeMtr` | 참고사항 | 4000 | 물품계약의 참고사항 |  |
| `cntrctDate` | 계약일자 | 10 | 물품의 계약일자는 "YYYY-MM-DD" |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 300 | 관할지역 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `cntrctBgnDate` | 계약시작일자 | 10 | 계약시작일자("YYYY-MM-DD") |  |
| `cntrctEndDate` | 계약종료일자 | 10 | 계약종료일자("YYYY-MM-DD") |  |
| `cntrctDeptNm` | 계약부서명 | 100 | 조달청의 계약부서명 |  |
| `cntrctDeptTelNo` | 계약부서전화번호 | 40 | 조달청의 계약부서전화번호 | 민감: 전화/팩스 |
| `cntrctOfclNm` | 계약담당자명 | 100 | 조달청의 계약담당자명 | 민감: 담당자 |
| `cntrctOfclEmail` | 계약담당자이메일 | 200 | 조달청의 계약담당자이메일 | 민감: 이메일/담당자 |
| `splyTmlmtCntnts` | 공급기한내용 | 100 | 물품의 공급기한내용 |  |
| `splyCorpChrgDeptNm` | 공급업체담당부서명 | 100 | 물품 공급업체의 담당부서명 | 민감: 담당자 |
| `splyCorpChrgDeptTelNo` | 공급업체담당부서전화번호 | 40 | 물품 공급부서의 전화번호 | 민감: 전화/팩스/담당자 |
| `acptncInsttNm` | 검수기관명 | 200 | 물품의 검수기관명 |  |
| `inspctInsttNm` | 검사기관명 | 200 | 물품의 검사기관명 |  |
| `publicProcurementOfficeInfrmtn` | 조달청안내 | 500 | 조달업체가 등록한 "상품상세정보"의 내용(제품에 대한 기능, 성능, 품질 등)이 위 "제품상세정보"의 "첨부화일"에 있는 "규격문서(시방서)"의 내용과 일치하지 않아 허위 또는 과장 광고로 판명될 경우, 조달청은 관련규정에 의거 종합쇼핑몰의 상품등록을 정지시킵니다. |  |
| `prdctDtlInfo` | 물품상세정보 (상품상세정보) | 4000 | 물품의 상세정보, 내용 중 는 ">" 로 전환 |  |
| `cntrctSpcmntMtr` | 계약특기사항 | 4000 | 계약상품설명정보 |  |
| `prodctChrInfoIntrcn` | 제품특성정보소개 | 2000 | 물품관리시스템의 계약상품설명 |  |
| `prodctCertList` | 제품인증목록 | 4000 | 나라장터 종합쇼핑몰에 등록된 해당 제품이 취득한 인증목록 |  |
| `cntrctCorpNo` | 계약업체번호 | 15 | 조달업체를 관리하기 위한 식별번호 |  |
| `rgstDt` | 등록일시 | 16 | 물품계약건이 등록된 일시 | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 16 | 물품계약건이 변경된 일시 | MCP 요약 노출(`chgDt`) |

### `getThptyUcntrctPrdctInfoList` — 제3자단가계약 품목정보

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getThptyUcntrctPrdctInfoList`
- 설명: 나라장터쇼핑몰의 제3자단가계약 품목정보(계약정보, 업체정보, 규격서첨부파일) 등을 조회. 단, 거래정지 및 해지 건은 제공되지 않음 제3자단가계약이란 수요기관에서 공통적으로 소요되고 신속공급이 필요한 물자의 제조∙구매 및 가공등의 계약에 관하여 미리 단가만을 정하여 공고하고 각 수요기관에서 계약상대자에게 직접 납품요구하여 구매하는 계약[조달사업에관한법률 제5조, 동법 시행령 제7조]방법으로 3자단가계약물품은 행정사무자동화 기기, 우수제품 등 계약자 규격물품으로 제조∙공급되는 물품. (컴퓨터, 차량, 전자복사기, FAX 등) *파라미터 미입력 및 파라미터 오류시 등록일시 기준 현재 시점부터 하루분 데이터가 조회
- 조회기간 제한: `rgstDtBgnDt`~`rgstDtEndDt` 최대 366일 (실측 확인); `chgDtBgnDt`~`chgDtEndDt` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 등록/변경 일시 범위와 품명/물품식별번호/계약업체명으로 종합쇼핑몰 계약 품목을 조회한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `rgstDtBgnDt` | 등록일시시작일시 | 선택 | 12 | 계약상품의 등록일시범위 (시작일시) 'YYYYMMDDHH24M (등록일시 범위는 1년 로 제한) ' |
| `rgstDtEndDt` | 등록일시종료일시 | 선택 | 12 | 계약상품의 등록일시범위 (종료일시) 'YYYYMMDDHH24M' (등록일시 범위는 1년 로 제한) |
| `prdctClsfcNoNm` | 품명 | 선택 | 200 | 조회하고자 하는 품명 검색 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 조회하고자 하는 물품식별번호 검색 |
| `cntrctCorpNm` | 계약업체명 | 선택 | 100 | 조회하고자 하는 계약업체명으로 Like 검색 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `chgDtBgnDt` | 변경일시시작일시 | 선택 | 12 | 계약상품의 변경일시범위 (시작일시) 'YYYYMMDDHH24M' (변경일시 범위는 1년 로 제한) |
| `chgDtEndDt` | 변경일시종료일시 | 선택 | 12 | 계약상품의 변경일시범위 (종료일시) 'YYYYMMDDHH24M' (변경일시 범위는 1년 로 제한) |
| `prodctCertYn` | 제품인증여부 | 선택 | 1 | 계약상품의 제품인증존재 여부(등록일시 시작일시,등록일시 종료일시 필수) |
| `inqryDiv` | 조회구분 | 선택 |  | 조회구분 (활용신청 현황 기준 선택 파라미터) |

**응답항목** (88개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctImgUrl` | 상품이미지URL | 500 | 계약상품 이미지 링크로 제공(물품대이미지파일명) |  |
| `cntrctCorpNm` | 계약업체명 | 100 | 상품의 계약업체명 |  |
| `entrprsDivNm` | 기업구분명 | 100 | 기업구분을 대기업,중소기업,비영리법인및기타,중견기업의 분류로 표기 |  |
| `drctPrdctnCnfrmCertHoldCorpYn` | 직접생산확인증명서보유업체여부 | 1 | 직접생산확인증명서보유업체여부 |  |
| `entrprsDivInfrmtn` | 기업구분안내 | 100 | 기업규모(대기업, 중견기업, 중소기업, 비영리법인 등 기타)는 실시간 정보와 상이할 수 있으므로 신용정보사에 재확인 후 업무처리하시기 바랍니다. |  |
| `cntrctMthdNm` | 계약방법명 | 200 | 계약방법 : 일반계약, 다수공급자계약,제3자계약 |  |
| `prdctSpecNm` | 물품규격명 | 500 | 물품규격명 |  |
| `exclncPrcrmntPrdctYn` | 우수조달물품여부 | 1 | 우수조달물품여부 |  |
| `bndeFlawGrntyPrdctYn` | 일괄하자보증물품여부 | 1 | 일괄하자보증물품여부 |  |
| `smetprCmptProdctYn` | 중소기업자간경쟁제품여부 | 1 | 중소기업자간경쟁제품여부 |  |
| `cntrctPrceAmt` | 계약가격금액 | 30 | 계약가격금액의 원화금액 |  |
| `orderCalclPrceAmt` | 주문산정가격금액 | 30 | 주문산정가격금액의 원화금액 세부품명번호가 6012149901,3912110301,3912110101, 3912110401 일경우 |  |
| `dscntAmt` | 할인금액 | 30 | 할인금액이 있을 경우 표기 |  |
| `prdctUnit` | 물품단위 | 100 | 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctOrgplceNm` | 물품원산지명 | 50 | 물품의 원산지명 |  |
| `orgplceMainCmpnt1Cntnts` | 원산지주요부품1내용 | 100 | 물품의 원산지 주요부품1내용 |  |
| `orgplceMainCmpnt1Nm` | 원산지주요부품1명 | 100 | 주요부품1의 원산지명 |  |
| `orgplceMainCmpnt2Cntnts` | 원산지주요부품2내용 | 100 | 물품의 원산지 주요부품2내용 |  |
| `orgplceMainCmpnt2Nm` | 원산지주요부품2명 | 100 | 주요부품2의 원산지명 |  |
| `orgplceCoreCmpntCntnts` | 원산지핵심부품내용 | 100 | 물품의 원산지 주요부품2내용 |  |
| `orgplceCoreCmpntNm` | 원산지핵심부품명 | 100 | 핵심부품의 원산지명 |  |
| `assmblCntryMainCmpnt1Cntnts` | 조립국가주요부품1내용 | 100 | 물품의 원산지 주요부품1내용 |  |
| `assmblCntryMainCmpnt1Nm` | 조립국가주요부품1명 | 100 | 주요부품1의 조립국가명 |  |
| `assmblCntryMainCmpnt2Cntnts` | 조립국가주요부품2내용 | 50100 | 물품의 원산지 주요부품2내용 |  |
| `assmblCntryMainCmpnt2Nm` | 조립국가주요부품2명 | 100 | 주요부품2의 조립국가명 |  |
| `assmblCntryCoreCmpntCntnts` | 조립국가핵심부품내용 | 100 | 물품의 원산지 핵심부품내용 |  |
| `assmblCntryCoreCmpntNm` | 조립국가핵심부품명 | 100 | 물품의 원산지 핵심부품명 |  |
| `prdctMakrNm` | 물품제조사명 | 200 | 물품의 제조사명 |  |
| `prdctDlvrPlceNm` | 물품납품장소명 | 500 | 물품의 납품장소명 |  |
| `prdctDlvryCndtnNm` | 물품인도조건명 | 200 | 물품의 인도조건명 |  |
| `prdctSplyRgnNm` | 물품공급지역명 | 200 | 물품의 공급지역명 |  |
| `vatAplDivNm` | 부가가치세적용구분명 | 100 | 부가가치세 적용 구분명 |  |
| `dlvrTmlmtDaynum` | 납품기한일수 | 10 | 납품기한은 일(DAY)단위 임 |  |
| `dlvrTmlmtDscrpt` | 납품기한설명 | 50 | 세부물품분류번호에 따라 "소요량 통보서 접수일로 부터", "납품요구일로부터-실제납품기한은 과업지시서에 한함", 나머지는 "납품요구일로부터" 표기됨 |  |
| `prcrmntFeeInclsnCntnts` | 조달수수료포함내용 | 100 | 부가가치세에 대한 구분 명 예) 부가가치세 별도 , 부가가치세포함(특소,교육세면세) |  |
| `dscntBgnDate` | 할인시작일자 | 10 | 할인 진행 중 일 경우 이벤트시작일자("YYYY-MM-DD") |  |
| `dscntEndDate` | 할인종료일자 | 10 | 할인 진행 중 일 경우 이벤트종료일자("YYYY-MM-DD") |  |
| `remndrQty` | 잔여수량 | 100 | 할인적용수량에서 주문수량을 뺀 값을 표기함 |  |
| `specDocAtchFileNm1` | 규격문서첨부파일명1 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm2` | 규격문서첨부파일명2 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm3` | 규격문서첨부파일명3 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm4` | 규격문서첨부파일명4 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNm5` | 규격문서첨부파일명5 | 500 | 계약시 첨부되는 파일명 |  |
| `specDocAtchFileNmUrl1` | 규격문서첨부파일명URL1 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl2` | 규격문서첨부파일명URL2 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl3` | 규격문서첨부파일명URL3 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl4` | 규격문서첨부파일명URL4 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `specDocAtchFileNmUrl5` | 규격문서첨부파일명URL5 | 500 | 계약시 첨부되는 파일을 URL링크로 제공 |  |
| `prdctLrgclsfcCd` | 물품대분류코드 | 5 | 계약상품의 물품대분류코드 |  |
| `prdctLrgclsfcNm` | 물품대분류명 | 100 | 계약상품의 물품대분류코드명 |  |
| `prdctMidclsfcCd` | 물품중분류코드 | 5 | 계약상품의 물품중분류코드 |  |
| `prdctMidclsfcNm` | 물품중분류명 | 100 | 계약상품의 물품중분류코드명 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | UNSPSC 물품분류체계를 기반으로 하는 4단계 계층구조로 이루어진 8자리 번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | UNSPSC에서 분류된 세뷴류의 품명보다 세분화가 필요한 품명에 부여한 10자리 번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목 고유번호인 8자리 번호 | MCP 요약 노출(`prdctIdntNo`) |
| `shopngCntrctNo` | 쇼핑계약번호 | 17 | 쇼핑계약번호는 쇼핑계약번호(9자리)+차수(2자리)로 구성됨 ※ 데이터의 유일성을 보장하는 키는 쇼핑계약번호_+쇼핑계약순번 | MCP 요약 노출(`shopngCntrctNo`) |
| `shopngCntrctSno` | 쇼핑계약순번 | 22 | 쇼핑계약순번 ※ 데이터의 유일성을 보장하는 키는 쇼핑계약번호_+쇼핑계약순번 |  |
| `levDivNm` | 징수구분명 | 100 | 징수구분코드가 1:선징수 나머지는 후징수 |  |
| `qltyRltnCertInfo` | 품질관련인증정보 | 400 | 품질관련인증정보(우선구매대상인증과중복될 수 있음) |  |
| `avrgDlvyTime` | 평균배송일 | 300 | 평균배송일 |  |
| `prefrpurchsObjCertNm` | 우선구매대상인증명 | 400 | 우선구매대상이 되는 인증명 |  |
| `dutyPurchsObjCertNm` | 의무구매대상인증명 | 400 | 의무구매대상이 되는 인증명 |  |
| `qltyMngmtPrgnCorpYn` | 품질경영모범업체여부 | 1 | 품질경영 모범업체여부 |  |
| `hdoffceLocplc` | 본사소재지 | 300 | 계약업체의 본사소재지 |  |
| `fctryLocplc` | 공장소재지 | 300 | 계약업체의 공장소재지 |  |
| `refeMtr` | 참고사항 | 4000 | 물품계약의 참고사항 |  |
| `cntrctDate` | 계약일자 | 10 | 물품의 계약일자는 "YYYY-MM-DD" |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 300 | 관할지역 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `cntrctBgnDate` | 계약시작일자 | 10 | 계약시작일자("YYYY-MM-DD") |  |
| `cntrctEndDate` | 계약종료일자 | 10 | 계약종료일자("YYYY-MM-DD") |  |
| `cntrctDeptNm` | 계약부서명 | 100 | 조달청의 계약부서명 |  |
| `cntrctDeptTelNo` | 계약부서전화번호 | 40 | 조달청의 계약부서전화번호 | 민감: 전화/팩스 |
| `cntrctOfclNm` | 계약담당자명 | 100 | 조달청의 계약담당자명 | 민감: 담당자 |
| `cntrctOfclEmail` | 계약담당자이메일 | 200 | 조달청의 계약담당자이메일 | 민감: 이메일/담당자 |
| `splyTmlmtCntnts` | 공급기한내용 | 100 | 물품의 공급기한내용 |  |
| `splyCorpChrgDeptNm` | 공급업체담당부서명 | 100 | 물품 공급업체의 담당부서명 | 민감: 담당자 |
| `splyCorpChrgDeptTelNo` | 공급업체담당부서전화번호 | 40 | 물품 공급부서의 전화번호 | 민감: 전화/팩스/담당자 |
| `acptncInsttNm` | 검수기관명 | 200 | 물품의 검수기관명 |  |
| `inspctInsttNm` | 검사기관명 | 200 | 물품의 검사기관명 |  |
| `publicProcurementOfficeInfrmtn` | 조달청안내 | 500 | 조달업체가 등록한 "상품상세정보"의 내용(제품에 대한 기능, 성능, 품질 등)이 위 "제품상세정보"의 "첨부화일"에 있는 "규격문서(시방서)"의 내용과 일치하지 않아 허위 또는 과장 광고로 판명될 경우, 조달청은 관련규정에 의거 종합쇼핑몰의 상품등록을 정지시킵니다. |  |
| `prdctDtlInfo` | 물품상세정보 (상품상세정보) | 4000 | 물품의 상세정보 내용 중 는 ">" 로 전환 |  |
| `cntrctSpcmntMtr` | 계약특기사항 | 4000 | 계약상품설명정보 |  |
| `prodctChrInfoIntrcn` | 제품특성정보소개 | 2000 | 물품관리시스템의 계약상품설명 |  |
| `prodctCertList` | 제품인증목록 | 4000 | 나라장터 종합쇼핑몰에 등록된 해당 제품이 취득한 인증목록 |  |
| `cntrctCorpNo` | 계약업체번호 | 15 | 조달업체를 관리하기 위한 식별번호 |  |
| `rgstDt` | 등록일시 | 16 | 물품계약건이 등록된 일시 | MCP 요약 노출(`rgstDt`) |
| `chgDt` | 변경일시 | 16 | 물품계약건이 변경된 일시 | MCP 요약 노출(`chgDt`) |

### `getDlvrReqInfoList` — 종합쇼핑몰 납품요구정보 현황 목록조회

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getDlvrReqInfoList`
- 설명: 납품요구는 단가계약(일반단가, 제3자단가, 다수공급자계약)으로 체결후 나라장터쇼핑몰에 등록 된 물품을 수요기관이 계약업체에 해당 물품을 납품할 것을 요청하며 조달청은 납품요구서를 계약업체에 발행하여 납품기한 이내에 납품을 업무로 검색조건을 납품요구접수일자, 납품요구번호, 계약번호를 통해 납품요구서의 정보를 조회 * 수요기관이 나라장터쇼핑몰에서 납품요구한 정보 제공 *현재일로부터 납품요구접수일자 하루전 데이터 제공
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 1개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: `inqryDiv=1` 날짜 범위 조회가 대표 happy-path이며 `YYYYMMDD` 형식의 `inqryBgnDate`/`inqryEndDate`를 사용한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 납품요구접수일자 검색 2: 납품요구번호 검색 3: 계약번호 검색 |
| `inqryBgnDate` | 조회기준시작일자 | 선택 | 8 | 검색하고자하는 납품요구접수일자 기준 조회시작일자 "YYYYMMDD" *조회구분 1인 경우 필수이며 범위는 최대 1개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `inqryEndDate` | 조회기준종료일자 | 선택 | 8 | 검색하고자하는 납품요구접수일자 기준 조회종료일자 "YYYYMMDD *조회구분 1인 경우 필수이며 범위는 최대 1개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `dlvrReqNo` | 납품요구번호 | 선택 | 13 | 검색하고자하는 납품요구번호 *조회구분이 2인 경우 필수 |
| `cntrctNo` | 계약번호 | 선택 | 13 | 검색하고자하는 계약번호 *조회구분이 3인 경우 필수 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `dlvrReqNo` | 납품요구번호 | 13 | 나라장터에서 단가계약되어 있는 물품 등을 종합쇼핑몰에서 구매시 생성되는 번호로 최초 등록시 생성됨 | MCP 요약 노출(`dlvrReqNo`) |
| `dlvrReqChgOrd` | 납품요구변경차수 | 2 | 납품요구 건에 대한 변경 이력 관리를 위하여 부여되는 2자리수이며, 변경 발생 시마다 순차적으로 1씩 증가 | MCP 요약 노출(`dlvrReqChgOrd`) |
| `dlvrReqRcptDate` | 납품요구접수일자 | 10 | 납품요구서를 조달청에서 접수한 일자 |  |
| `dlvrReqNm` | 납품요구건명 | 100 | 납품요구 내용을 요약한 납품요구건의 명칭 | MCP 요약 노출(`dlvrReqNm`) |
| `dlvrReqQty` | 납품요구수량 | 25 | 납품요구 물품별 납품요구수량의 합 |  |
| `dlvrReqAmt` | 납품요구금액 | 25 | 납품요구번호, 변경차수 등에 해당하는 납품요구금액 |  |
| `dminsttCd` | 수요기관코드 | 7 | 수요기관코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 200 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `dmndInsttDivNm` | 수요기관구분명 | 200 | 수요기관이 국가기관인지 지자체인지 등을 구분하는 명 |  |
| `dminsttRgnNm` | 수요기관지역명 | 100 | 수요기관의 관할 지역명 |  |
| `corpNm` | 업체명 | 100 | 납품 업체명 |  |
| `corpEntrprsDivNmNm` | 업체기업구분명 | 200 | 기업구분을 대기업,중소기업,비영리법인및기타,중견기업의 분류로 표기 |  |
| `rprsntPrdctClsfcNo` | 대표물품분류번호 | 8 | 계약 또는 납품요구 등에서 서로다른 물품분류번호가 있는 경우에 대표로 지정된 물품분류번호 | 민감: 대표자 |
| `rprsntPrdctClsfcNoNm` | 대표품명 | 200 | 대표 물품의 품명(분류명) | 민감: 대표자 |
| `rprsntDtilPrdctClsfcNo` | 대표세부물품분류번호 | 10 | 계약 또는 납품요구 등에서 서로다른 세부물품분류번호가 있는 경우에 대표로 지정된 세부물품분류번호 | 민감: 대표자 |
| `rprsntDtilPrdctClsfcNoNm` | 대표세부품명 | 200 | 대표세부물품분류번호의 품명 | 민감: 대표자 |
| `maxDlvrTmlmtDate` | 최대납품기한일자 | 10 | 서로 다른 물품의 납품기한 중 최대 납품(이행완료)되어야하는 기한 |  |
| `cntrctCnclsStleNm` | 계약체결형태명 | 50 | 계약의 체결형태를 구분하는 명으로 총액계약, 단가계약,제3자단가계약등으로 구분함 |  |
| `cntrctNo` | 계약번호 | 13 | 계약서를 식별하기 위한 관리번호 |  |
| `cntrctChgOrd` | 계약변경차수 | 2 | 계약에 대한 변경 이력 관리를 위하여 부여되는 2자리수이며, 변경 발생 시마다 순차적으로 |  |
| `masYn` | 다수공급자계약여부 | 1 | 다수공급자 계약 체결 여부 |  |
| `exclcProdctYn` | 우수제품여부 | 2 | 조달물품우수제품여부 「조달사업에 관한 법률 시행령」 제18조 *우수제품실적 추출 기준 : '15년부터 우수제품조항호 기준으로 함. |  |
| `fnlDlvrReqYn` | 최종납품요구여부 | 1 | 해당 납품요구건이 최종 납품요구 변경차수인지에 대한 여부 |  |
| `dlvrReqIncdecQty` | 증감납품요구수량 | 25 | 본 납품요구의 차수와 직전차수를 비교하여 얼마만큼 증가 또는 감소했는지에 따라 수량이 결정되는 것으로 조회기간동안에 가감된 수량을 의미 |  |
| `dlvrReqIncdecAmt` | 증감납품요구금액 | 25 | 본 납품요구의 차수와 직전차수를 비교하여 얼마만큼 증가 또는 감소했는지에 따라 금액이 결정되는 것으로 조회기간동안에 가감된 금액을 의미. |  |
| `corpBizno` | 업체사업자등록번호 | 10 | 납품 업체 사업자등록번호 | 민감: 사업자/등록번호 |
| `dminsttBizno` | 수요기관사업자번호 | 10 | 수요기관의 사업자번호 | 민감: 사업자/등록번호 |
| `inspInstSeNm` | 검사구분코드명 | 50 | 검사시행구분명 수요기관 ,조달청, 합동, 전문기관, 조달청(군수품), 국방기술품질원, 기타기관, 건설사업관리 |  |
| `inspInstCdNm` | 검사기관코드명 | 100 | 검사기관코드와 기관명 |  |
| `igiInstCdNm` | 검수기관코드명 | 100 | 검수기관코드와 기관명 |  |
| `incdecQty` | 증감수량 |  | 본 납품요구의 차수와 직전차수를 비교하여 얼마만큼 증가 또는 감소했는지에 따라 수량이 결정되는 것으로 조회기간동안에 가감된 수량을 의미 |  |
| `corpEntrprsDivNm` |  |  |  |  |

### `getDlvrReqDtlInfoList` — 종합쇼핑몰 납품요구상세 현황 목록조회

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getDlvrReqDtlInfoList`
- 설명: 납품요구정보의 물품 세품 납품요구내역으로 검색조건을 납품요구접수일자, 납품요구번호, 계약번호 , 물품분류명, 세부품명, 품목명을통해 납품요구 물품의 세부 정보를 조회 * 수요기관이 나라장터 나라장터쇼핑몰에서 납품요구한 물품의 세부정보 제공 *현재일로부터 납품요구접수일자 하루전 데이터 제공
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 1개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: `inqryDiv=1` 날짜 범위 조회가 대표 happy-path이며 `YYYYMMDD` 형식의 `inqryBgnDate`/`inqryEndDate`를 사용한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryBgnDate` | 조회기준시작일자 | 선택 | 8 | 검색하고자하는 납품요구접수일자 기준 조회시작일자 "YYYYMMDD" *조회구분 1인 경우 필수이며 범위는 최대 1개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `inqryEndDate` | 조회기준종료일자 | 선택 | 8 | 검색하고자하는 납품요구접수일자 기준 조회종료일자 "YYYYMMDD *조회구분 1인 경우 필수이며 범위는 최대 1개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `dlvrReqNo` | 납품요구번호 | 선택 | 13 | 검색하고자하는 납품요구번호 *조회구분이 2인 경우 필수 |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 100 | 검색하고자 하는 세부분류품명 * 조회구분 1의 경우에만 제공 |
| `prdctIdntNoNm` | 물품규격명 | 선택 | 200 | 검색하고자 하는 품목명(식별명) * 조회구분 1의 경우에만 제공 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 납품요구접수일자 검색 2: 납품요구번호 검색 3: 계약번호 검색 |
| `cntrctNo` | 계약번호 | 선택 | 13 | 검색하고자하는 계약번호 *조회구분이 3인 경우 필수 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 검색하고자 하는 품명(물품분류명) * 조회구분 1의 경우에만 제공 |

**응답항목** (39개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `dlvrReqNo` | 납품요구번호 | 13 | 나라장터에서 단가계약되어 있는 물품 등을 종합쇼핑몰에서 구매시 생성되는 번호로 최초 등록시 생성됨 | MCP 요약 노출(`dlvrReqNo`) |
| `dlvrReqChgOrd` | 납품요구변경차수 | 2 | 납품요구 건에 대한 변경 이력 관리를 위하여 부여되는 2자리수이며, 변경 발생 시마다 순차적으로 1씩 증가 | MCP 요약 노출(`dlvrReqChgOrd`) |
| `dlvrReqRcptDate` | 납품요구접수일자 | 10 | 납품요구서를 조달청에서 접수한 일자 |  |
| `prdctSno` | 물품순번 | 6 | 납품요구된 물품 순번 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | UNSPSC 물품분류체계를 기반으로 하는 4단계 계층구조로 이루어진 8자리 번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | UNSPSC에서 분류된 세뷴류의 품명보다 세분화가 필요한 품명에 부여한 10자리 번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `prdctIdntNoNm` | 물품규격명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본전인 규격사항등이 기록된 품목의 명칭 | MCP 요약 노출(`prdctIdntNoNm`) |
| `prdctUprc` | 물품단가 | 18 | 물품의 단가 |  |
| `prdctUnit` | 물품단위 | 10 | 물품의 단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctQty` | 물품수량 | 25 | 물품의 수량 | MCP 요약 노출(`prdctQty`) |
| `prdctAmt` | 물품금액 | 25 | 물품의 금액 |  |
| `dlvrTmlmtDate` | 납품기한일자 | 10 | 물품 등이 납품되어야 하는 기한 |  |
| `cntrctCnclsStleNm` | 계약체결형태명 | 50 | 계약의 체결형태를 구분하는 명으로 총액계약, 단가계약,제3자단가계약등으로 구분함 |  |
| `exclcProdctYn` | 우수제품여부 | 1 | 조달물품우수제품여부 「조달사업에 관한 법률 시행령」 제18조 *우수제품실적 추출 기준 : '15년부터 우수제품조항호 기준으로 함. |  |
| `optnDivCdNm` | 옵션구분코드명 | 100 | 종합쇼핑몰의 대표품목, 선택사양(별도구매), 동시구매, 제외품목, 보류품목, 일반상품(값이 없는 경우) 물품의 옵션 상태 |  |
| `dminsttCd` | 수요기관코드 | 7 | 수요기관코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 200 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `dmndInsttDivNm` | 수요기관구분명 | 200 | 수요기관이 국가기관인지 지자체인지 등을 구분하는 명 |  |
| `dminsttRgnNm` | 수요기관지역명 | 100 | 수요기관의 관할 지역명 |  |
| `corpNm` | 업체명 | 100 | 납품 업체명 |  |
| `fnlDlvrReqYn` | 최종납품요구여부 | 1 | 해당 납품요구건이 최종 납품요구 변경차수인지에 대한 여부 |  |
| `incdecQty` | 증감수량 | 25 | 본 납품요구의 차수와 직전차수의 물품을 비교하여 얼마만큼 증가 또는 감소했는지에 따라 수량이 결정되는 것으로 조회기간동안에 가감된 수량을 의미 |  |
| `incdecAmt` | 증감금액 | 25 | 본 납품요구의 차수와 직전차수의 물품을 비교하여 얼마만큼 증가 또는 감소했는지에 따라 금액이 결정되는 것으로 조회기간동안에 가감된 금액을 의미. |  |
| `cntrctCorpBizno` | 계약업체 사업자등록번호 | 10 | 납품(계약) 업체 사업자 등록번호 | 민감: 사업자/등록번호 |
| `dlvrReqNm` | 납품요구건명 | 100 | 납품요구 내용을 요약한 납품요구건의 명칭 | MCP 요약 노출(`dlvrReqNm`) |
| `cntrctNo` | 계약번호 | 13 | 계약서를 식별하기 위한 관리번호 |  |
| `cntrctChgOrd` | 계약변경차수 | 2 | 계약에 대한 변경 이력 관리를 위하여 부여되는 2자리수이며, 변경 발생 시마다 순차적으로 |  |
| `masYn` | 다수공급자계약여부 | 1 | 다수공급자 계약 체결 여부 |  |
| `cnstwkMtrlDrctPurchsObjYn` | 공사용자재직접구매대상여부 | 1 | ※ 중소기업청 고시에 따른 공사용자재직접구매대상 품목 여부(Y/N) * 2009.01.01 ~ 2012.12.31 사이의 계약 및 납품요구 건은 물품분류번호(8자리) 기준 * 2013.01.01일 이후로 계약 및 납품요구 건은 세부품명번호(10자리) 기준 |  |
| `smetprCmptProdctYn` | 중소기업자간경쟁제품여부 | 1 | 중소기업자간경쟁제품여부 |  |
| `IntlCntrctDlvrReqDate` | 최초계약(납품요구)일자 | 8 | 계약(납품요구) 최초 차수의 계약 (납품요구)일자 |  |
| `dlvrReqQty` | 납품요구수량 | 25 | 납품요구 물품별 납품요구수량의 합 |  |
| `dlvrReqAmt` | 납품요구금액 | 25 | 납품요구번호, 변경차수 등에 해당하는 납품요구금액 |  |
| `corpEntrprsDivNmNm` | 업체기업구분명 | 200 | 기업구분을 대기업,중소기업,비영리법인및기타,중견기업의 분류로 표기 |  |
| `brnofceNm` | 지청명 | 200 | 조달요청서를 접수한 담당자의 소속 지청명 |  |
| `dminsttBizno` | 수요기관사업자번호 | 10 | 수요기관의 사업자번호 | 민감: 사업자/등록번호 |

### `getShoppingMallPrdctInfoList` — 종합쇼핑몰 품목 등록 내역 조회

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getShoppingMallPrdctInfoList`
- 설명: 나라장터쇼핑몰에 등록된 품목을 검색조건을 등록일자,물품분류명,세부물품분류명,식별명을 통해 품목정보를 조회 *현재일로부터 등록일자 하루전 데이터 제공
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 12개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: `inqryDiv=1` 날짜 범위 조회가 대표 happy-path이며 `YYYYMMDD` 형식의 `inqryBgnDate`/`inqryEndDate`를 사용한다.
- 호출 조건: Large and slow: keep the range to 1 month (about 5 s); 6 to 12 months took 20 to 28 s on 2026-12-21.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `inqryBgnDate` | 조회기준시작일자 | 선택 | 8 | 검색하고자하는 등록일자 기준 조회시작일자 "YYYYMMDD" *조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 검색하고자 하는 품명(물품분류명) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 등록일자 검색 2: 쇼핑계약번호 |
| `inqryEndDate` | 조회기준종료일자 | 선택 | 8 | 검색하고자하는 등록일자 기준 조회종료일자 "YYYYMMDD *조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 100 | 검색하고자 하는 세부분류품명 |
| `prdctIdntNoNm` | 물품규격명 | 선택 | 200 | 검색하고자 하는 품목명(식별명) |
| `exclcProdctYn` | 우수제품여부 | 선택 | 1 | 검색하고자하는 상품의 우수제품 여부 |
| `masYn` | 다수공급경쟁자여부 | 선택 | 1 | 검색하고자하는 상품의 다수공급경쟁자여부 |
| `prodctCertYn` | 제품인증여부 | 선택 | 1 | 검색하고자하는 상품의 제품인증여부 |
| `shopngCntrctNo` | 쇼핑계약번호 | 선택 | 15 | 검색하고자하는 계약번호 *차세대이전 계약번호(9자리)+_1 *차세대이후 계약번호(13) *조회구분 2인 경우 필수 |
| `regtCncelYn` | 등록해지여부 | 선택 | 1 | 검색하고자 하는 품목이 쇼핑몰에 등록 해지된 상품 포함 여부 *입력값이 없거나 ‘N’일경우 현재등재된 품목조회 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |

**응답항목** (33개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prdctImgUrl` | 상품이미지URL | 500 | 계약상품 이미지 링크로 제공(물품대이미지파일명) |  |
| `cntrctCorpNm` | 계약업체명 | 100 | 상품의 계약업체명 |  |
| `entrprsDivNm` | 기업구분명 | 100 | 기업구분을 대기업,중소기업,비영리법인및기타,중견기업의 분류로 표기 |  |
| `cntrctMthdNm` | 계약방법명 | 100 | 계약방법 : 일반계약, 다수공급자계약,제3자계약 |  |
| `exclncPrcrmntPrdctYn` | 우수조달물품여부 | 1 | 우수조달물품여부 |  |
| `masYn` | 다수공급경쟁자여부 | 1 | 다수공급경쟁자여부 |  |
| `smetprCmptProdctYn` | 중소기업자간경쟁제품여부 | 1 | 중소기업자간경쟁제품여부 |  |
| `cntrctPrceAmt` | 계약가격금액 | 30 | 계약가격금액의 원화금액 |  |
| `prdctUnit` | 물품단위 | 100 | 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctMakrNm` | 물품제조사명 | 200 | 물품의 제조사명 |  |
| `prdctDlvrPlceNm` | 물품납품장소명 | 500 | 물품의 납품장소명 |  |
| `prdctDlvryCndtnNm` | 물품인도조건명 | 200 | 물품의 공급지역명 |  |
| `prdctSplyRgnNm` | 물품공급지역명 | 200 | 물품의 공급지역명 |  |
| `dlvrTmlmtDaynum` | 납품기한일수 | 10 | 납품기한은 일(DAY)단위 임 |  |
| `prdctLrgclsfcCd` | 물품대분류코드 | 5 | 계약상품의 물품대분류코드 |  |
| `prdctLrgclsfcNm` | 물품대분류명 | 100 | 계약상품의 물품대분류코드명 |  |
| `prdctMidclsfcCd` | 물품중분류코드 | 5 | 계약상품의 물품중분류코드 |  |
| `prdctMidclsfcNm` | 물품중분류명 | 100 | 계약상품의 물품중분류코드명 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | UNSPSC 물품분류체계를 기반으로 하는 4단계 계층구조로 이루어진 8자리 번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | UNSPSC에서 분류된 세뷴류의 품명보다 세분화가 필요한 품명에 부여한 10자리 번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목 고유번호인 8자리 호 | MCP 요약 노출(`prdctIdntNo`) |
| `prdctSpecNm` | 물품규격명 | 500 | 물품에 대한 식별명 |  |
| `shopngCntrctNo` | 쇼핑계약번호 | 15 | 쇼핑계약번호는 쇼핑계약번호(9자리)+차수(2자리)로 구성됨. ※ 데이터의 유일성을 보장하는 키는 쇼핑계약번호_+쇼핑계약순번. | MCP 요약 노출(`shopngCntrctNo`) |
| `shopngCntrctSno` | 쇼핑계약순번 | 22 | 쇼핑계약순번.※ 데이터의 유일성을 보장하는 키는 쇼핑계약번호_+쇼핑계약순번 |  |
| `cntrctDate` | 계약일자 | 10 | 물품의 계약일자는 'YYYYMMDD' |  |
| `cntrctBgnDate` | 계약시작일자 | 10 | 계약시작일자 ’YYYYMMDD’ |  |
| `cntrctEndDate` | 계약종료일자 | 10 | 계약종료일자 ’YYYYMMDD’ |  |
| `cntrctDeptNm` | 계약부서명 | 100 | 조달청의 계약부서명 |  |
| `prodctCertList` | 제품인증목록 | 4000 | 나라장터 종합쇼핑몰에 등록된 해당 제품이 취득한 인증목록 |  |
| `rgstDt` | 등록일시 | 16 | 물품계약건이 등록된 일시 | MCP 요약 노출(`rgstDt`) |
| `cntrctCorpBizno` | 계약업체 사업자등록번호 | 10 | 상품의 계약업체사업자등록번호 | 민감: 사업자/등록번호 |

### `getVntrPrdctOrderDealDtlsInfoList` — 벤처나라 물품 주문거래 내역 조회

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getVntrPrdctOrderDealDtlsInfoList`
- 설명: 벤처나라 거래물품 정보 및 주문 실적, 기관 소재지 창업·벤처기업 물품 거래현황 제공 *현재일로부터 등록일자 하루전 데이터 제공
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 36개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: `inqryDiv=1` 날짜 범위 조회가 대표 happy-path이며 `YYYYMMDD` 형식의 `inqryBgnDate`/`inqryEndDate`를 사용한다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 주문일자 검색 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `inqryBgnDate` | 조회기준시작일자 | 선택 | 8 | 검색하고자하는 등록일자 기준 조회시작일자 "YYYYMMDD" *조회구분 1인 경우 필수이며 범위는 최대 36개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `inqryEndDate` | 조회기준종료일자 | 선택 | 8 | 검색하고자하는 등록일자 기준 조회종료일자 "YYYYMMDD *조회구분 1인 경우 필수이며 범위는 최대 36개월로 제한 *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 검색하고자 하는 품명(물품분류명) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 100 | 검색하고자 하는 세부분류품명 |
| `prdctIdntNoNm` | 물품규격명 | 선택 | 200 | 검색하고자 하는 품목명(식별명) |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `dminsttRgnNm` | 수요기관지역명 | 선택 | 100 | 수요기관의 관할 지역명 |

**응답항목** (14개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `dminsttNm` | 수요기관명 | 200 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `dminsttRgnNm` | 수요기관지역명 | 100 | 수요기관의 관할 지역명 |  |
| `corpBizno` | 업체사업자등록번호 | 10 | 주문납품 업체 사업자등록번호 | 민감: 사업자/등록번호 |
| `corpNm` | 업체명 | 100 | 업체명 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | UNSPSC 물품분류체계를 기반으로 하는 4단계 계층구조로 이루어진 8자리 번호 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | UNSPSC에서 분류된 세뷴류의 품명보다 세분화가 필요한 품명에 부여한 10자리 번호 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목 고유번호인 8자리 번호 | MCP 요약 노출(`prdctIdntNo`) |
| `prdctIdntNoNm` | 물품규격명 | 200 | 물품에 대한 식별명 | MCP 요약 노출(`prdctIdntNoNm`) |
| `vntrPrdctNm` | 벤처물품명 | 100 | 벤처물품명 |  |
| `corpLocplcNm` | 업체소재지명 | 100 | 업체소재지명 |  |
| `orderDt` | 주문일자 | 8 | 벤처물품 주문일자 |  |
| `orderSumAmt` | 주문합계금액 | 21 | 벤처 주문물품의 합계금액 (원,원화) |  |

### `getSpcifyPrdlstPrcureInfoList` — 특정품목조달내역 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getSpcifyPrdlstPrcureInfoList`
- 설명: 나라장터 총액계약 및 납품요구 구매실적 정보를 특정물품정보를 통해 물품.일반용역의 현황 제공 *현재일로부터 등록일자 하루전 데이터 제공
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 12개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: DataHub sample uses `inqryDiv=1`, `inqryBgnDate=20220101`, `inqryEndDate=20220430`, `inqryPrdctDiv=1`, `prdctClsfcNoNm=책상`.
- 호출 조건: Needs a product filter, or the API returns 08: inqryPrdctDiv=1 with prdctClsfcNoNm (품명), or inqryPrdctDiv=2 with dtilPrdctClsfcNoNm (세부품명).

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 계약납품요구일자 검색 2: 최초계약납품요구일자 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 검색하고자 하는 품명(물품분류명) *조회물품구분 1인 경우, 물품분류번호, 품명 둘 중 하나 필수 |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 100 | 검색하고자 하는 세부분류품명 *조회물품구분 2인 경우 세부품명번호, 세부품명 둘 중 하나 필수 |
| `prdctIdntNoNm` | 물품규격명 | 선택 | 200 | 검색하고자 하는 품목명(식별명) *조회물품구분 3인 경우 물품식별번호, 물품규격명 둘 중 하나 필수 |
| `prcrmntDiv` | 조달구분 | 선택 | 1 | 검색하고자 하는 조달방식 구분 C:중앙조달 S:자체조달 |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `bizno` | 업체사업자번호 | 선택 | 10 | 검색하고자 하는 사업자등록번호 |
| `corpNm` | 업체명 | 선택 | 100 | 검색하고자 하는 업체명 |
| `fnlCntrctDlvrReqChgOrdYn` | 최종변경차수여부 | 선택 | 1 | 최종내역:Y 변경내역포함 :N * 값이 없을 경우 기본 N으로 셋팅 |
| `cntrctMthdCd` | 계약방법코드 | 선택 | 1 | 검색하고자하는 계약체결 방법 1:일반경쟁 2:제한경쟁 3:지명경쟁 4:수의계약 |
| `exclcProdctYn` | 우수제품여부 | 선택 | 1 | 검색하고자하는 상품의 우수제품 여부 |
| `cnstwkMtrlDrctPurchsObjYn` | 공사용자재직접구매대상여부 | 선택 | 1 | 검색하고자 하는 공사용자재직접구매대상 여부 |
| `dmndInsttDivCd` | 수요기관구분코드 | 선택 | 2 | 검색하고자하는 수요기관구분 01:국가기관 02:지자체 03:교육기관 51:공기업 52:준정부기관 53:기타공공기관 71:지방공기업 72:기타기관 81:지자체 출자출연기관 |
| `dminsttRgnNm` | 수요기관지역명 | 선택 | 100 | 검색하고자하는 수요기관의 지역명 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDate` | 조회기준시작일자 | 필수 | 8 | 검색하고자하는 등록일자 기준 조회시작일자 "YYYYMMDD" *조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 |
| `inqryEndDate` | 조회기준종료일자 | 필수 | 8 | 검색하고자하는 등록일자 기준 조회종료일자 "YYYYMMDD *조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 |
| `inqryPrdctDiv` | 조회물품구분 | 필수 | 1 | 1:품명 조회 2:세부품명 조회 3:물품규격명 조회 |

**응답항목** (40개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prcrmntDivNm` | 조달구분명 | 50 | 조달방식 구분명으로 중앙조달, 자체조달으로 구분함 - 중앙조달 : 시설공사 등에 대하여 수요기관에서 조달청에 총액계약을 의뢰하거나, 단가계약된 물품 등을 나라장터 종합쇼핑몰을 통해 구매하는 방식 - 자체조달 : 수요기관에서 자체적으로 나라장터 입찰공고 등을 통하여 시설공사 계약, 물품 등을 조달하는 방식 |  |
| `cntrctDivNm` | 계약구분명 | 50 | 계약의 체결형태를 구분하는 명으로 총액계약, 단가계약,제3자단가계약등으로 구분함. - 총액계약 : 계약목적물 전체에 대하여 총금액을 기준으로 입찰 등을 진행하고 계약을 체결하는 계약방법 - 단가계약 : 일정 기간 동안 지속적이고 반복적으로 구매가 필요하고 수요량이 확정되지 않은 물품에 대하여 단가를 정하여 계약을 체결하는 방법 - 제3자단가계약 : 각 수요기관에서 공통적으로 필요로 하는 수요물자를 계약시 미리 단가만을 정하여 계약을 체결하고 각 수요기관에서 직접 납품요구하는 계약형태 |  |
| `cntrctDlvrDivNm` | 계약납품구분명 | 50 | 총액계약과 납품요구을 구분하는 명칭 |  |
| `cntrctDlvrReqDate` | 계약납품요구일자 | 8 | 계약일자 또는 납품요구접수일자 |  |
| `cntrctDlvrReqNo` | 계약납품요구번호 | 15 | 계약 또는 납품요구 건을 효과적으로 관리하기 위하여 부여되는 번호 |  |
| `cntrctDlvrReqChgOrd` | 변경차수 | 2 | 계약 또는 납품요구번호의 변경을 관리하는 차수 |  |
| `fnlCntrctDlvrReqChgOrdYn` | 최종변경차수여부 | 1 | 최종변경차수여부 |  |
| `dminsttNm` | 수요기관명 | 200 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 기타 전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `dmndInsttDivNm` | 수요기관구분명 | 200 | 조달사업 수요기관 기준(조달청고시)에 따른 기관 분류 |  |
| `dminsttRgnNm` | 수요기관지역명 | 100 | 수요기관의 관할 지역명 |  |
| `dminsttCd` | 수요기관코드 | 7 | 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부물품분류번호 | 10 | 품명에 대한 분류번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `prdctIdntNoNm` | 물품규격명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본전인 규격사항등이 기록된 품목의 명칭 | MCP 요약 노출(`prdctIdntNoNm`) |
| `prdctUprc` | 단가 | 18 | 물품의 단가(원화, 원) |  |
| `prdctQty` | 수량 | 18 | 물품의 수량 | MCP 요약 노출(`prdctQty`) |
| `prdctUnit` | 단위 | 30 | 공고의 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctAmt` | 금액 | 25 | 물품 조달요청의 물품금액(원화, 원) |  |
| `bizno` | 업체사업자등록번호 | 10 | 업체 사업자등록번호 | 민감: 사업자/등록번호 |
| `corpNm` | 업체명 | 100 | 업체명 |  |
| `corpEntrprsDivNmNm` | 업체기업구분명 | 200 | 기업구분을 대기업, 중소기업, 비영리법인및기타, 중견기업의 분류로 표기 |  |
| `cntrctDlvrReqNm` | 계약명 | 100 | 공사명 또는 사업명이라고도 하며 계약내용을 요약한 이름 |  |
| `exclcProdctYn` | 우수제품여부 | 1 | 조달물품우수제품여부 「조달사업에 관한 법률 시행령」 제18조 *우수제품실적 추출 기준 : ‘15년부터 우수제품조항호 기준으로 함. |  |
| `cnstwkMtrlDrctPurchsObjYn` | 공사용자재직접구매대상여부 | 1 | ※ 중소기업청 고시에 따른 공사용자재직접구매대상 품목 여부(Y/N) * 2009.01.01 ~ 2012.12.31 사이의 계약 및 납품요구 건은 물품분류번호(8자리) 기준 * 2013.01.01일 이후로 계약 및 납품요구 건은 세부품명번호(10자리) 기준 |  |
| `masYn` | 다수공급자계약여부 | 1 | 다수공급자 계약 체결 여부 |  |
| `masCntrct2StepYn` | 다수공급자계약2단계진행여부 | 1 | 다수공급자계약2단계진행여부 |  |
| `uprcCntrctNo` | 단가계약번호 | 13 | 단가계약으로 계약의 계약번호 |  |
| `uprcCntrctCngOrd` | 단가계약변경차수 | 2 | 단가계약으로 계약의 계약변경차수 |  |
| `IntlCntrctDlvrReqDate` | 최초계약(납품요구)일자 | 10 | 단가계약으로 계약의 계약번호 |  |
| `cntrctMthdNm` | 계약체결방법명 | 100 | 계약체결의 방법을 구분하는 명 - 일반경쟁 , 제한경쟁 ,지명경쟁 , 수의계약 |  |
| `incdecQty` | 증감수량 | 25 | 본 납품요구의 차수와 직전차수를 비교하여 얼마만큼 증가 또는 감소했는지에 따라 수량이 결정되는 것으로 조회기간동안에 가감된 수량을 의미(최종변경차수여부 N일경우에만 제공) |  |
| `incdecAmt` | 증감금액 | 25 | 본 납품요구의 차수와 직전차수의 물품을 비교하여 얼마만큼 증가 또는 감소했는지에 따라 금액이 결정되는 것으로 조회기간동안에 가감된 금액을 의미. (최종변경차수여부 N일경우에만 제공) |  |
| `dlvrPlceNm` | 납품장소명 | 256 | 납품장소명 |  |
| `dlvrTmlmtDaynum` | 납품기한일수 | 10 | 물품 등이 납품되어야 하는 기한 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 인도 받을 장소 |  |
| `dlvrTmlmtDate` | 납품기한일자 |  | 물품 등이 납품되어야 하는 기한 |  |
| `prdctSno` |  |  |  |  |

### `getSpcifyPrdlstPrcureTotList` — 특정품목조달집계 목록 조회

- 호출 주소: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService/getSpcifyPrdlstPrcureTotList`
- 설명: 나라장터 총액계약 및 납품요구 구매실적 정보를 특정물품정보를 통해 물품.일반용역의 가격에 대한 조달 집계 *현재일로부터 등록일자 하루전 데이터 제공
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 12개월 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: Although DataHub sample omits `inqryDiv`, live JSON calls require `inqryDiv=1`; sample `prdctClsfcNo=50467001` with 2022-04 window returns rows. DataHub metadata labels the response selector as `Type`, but live calls were verified with lowercase `type=json`.
- 호출 조건: Needs a product filter, or the API returns 08: inqryPrdctDiv=1 with prdctClsfcNoNm (품명), or inqryPrdctDiv=2 with dtilPrdctClsfcNoNm (세부품명).

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | "조회하고자 하는 세부품명번호 *조회물품구분 2인 경우 세부품명번호, 세부품명 둘 중 하나 필수" |
| `dtilPrdctClsfcNoNm` | 세부품명 | 선택 | 100 | "검색하고자 하는 세부분류품명 *조회물품구분 2인 경우 세부품명번호, 세부품명 둘 중 하나 필수" |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | "조회하고자 하는 물품식별번호 검색 *조회물품구분 3인 경우 물품식별번호, 물품규격명 둘 중 하나 필수" |
| `prdctIdntNoNm` | 물품규격명 | 선택 | 200 | "검색하고자 하는 품목명(식별명) *조회물품구분 3인 경우 물품식별번호, 물품규격명 둘 중 하나 필수" |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | "검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력" |
| `dminsttNm` | 수요기관명 | 선택 | 200 | 검색하고자하는 수요기관명 |
| `corpNm` | 업체명 | 선택 | 100 | 검색하고자 하는 업체명 |
| `bizno` | 업체사업자번호 | 선택 | 10 | 검색하고자 하는 사업자등록번호 |
| `exclcProdctYn` | 우수제품여부 | 선택 | 1 | 검색하고자하는 상품의 우수제품 여부 |
| `cnstwkMtrlDrctPurchsObjYn` | 공사용자재직접구매대상여부 | 선택 | 1 | 검색하고자 하는 공사용자재직접구매대상 여부 |
| `cntrctMthdCd` | 계약방법코드 | 선택 | 1 | "검색하고자하는 계약체결 방법 1:일반경쟁 2:제한경쟁 3:지명경쟁 4:수의계약" |
| `dmndInsttDivCd` | 수요기관구분코드 | 선택 | 2 | "검색하고자하는 수요기관구분 01:국가기관 02:지자체 03:교육기관 51:공기업 52:준정부기관 53:기타공공기관 71:지방공기업 72:기타기관 81:지자체 출자출연기관" |
| `dminsttRgnNm` | 수요기관지역명 | 선택 | 100 | 검색하고자하는 수요기관의 지역명 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 DataHub metadata labels this parameter as `Type`, but live JSON calls are stable with lowercase `type=json`. |
| `inqryDiv` | 조회구분 | 필수 | 1 | "검색하고자하는 조회구분 입력 1: 계약납품요구일자 검색 2: 최초계약납품요구일자" |
| `inqryBgnDate` | 조회기준시작일자 | 필수 | 8 | "검색하고자하는 등록일자 기준 조회시작일자 ""YYYYMMDD"" *조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 " |
| `inqryEndDate` | 조회기준종료일자 | 필수 | 8 | "검색하고자하는 등록일자 기준 조회종료일자 ""YYYYMMDD *조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 " |
| `inqryPrdctDiv` | 조회물품구분 | 필수 | 1 | "1:품명 조회 2:세부품명 조회 3:물품규격명 조회" |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | "조회하고자 하는 물품분류번호 *조회물품구분 1인 경우, 물품분류번호, 품명 둘 중 하나 필수" |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | "검색하고자 하는 품명(물품분류명) *조회물품구분 1인 경우, 물품분류번호, 품명 둘 중 하나 필수" |
| `fnlCntrctDlvrReqChgOrdYn` | 최종변경차수여부 | 선택 | 1 | "최종내역:Y 변경내역포함 :N * 값이 없을 경우 기본 N으로 셋팅 " |
| `prcrmntDiv` | 조달구분 | 선택 | 1 | "검색하고자 하는 조달방식 구분 C:중앙조달 S:자체조달" |
| `cntrctDlvrDiv` | 계약구분코드 | 선택 | 4 | 계약을 구분하는 코드 1:총액계약 그 외:납품요구 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `totYm` | 집계년월 | 6 | 집계년월 |  |
| `prcrmntDivNm` | 조달구분명 | 50 | 조달구분명 |  |
| `cntrctDlvrDivNm` | 계약납품구분명 | 50 | 계약납품구분명 |  |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 해당하는 물품의 한글이름 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부물품분류번호 | 10 | 품명에 대한 분류번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `prdctIdntNoNm` | 물품규격명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본전인 규격사항등이 기록된 품목의 명칭 | MCP 요약 노출(`prdctIdntNoNm`) |
| `dminsttNm` | 수요기관명 | 200 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 기타 전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dmndInsttDivNm` | 수요기관구분명 | 200 | 조달사업 수요기관 기준(조달청고시)에 따른 기관 분류 |  |
| `dmndInsttDivNm` | 수요기관구분코드 | 2 | 조달사업 수요기관 기준(조달청고시)에 따른 기관 분류 |  |
| `dminsttRgnNm` | 수요기관지역명 | 100 | 수요기관지역명 |  |
| `corpNm` | 업체명 | 100 | 업체명 |  |
| `bizno` | 업체사업자등록번호 | 10 | 업체 사업자등록번호 | 민감: 사업자/등록번호 |
| `fnlCntrctDlvrReqChgOrdYn` | 최종변경차수여부 | 1 | 최종변경차수여부 |  |
| `exclcProdctYn` | 우수제품여부 | 1 | "조달물품우수제품여부 「조달사업에 관한 법률 시행령」 제18조 *우수제품실적 추출 기준 : ‘15년부터 우수제품조항호 기준으로 함." |  |
| `cnstwkMtrlDrctPurchsObjYn` | 공사용자재직접구매대상여부 | 1 | "※ 중소기업청 고시에 따른 공사용자재직접구매대상 품목 여부(Y/N) * 2009.01.01 ~ 2012.12.31 사이의 계약 및 납품요구 건은 물품분류번호(8자리) 기준 * 2013.01.01일 이후로 계약 및 납품요구 건은 세부품명번호(10자리) 기준" |  |
| `cntrctMthdCd` | 계약방법코드 | 1 | "검색하고자하는 계약체결 방법 1:일반경쟁 2:제한경쟁 3:지명경쟁 4:수의계약" |  |
| `sumAmt` | 합계금액 | 25 | 합계금액 |  |
| `sumQty` | 합계수량 | 25 | 합계수량 |  |
| `dmndInsttDivCd` | 수요기관구분코드 |  | 조달사업 수요기관 기준(조달청고시)에 따른 기관을 분류하는 코드 |  |
