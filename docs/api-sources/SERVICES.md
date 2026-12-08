# 조달청 OpenAPI 서비스별 요약

`scripts/apply_api_sources_to_catalog.py`가 `artifacts/catalog.json`과 `docs/api-sources/`에서 생성합니다. 직접 수정하지 마세요.

## 종합 쇼핑몰 품목정보 서비스 (`shopping_mall_prdct_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/at/ShoppingMallPrdctInfoService` · 오퍼레이션 9개 · 상태: available
- 공공데이터포털: [15129471](https://www.data.go.kr/data/15129471/openapi.do) · 수정일 2026-08-10 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_조달청_나라장터쇼핑몰품목정보서비스_1.3.docx (최근 개정  2026.08.04 항목설명 추가)
- 조달데이터허브: 서비스번호 00001 · 갱신일자 20160928 · 상세기능 9개 · 참고문서 
- 공지: ※ 다수공급자계약이란? 각 공공기관의 다양한 수요를 충족하기 위하여 동등, 유사한 종류의 물품을 수요기관이 선택할 수 있도록 2인 이상을 계약상대자로 하는 계약방법
- 최대 조회기간: `rgstDtBgnDt`~`rgstDtEndDt` 366일 (실측 확인 2026-12-08, 문서에 없음) (`getMASCntrctPrdctInfoList`, `getUcntrctPrdctInfoList`)
- 최대 조회기간: `chgDtBgnDt`~`chgDtEndDt` 366일 (실측 확인 2026-12-08, 문서에 없음) (`getMASCntrctPrdctInfoList`, `getUcntrctPrdctInfoList`, `getThptyUcntrctPrdctInfoList`)
- 최대 조회기간: `rgstDtBgnDt`~`rgstDtEndDt` 32일 (실측 확인 2026-12-08, 문서에 없음) (`getThptyUcntrctPrdctInfoList`)
- 최대 조회기간: `inqryBgnDate`~`inqryEndDate` 1개월 (실측 확인 2026-12-08) (`getDlvrReqInfoList`, `getDlvrReqDtlInfoList`)
- 최대 조회기간: `inqryBgnDate`~`inqryEndDate` 12개월 (실측 확인 2026-12-08) (`getShoppingMallPrdctInfoList`, `getSpcifyPrdlstPrcureInfoList`, `getSpcifyPrdlstPrcureTotList`)
- 최대 조회기간: `inqryBgnDate`~`inqryEndDate` 36개월 (실측 확인 2026-12-08) (`getVntrPrdctOrderDealDtlsInfoList`)

## 나라장터 가격정보현황서비스 (`price_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/PriceInfoService` · 오퍼레이션 11개 · 상태: available
- 공공데이터포털: [15129415](https://www.data.go.kr/data/15129415/openapi.do) · 수정일 2026-03-25 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_가격정보현황서비스_1.1.docx (최근 개정 1.1 2026.03 항목추가)
- 조달데이터허브: 서비스번호 00002 · 갱신일자 20240612 · 상세기능 11개 · 참고문서 
- 최대 조회기간: `inqryBgnDate`~`inqryEndDate` 366일 (실측 확인 2026-12-08, 문서에 없음) (`getStdMarkUprcinfoList`, `getPriceInfoListFcltyCmmnMtrilTotal`)

## 나라장터 계약과정통합공개서비스 (`cntrct_procss_intg_open`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/CntrctProcssIntgOpenService` · 오퍼레이션 4개 · 상태: available
- 공공데이터포털: [15129459](https://www.data.go.kr/data/15129459/openapi.do) · 수정일 2026-05-15 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_계약과정통합공개서비스_1.0.docx (최근 개정 1.0 2025 최초 개정)
- 조달데이터허브: 서비스번호 00003 · 갱신일자 20240830 · 상세기능 4개 · 참고문서 
- 공지: ※ 관련 법령에 따라 사전규격정보 또는 발주계획정보가 존재하지 않아 발주계획번호가 없거나 사전규격등록번호가 존재하지 않는 입찰 또는 계약건이 존재할 수 있습니다.
- 공지: ※ 기관담당자가 전자조달시스템(나라장터)에서 조달 업무 전체를 모두 처리하지 않은 경우가 존재할 수 있으므로 입찰공고가 없는 계약건이 존재하거나 낙찰정보, 개찰정보가 존재하지 않는 입찰공고가 존재할 수 있습니다.

## 조달청 물품관리정보서비스 (`prdct_mng_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/PrdctMngInfoService` · 오퍼레이션 1개 · 상태: available
- 공공데이터포털: [15129470](https://www.data.go.kr/data/15129470/openapi.do) · 수정일 2026-05-15 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_조달청_물품관리정보서비스_1.0.docx (최근 개정 1.0 2025 최초 개정)
- 조달데이터허브: 서비스번호 00004 · 갱신일자 20240805 · 상세기능 1개 · 참고문서 조달청_OpenAPI참고자료_조달청_물품관리정보서비스_1.0.docx
- 공지: ※ 별도 조건을 설정하지 않는 경우 전체 데이터가 제공됩니다.
- 공지: ※ 모든 물품분류번호에 내용연수 정보가 반드시 존재하는 것은 아니며 조달청 고시 내용연수 규정을 참고하여 주시기 바랍니다.

## 조달청 물품목록정보서비스 (`thng_list_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/ThngListInfoService02` · 오퍼레이션 13개 · 상태: available
- 공공데이터포털: [15129417](https://www.data.go.kr/data/15129417/openapi.do) · 수정일 2026-07-07 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_물품목록정보서비스_1.2.docx (최근 개정 1.2 2026.05 항목추가)
- 조달데이터허브: 서비스번호 00005 · 갱신일자 20240805 · 상세기능 12개 · 참고문서 조달청_OpenAPI참고자료_물품목록정보서비스_1.2.docx
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 12개월 (실측 확인 2026-12-08) (`getThngListClChangeHistInfo02`)
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 1개월 (실측 확인 2026-12-08) (`getLsfgdNdPrdlstChghstlnfoSttus02`)

## 나라장터 업종 및 근거법규서비스 (`indstryty_base_lawrglt_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/IndstrytyBaseLawrgltInfoService` · 오퍼레이션 1개 · 상태: available
- 공공데이터포털: [15129467](https://www.data.go.kr/data/15129467/openapi.do) · 수정일 2026-05-15 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_업종및근거법규서비스_1.1.docx (최근 개정 1.1 2026.3.17 수정)
- 조달데이터허브: 서비스번호 00006 · 갱신일자 20240805 · 상세기능 1개 · 참고문서 조달청_OpenAPI참고자료_나라장터_업종및근거법규서비스_1.1.docx

## 나라장터 낙찰정보서비스 (`scsbid_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/as/ScsbidInfoService` · 오퍼레이션 23개 · 상태: available
- 공공데이터포털: [15129397](https://www.data.go.kr/data/15129397/openapi.do) · 수정일 2026-11-10 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_낙찰정보서비스_1.2_261110.docx (최근 개정 1.2 2026.11.10 조회조건변경)
- 조달데이터허브: 서비스번호 00007 · 갱신일자 20240805 · 상세기능 23개 · 참고문서 조달청_OpenAPI참고자료_나라장터_낙찰정보서비스_1.2.docx
- 공지: ※ (26.11.10) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. (기존) 1개월 (변경) 7일
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 7일 (실측 확인 2026-12-08) (20개 오퍼레이션)

## 나라장터 계약정보서비스 (`cntrct_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/CntrctInfoService` · 오퍼레이션 21개 · 상태: available
- 공공데이터포털: [15129427](https://www.data.go.kr/data/15129427/openapi.do) · 수정일 2026-11-10 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_계약정보서비스_1.0_261110.docx (최근 개정 1.0 2026.11.10 조회조건변경)
- 조달데이터허브: 서비스번호 00008 · 갱신일자 20240805 · 상세기능 21개 · 참고문서 
- 공지: ※ (26.11.10) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. (기존) 1개월 (변경) 7일
- 공지: ※ 업무구분별(물품,외자,공사,용역)로 기본조회와 상세조회가 오퍼레이션별로 구분되어 있으므로 계약 정보 조회 및 처리 시 유의하여 주시기 바랍니다.
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 7일 (실측 확인 2026-12-08) (14개 오퍼레이션)
- 최대 조회기간: `inqryBgnDate`~`inqryEndDate` 7일 (실측 확인 2026-12-08) (`getCntrctInfoListThngPPSSrch`, `getCntrctInfoListCnstwkPPSSrch`, `getCntrctInfoListServcPPSSrch`, `getCntrctInfoListFrgcptPPSSrch`)

## 나라장터 발주계획현황서비스 (`order_plan_sttus`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/OrderPlanSttusService` · 오퍼레이션 8개 · 상태: available
- 공공데이터포털: [15129462](https://www.data.go.kr/data/15129462/openapi.do) · 수정일 2026-11-20 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_발주계획현황서비스_1.1.docx (최근 개정 1.1 2026.11 기능변경)
- 조달데이터허브: 서비스번호 00009 · 갱신일자 20240805 · 상세기능 8개 · 참고문서 조달청_OpenAPI참고자료_나라장터_발주계획현황서비스_1.1.docx
- 공지: ※ (26.11.20.) 서비스 사용량 증가로 인한 부하 절감을 위하여 요청파라미터 조회기간이 조정되었음을 알려드립니다. 상세한 사항은 첨부된 API가이드 문서를 참고하여 주시기 바랍니다.
- 공지: ※ 발주년월범위, 발주기관코드 등의 조건으로 검색하여 응답받으실 수 있습니다.
- 공지: ※ 반드시 발주계획정보가 존재하여야만 사전규격공개를 하거나 입찰공고를 등록할 수 있는 것은 아니며, 발주계획정보에 존재하지 않는 규격의 공개나 입찰공고 및 계약정보가 존재할 수 있습니다.
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 1개월 (실측 확인 2026-12-08) (7개 오퍼레이션)
- 최대 조회기간: `orderBgnYm`~`orderEndYm` 12개월 (실측 확인 2026-12-08) (`getOrderPlanSttusListThng`, `getOrderPlanSttusListCnstwk`, `getOrderPlanSttusListServc`, `getOrderPlanSttusListFrgcpt`)
- 최대 조회기간: `orderBgnYm`~`orderEndYm` 1개월 (실측 확인 2026-12-08) (`getOrderPlanSttusListThngPPSSrch`, `getOrderPlanSttusListCnstwkPPSSrch`, `getOrderPlanSttusListServcPPSSrch`, `getOrderPlanSttusListFrgcptPPSSrch`)
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 31일 (실측 확인 2026-12-08, 문서에 없음) (`getOrderPlanSttusListFrgcptPPSSrch`)
- 문서에는 있으나 카탈로그(승인 목록)에 없는 오퍼레이션: `getOrderPlanSttusAtchFileList`

## 나라장터 사전규격정보서비스 (`hrcsp_ssstndrd_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/HrcspSsstndrdInfoService` · 오퍼레이션 20개 · 상태: available
- 공공데이터포털: [15129437](https://www.data.go.kr/data/15129437/openapi.do) · 수정일 2026-08-10 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_사전규격정보서비스_1.0.docx (최근 개정 1.0 2026.08 현행화)
- 조달데이터허브: 서비스번호 00010 · 갱신일자 20240805 · 상세기능 20개 · 참고문서 
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 366일 (실측 확인 2026-12-08, 문서에 없음) (8개 오퍼레이션)

## 나라장터 입찰공고정보서비스 (`bid_public_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02` · 오퍼레이션 29개 · 상태: available
- 공공데이터포털: [15129394](https://www.data.go.kr/data/15129394/openapi.do) · 수정일 2026-11-10 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_입찰공고정보서비스_1.3_261110.docx (최근 개정 1.3 2026.11.10 조회조건변경)
- 조달데이터허브: 서비스번호 00011 · 갱신일자 20240805 · 상세기능 25개 · 참고문서 조달청_OpenAPI참고자료_나라장터_입찰공고정보서비스_1.3.docx
- 공지: ※ (26.11.10) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. (기존) 1개월 (변경) 7일
- 공지: ※ 각 오퍼레이션은 업무구분별(물품, 용역, 공사, 외자 등)로 구분되어 있으며 입찰공고정보의 업무구분에 맞는 오퍼레이션을 이용하여야 정상 응답받으실 수 있습니다.
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 7일 (실측 확인 2026-12-08) (전체)

## 나라장터 조달요청서비스 (`prcrmnt_req_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/PrcrmntReqInfoService` · 오퍼레이션 12개 · 상태: available
- 공공데이터포털: [15129468](https://www.data.go.kr/data/15129468/openapi.do) · 수정일 2026-04-10 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_조달요청서비스_1.2.docx (최근 개정 1.2 2026.04.09 항목추가)
- 조달데이터허브: 서비스번호 00012 · 갱신일자 20240805 · 상세기능 12개 · 참고문서 조달청_OpenAPI참고자료_나라장터_조달요청서비스_1.2.docx
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 366일 (실측 확인 2026-12-08, 문서에 없음) (5개 오퍼레이션)
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 31일 (실측 확인 2026-12-08, 문서에 없음) (5개 오퍼레이션)

## 공공조달통계정보서비스 (`pub_prcrmnt_stat_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/at/PubPrcrmntStatInfoService` · 오퍼레이션 14개 · 상태: suspended
- 공공데이터포털: [15129412](https://www.data.go.kr/data/15129412/openapi.do) · 수정일 2026-11-11 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_공공조달통계정보서비스_1.0.docx (최근 개정 1.0 2025 최초 개정)
- 조달데이터허브: 서비스번호 00013 · 갱신일자 20211203 · 상세기능 14개 · 참고문서 
- 공지: ※ 현재 공공조달통계정보서비스는 성능 문제로 일시 중단되어 있음을 알려드립니다.

## 누리장터 민간입찰공고서비스 (`prvt_bid_ntce`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/PrvtBidNtceService` · 오퍼레이션 10개 · 상태: available
- 공공데이터포털: [15129456](https://www.data.go.kr/data/15129456/openapi.do) · 수정일 2026-11-11 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_누리장터_민간입찰공고서비스_1.0_261111.docx (최근 개정 1.0 2026.11.11 조회 조건 변경)
- 조달데이터허브: 서비스번호 00014 · 갱신일자 20240805 · 상세기능 10개 · 참고문서 조달청_OpenAPI참고자료_누리장터_민간입찰공고서비스_1.0.docx
- 공지: ※ (26.11.11) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. (기존) 1년 (변경) 7일
- 공지: ※ 나라장터에 수요기관으로 등록할 수 없는 '수요기관 외의 자'가 전자조달시스템을 이용하여 전자입찰을 실시하고자 하는 경우 '누리장터'를 이용할 수 있습니다. 민간입찰공고정보는 '수요기관 외의 자'(예 : 아파트관리사무소, 영리법인 등) 누리장터에 등록된 민간입찰공고 관련 정보를 제공합니다.
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 7일 (실측 확인 2026-12-08) (9개 오퍼레이션)
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 366일 (실측 확인 2026-12-08, 문서값 7일) (`getPrvtBidPblancListInfoPrtcptPsblRgn`)

## 나라장터 사용자정보서비스 (`usr_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/UsrInfoService02` · 오퍼레이션 5개 · 상태: available
- 공공데이터포털: [15129466](https://www.data.go.kr/data/15129466/openapi.do) · 수정일 2026-05-15 · 트래픽 개발계정 : 10,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_사용자정보서비스_1.1.docx (최근 개정 1.1 2025.12.19 기능 추가)
- 조달데이터허브: 서비스번호 00015 · 갱신일자 20240805 · 상세기능 4개 · 참고문서 조달청_OpenAPI참고자료_나라장터_사용자정보서비스_1.1.docx
- 공지: ※ 코드정보시스템(code.go.kr)에 등록되지 않은 수요기관이 나라장터에 수요기관으로 등록하는 경우 나라장터 자체 수요기관코드가 채번됩니다.
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 366일 (실측 확인 2026-12-08, 문서에 없음) (`getDminsttInfo02`, `getPrcrmntCorpBasicInfo02`)
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 31일 (실측 확인 2026-12-08, 문서에 없음) (`getPrcrmntCorpIndstrytyInfo02`, `getPrcrmntCorpSplyPrdctInfo02`)

## 누리장터 민간낙찰정보서비스 (`prvt_scsbid_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/PrvtScsbidInfoService` · 오퍼레이션 7개 · 상태: available
- 공공데이터포털: [15129458](https://www.data.go.kr/data/15129458/openapi.do) · 수정일 2026-11-11 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_누리장터_민간낙찰정보서비스_1.0_261111.docx (최근 개정 1.0 2026.11.11. 조회 조건 변경)
- 조달데이터허브: 서비스번호 00016 · 갱신일자 20240805 · 상세기능 7개 · 참고문서 조달청_OpenAPI참고자료_누리장터_민간낙찰정보서비스_1.0.docx
- 공지: ※ (26.11.11) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. (기존) 1개월 (변경) 7일
- 공지: ※ 나라장터에 수요기관으로 등록할 수 없는 '수요기관 외의 자'가 전자조달시스템을 이용하여 전자입찰을 실시하고자 하는 경우 '누리장터'를 이용할 수 있습니다. 민간낙찰정보는 누리장터에 등록된 민간입찰공고의 낙찰 관련 정보를 제공합니다.
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 7일 (실측 확인 2026-12-08) (`getPrvtScsbidListSttus`, `getPrvtOpengResultListInfo`, `getPrvtScsbidListSttusPPSSrch`, `getPrvtOpengResultListInfoPPSSrch`)

## 누리장터 민간계약정보서비스 (`prvt_cntrct_info`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/PrvtCntrctInfoService` · 오퍼레이션 4개 · 상태: available
- 공공데이터포털: [15129469](https://www.data.go.kr/data/15129469/openapi.do) · 수정일 2026-11-11 · 트래픽 개발계정 : 1,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_누리장터_민간계약정보서비스_1.0_261111.docx (최근 개정 1.0 2026.11.11 조회 조건 변경)
- 조달데이터허브: 서비스번호 00017 · 갱신일자 20240805 · 상세기능 4개 · 참고문서 조달청_OpenAPI참고자료_누리장터_민간계약정보서비스_1.0.docx
- 공지: ※ (26.11.11) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. (기존) 1년 (변경) 7일
- 공지: ※ 나라장터에 수요기관으로 등록할 수 없는 '수요기관 외의 자'가 전자조달시스템을 이용하여 전자입찰을 실시하고자 하는 경우 '누리장터'를 이용할 수 있습니다. 민간계약정보는 누리장터에 등록된 민간계약건의 계약 관련 정보를 제공합니다.
- 최대 조회기간: `inqryBgnDt`~`inqryEndDt` 7일 (실측 확인 2026-12-08) (`getPrvtCntrctInfoList`, `getPrvtCntrctInfoListChgHstry`, `getPrvtCntrctInfoListDltHstry`)
- 최대 조회기간: `inqryBgnDate`~`inqryEndDate` 7일 (실측 확인 2026-12-08) (`getPrvtCntrctInfoListPPSSrch`)

## 나라장터 공공데이터개방표준서비스 (`pub_data_opn_std`)

- 엔드포인트: `https://apis.data.go.kr/1230000/ao/PubDataOpnStdService` · 오퍼레이션 3개 · 상태: available
- 공공데이터포털: [15058815](https://www.data.go.kr/data/15058815/openapi.do) · 수정일 2026-11-10 · 트래픽 개발계정 : 10,000 / 운영계정 : 활용사례 등록시 신청하면 트래픽 증가 가능
- 참고문서: 조달청_OpenAPI참고자료_나라장터_공공데이터개방표준서비스_1.2_261110.docx (최근 개정 1.2 2026.11.10 조회조건변경)
- 조달데이터허브: 서비스번호 00018 · 갱신일자 20240805 · 상세기능 4개 · 참고문서 조달청_OpenAPI참고자료_나라장터_공공데이터개방표준서비스_1.2.docx
- 공지: ※ (26.11.10) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. 1. 데이터셋 개방표준에 따른 입찰공고정보 (기존) 1개월 (변경) 7일 2. 데이터셋 개방표준에 따른 계약정보 (기존) 7일 (변경) 1일
- 최대 조회기간: `bidNtceBgnDt`~`bidNtceEndDt` 1일 (실측 확인 2026-12-08, 문서값 7일) (`getDataSetOpnStdBidPblancInfo`)
- 최대 조회기간: `opengBgnDt`~`opengEndDt` 1일 (실측 확인 2026-12-08) (`getDataSetOpnStdScsbidInfo`)
- 최대 조회기간: `cntrctCnclsBgnDate`~`cntrctCnclsEndDate` 1일 (실측 확인 2026-12-08) (`getDataSetOpnStdCntrctInfo`)
