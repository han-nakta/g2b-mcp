# 나라장터 입찰공고정보서비스 (`bid_public_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00011 · 엔드포인트: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02`
- 오퍼레이션 29개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 기타 · 단계: 입찰
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129394](https://www.data.go.kr/data/15129394/openapi.do) · 수정일 2026-11-10
- 참고문서: 조달청_OpenAPI참고자료_나라장터_입찰공고정보서비스_1.3_261110.docx (최근 개정 1.3 2026.11.10 조회조건변경)
- 조달데이터허브: 서비스번호 00011 · 갱신일자 20240805
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_BID_PUBLIC_INFO_API_KEY`)
- 공지: ※ (26.11.10) 서비스 사용량 증가로 인한 부하 절감을 위하여 전체 오퍼레이션에 대한 요청파라미터 조회기간을 아래와 같이 조정하였음을 알려드립니다. (기존) 1개월 (변경) 7일
- 공지: ※ 각 오퍼레이션은 업무구분별(물품, 용역, 공사, 외자 등)로 구분되어 있으며 입찰공고정보의 업무구분에 맞는 오퍼레이션을 이용하여야 정상 응답받으실 수 있습니다.

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getBidPblancIncntvRgnListInfo02`](#getbidpblancincntvrgnlistinfo02--입찰공고목록-정보에-대한-가산지역정보조회) | 입찰공고목록 정보에 대한 가산지역정보조회 | 7일 | 9 | 5 |
| [`getBidPblancListInfoAtchFileInfo02`](#getbidpblanclistinfoatchfileinfo02--입찰공고목록-정보에-대한-첨부파일정보조회) | 입찰공고목록 정보에 대한 첨부파일정보조회 | 7일 | 10 | 8 |
| [`getBidPblancListInfoServcPPSSrch02`](#getbidpblanclistinfoservcppssrch02--나라장터검색조건에-의한-입찰공고용역조회) | 나라장터검색조건에 의한 입찰공고용역조회 | 7일 | 23 | 116 |
| [`getBidPblancListInfoCnstwkPPSSrch02`](#getbidpblanclistinfocnstwkppssrch02--나라장터검색조건에-의한-입찰공고공사조회) | 나라장터검색조건에 의한 입찰공고공사조회 | 7일 | 22 | 143 |
| [`getBidPblancSubsiCnsttyIndstrytyListInfo02`](#getbidpblancsubsicnsttyindstrytylistinfo02--입찰공고목록-정보에-대한-부공종-정보조회) | 입찰공고목록 정보에 대한 부공종 정보조회 | 7일 | 9 | 7 |
| [`getBidPblancListInfoServc02`](#getbidpblanclistinfoservc02--입찰공고목록-정보에-대한-용역조회) | 입찰공고목록 정보에 대한 용역조회 | 7일 | 8 | 116 |
| [`getBidPblancListInfoFrgcpt02`](#getbidpblanclistinfofrgcpt02--입찰공고목록-정보에-대한-외자조회) | 입찰공고목록 정보에 대한 외자조회 | 7일 | 8 | 97 |
| [`getBidPblancListInfoThng02`](#getbidpblanclistinfothng02--입찰공고목록-정보에-대한-물품조회) | 입찰공고목록 정보에 대한 물품조회 | 7일 | 8 | 101 |
| [`getBidPblancListInfoCnstwkBsisAmount02`](#getbidpblanclistinfocnstwkbsisamount02--입찰공고목록-정보에-대한-공사기초금액조회) | 입찰공고목록 정보에 대한 공사기초금액조회 | 7일 | 8 | 33 |
| [`getBidPblancListBidPrceCalclAInfo02`](#getbidpblanclistbidprcecalclainfo02--입찰공고목록-정보에-대한-입찰가격산식a정보조회) | 입찰공고목록 정보에 대한 입찰가격산식A정보조회 | 7일 | 8 | 18 |
| [`getBidPblancListInfoFrgcptPPSSrch02`](#getbidpblanclistinfofrgcptppssrch02--나라장터검색조건에-의한-입찰공고외자조회) | 나라장터검색조건에 의한 입찰공고외자조회 | 7일 | 24 | 97 |
| [`getBidPblancListInfoThngPPSSrch02`](#getbidpblanclistinfothngppssrch02--나라장터검색조건에-의한-입찰공고물품조회) | 나라장터검색조건에 의한 입찰공고물품조회 | 7일 | 24 | 101 |
| [`getBidPblancListInfoThngBsisAmount02`](#getbidpblanclistinfothngbsisamount02--입찰공고목록-정보에-대한-물품기초금액조회) | 입찰공고목록 정보에 대한 물품기초금액조회 | 7일 | 8 | 24 |
| [`getBidPblancListInfoServcBsisAmount02`](#getbidpblanclistinfoservcbsisamount02--입찰공고목록-정보에-대한-용역기초금액조회) | 입찰공고목록 정보에 대한 용역기초금액조회 | 7일 | 8 | 26 |
| [`getBidPblancListInfoChgHstryThng02`](#getbidpblanclistinfochghstrythng02--입찰공고목록-정보에-대한-물품변경이력조회) | 입찰공고목록 정보에 대한 물품변경이력조회 | 7일 | 8 | 11 |
| [`getBidPblancListInfoChgHstryCnstwk02`](#getbidpblanclistinfochghstrycnstwk02--입찰공고목록-정보에-대한-공사변경이력조회) | 입찰공고목록 정보에 대한 공사변경이력조회 | 7일 | 8 | 13 |
| [`getBidPblancListInfoChgHstryServc02`](#getbidpblanclistinfochghstryservc02--입찰공고목록-정보에-대한-용역변경이력조회) | 입찰공고목록 정보에 대한 용역변경이력조회 | 7일 | 8 | 11 |
| [`getBidPblancListInfoLicenseLimit02`](#getbidpblanclistinfolicenselimit02--입찰공고목록-정보에-대한-면허제한정보조회) | 입찰공고목록 정보에 대한 면허제한정보조회 | 7일 | 9 | 9 |
| [`getBidPblancListInfoPrtcptPsblRgn02`](#getbidpblanclistinfoprtcptpsblrgn02--입찰공고목록-정보에-대한-참가가능지역정보조회) | 입찰공고목록 정보에 대한 참가가능지역정보조회 | 7일 | 9 | 6 |
| [`getBidPblancListInfoThngPurchsObjPrdct02`](#getbidpblanclistinfothngpurchsobjprdct02--입찰공고목록-정보에-대한-물품-구매대상물품조회) | 입찰공고목록 정보에 대한 물품 구매대상물품조회 | 7일 | 9 | 19 |
| [`getBidPblancListInfoServcPurchsObjPrdct02`](#getbidpblanclistinfoservcpurchsobjprdct02--입찰공고목록-정보에-대한-용역-구매대상물품조회) | 입찰공고목록 정보에 대한 용역 구매대상물품조회 | 7일 | 9 | 19 |
| [`getBidPblancListInfoFrgcptPurchsObjPrdct02`](#getbidpblanclistinfofrgcptpurchsobjprdct02--입찰공고목록-정보에-대한-외자-구매대상물품조회) | 입찰공고목록 정보에 대한 외자 구매대상물품조회 | 7일 | 9 | 22 |
| [`getBidPblancListInfoEorderAtchFileInfo02`](#getbidpblanclistinfoeorderatchfileinfo02--입찰공고목록-정보에-대한-e발주-첨부파일정보조회) | 입찰공고목록 정보에 대한 e발주 첨부파일정보조회 | 7일 | 8 | 6 |
| [`getBidPblancListInfoEtc02`](#getbidpblanclistinfoetc02--입찰공고목록-정보에-대한-기타공고조회) | 입찰공고목록 정보에 대한 기타공고조회 | 7일 | 8 | 39 |
| [`getBidPblancListInfoEtcPPSSrch02`](#getbidpblanclistinfoetcppssrch02--나라장터검색조건에-의한-입찰공고-기타조회) | 나라장터검색조건에 의한 입찰공고 기타조회 | 7일 | 13 | 39 |
| [`getBidPblancListPPIFnlRfpIssAtchFileInfo02`](#getbidpblanclistppifnlrfpissatchfileinfo02--입찰공고목록-정보에-대한-혁신장터-최종제안요청서-교부-첨부파일정보조회) | 입찰공고목록 정보에 대한 혁신장터 최종제안요청서 교부 첨부파일정보조회 | 7일 | 8 | 8 |
| [`getBidPblancListEvaluationIndstrytyMfrcInfo02`](#getbidpblanclistevaluationindstrytymfrcinfo02--입찰공고목록-정보에-대한-평가대상-주력분야-조회) | 입찰공고목록 정보에 대한 평가대상 주력분야 조회 | 7일 | 8 | 27 |
| [`getBidPblancJntcontrctDutyRgnListInfo02`](#getbidpblancjntcontrctdutyrgnlistinfo02--입찰공고목록-정보에-대한-공동도급의무지역-정보조회) | 입찰공고목록 정보에 대한 공동도급의무지역 정보조회 | 7일 | 9 | 6 |
| [`getBidPblancListInfoCnstwk02`](#getbidpblanclistinfocnstwk02--입찰공고목록-정보에-대한-공사조회) | 입찰공고목록 정보에 대한 공사조회 | 7일 | 8 | 143 |

## 오퍼레이션 상세

### `getBidPblancIncntvRgnListInfo02` — 입찰공고목록 정보에 대한 가산지역정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancIncntvRgnListInfo02`
- 설명: 검색조건에 공고게시일시와 입찰공고번호, 입찰공고차수를 통해 가산지역의 지역명을 조회 *입찰공고목록 정보에 대한 공사조회 응답메시지[가산지역명1~4] 오퍼레이션으로 분리
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: Added in the 02 service version; request parameters captured from data.go.kr 활용신청 현황 and response fields from the provider reference document on 2026-11-09.
- 호출 조건: Very slow at the provider: use a 1-day range. On 2026-12-21 a 2-day range took about 49 s and 4 days or more did not answer within 60 s.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `ServiceKey` | ServiceKey | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시 2:입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 1달 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 1달 조회 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 '2'인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고차수 (조회구분이 2인 경우 필수) |

**응답항목** (5개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `ntceNticeDt` | 공고게시일시 | 20 | 공고의게시일시 “YYYY-MM-DD HH:MM:SS” |  |
| `sno` | 순번 | 6 | 가산지역의 순번 |  |
| `IncntvRgnNm` | 가산지역명 | 100 | 공동도급 의무 지역의 지역명 | MCP 요약 노출(`IncntvRgnNm`) |

### `getBidPblancListInfoAtchFileInfo02` — 입찰공고목록 정보에 대한 첨부파일정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoAtchFileInfo02`
- 설명: 검색조건에 공고게시일시와 입찰공고번호, 입찰공고차수를 통해 첨부파일문서구분명, 첨부파일명 ,첨부파일URL 정보를 조회 *입찰공고목록 정보에 대한 공사/공사/용역/외자조회 응답메시지[공고규격파일명1 ~10] ,[ 공고규격서URL1~10], 현장설명서URL 1~5], 표준공고서URL]을 오퍼레이션으로 분리하여 첨부문서구분명으로 구별하여 제공
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: Added in the 02 service version; request parameters captured from data.go.kr 활용신청 현황 and response fields from the provider reference document on 2026-11-09.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `ServiceKey` | ServiceKey | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시 , 2.입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 7일 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 7일 조회 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호(조회구분이 '2'인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고차수 (조회구분이 2인 경우 필수) |
| `bsnsDivCd` | 업무구분코드 | 선택 | 2 | 업무구분코드가 1이면 물품, 2면 외자, 3이면 공사, 5면 용역 |

**응답항목** (8개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `atchSno` | 첨부순번 | 7 | 공고의 e발주 첨부파일 순번 |  |
| `docDivNm` | 문서구분명 | 50 | 공고의 첨부파일 문서구분 |  |
| `ntceNticeDt` | 공고게시일시 | 20 | 공고의게시일시 “YYYY-MM-DD HH:MM:SS” |  |
| `atchDocDivNm` | 첨부문서구분명 | 50 | 공고의 최종 제안요청서 교부 첨부파일 문서구분 | MCP 요약 노출(`atchDocDivNm`) |
| `atchFileNm` | 첨부파일명 | 200 | 공고의 첨부 파일명 |  |
| `atchFileUrl` | 첨부파일URL | 800 | 공고의 첨부파일 다운로드 URL |  |

### `getBidPblancListInfoServcPPSSrch02` — 나라장터검색조건에 의한 입찰공고용역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoServcPPSSrch02`
- 설명: 검색조건에 공고게시일시, 개찰일시 범위, 공고기관, 수요기관, 참조번호 등을 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 용역부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 조회시작일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 조회종료일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 ( 연계건의 경우 : 발주기관코드(orntCode)) 으로 검색 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 검색하고자하는 세부품명번호 |
| `intrntnlDivCd` | 국제구분코드 | 선택 | 1 | 검색하고자하는 국제구분코드 국내:1, 국제:2 ( 연계건의 경우 아래 내용 참고하여 검색) 국내/시설 입찰 공고일 경우 : 1 국외 입찰 공고일 경우 : 2 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `presmptPrceBgn` | 추정가격시작 | 선택 | 25 | 검색하고자하는 추정가격범위시작금액이상(원화,원) |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 17 | 검색하고자하는 조달요청번호 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시, 2:개찰일시 ( 연계건의 경우) 1. 공고게시일시 : 공고일자(pblancDate) 2. 개찰일시 : 개찰일시(opengDt) |
| `ntceInsttNm` | 공고기관명 | 선택 | 400 | 검색하고자하는 공고기관명 ※ 공고기관명 일부 입력시에도 조회 가능 |
| `dminsttNm` | 수요기관명 | 선택 | 400 | 검색하고자하는 수요기관명 ※ 수요기관명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 발주기관(ornt)) 으로 검색 |
| `indstrytyCd` | 업종코드 | 선택 | 4 | 검색하고자하는 업종코드 ( 연계건의 경우 : 면허제한목록(lcnsLmttList) 내 코드값으로 검색) |
| `indstrytyNm` | 업종명 | 선택 | 100 | 검색하고자하는 업종명 ※ 업종명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 면허제한목록(lcnsLmttList) 내 업종명으로 검색) |
| `bidNtceNm` | 입찰공고명 | 선택 | 1000 | 검색하고자하는 공고명 ※ 공고명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 입찰명(bidNm)) 으로 검색 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `prtcptLmtRgnCd` | 참가제한지역코드 | 선택 | 2 | 검색하고자하는 참가제한지역코드 11 : 서울특별시 26 : 부산광역시 27 : 대구광역시 28 : 인천광역시 29 : 광주광역시 30 : 대전광역시 31 : 울산광역시 36 : 세종특별자치시 41 : 경기도 42 : 강원도 43 : 충청북도 44 : 충청남도 45 : 전라북도 46 : 전라남도 47 : 경상북도 48 : 경상남도 50 : 제주도 51 : 강원특별자치도 52 : 전북특별자치도 12 : 전남광주통합특별시 99 : 기타 00: 전국 *전국 : 지역제한을 설정하지 않은 공고 |
| `prtcptLmtRgnNm` | 참가제한지역명 | 선택 | 100 | 검색하고자하는 참가제한지역명 ※ 참가제한지역명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 지역제한목록(areaLmttList) 내 지역명으로 검색) |
| `presmptPrceEnd` | 추정가격종료 | 선택 | 25 | 검색하고자하는 추정가격범위종료금액이하(원화,원) |
| `bidClseExcpYn` | 입찰마감제외여부 | 선택 | 1 | 검색하고자하는 입찰마감제외여부 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (116개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 일반, 변경, 취소, 재입찰, 연기, 긴급, 갱신, 긴급갱신 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 연계 데이터의 경우에서 부여한 발주기관코드(orntCode)가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식"전자","수기","없음","공고서참고" |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `pqApplDocRcptMthdNm` | PQ신청서접수방법명 | 30 | PQ대상공고에서 PQ심사신청서를 어떻게 받을지에 대한 코드명 |  |
| `pqApplDocRcptDt` | PQ신청서접수일시 | 19 | PQ심사신청서 접수 마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `tpEvalApplMthdNm` | TP심사신청방법명 | 30 | 공고의 TP심사신청방법명 |  |
| `tpEvalApplClseDt` | TP심사신청마감일시 | 19 | 공고의 TP심사신청마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `jntcontrctDutyRgnNm1` | 공동도급의무지역명1 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm2` | 공동도급의무지역명2 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm3` | 공동도급의무지역명3 | 200 | 공고의 공동도급의무지역명 |  |
| `rgnDutyJntcontrctRt` | 지역의무공동도급비율 | 20 | 지역의무공동동급시 3개지역의 공동도급합산 하한 비율(%) | MCP 요약 노출(`rgnDutyJntcontrctRt`) |
| `dtlsBidYn` | 내역입찰여부 | 1 | 내역입찰인지는 나타내는 항목으로 내역입찰일 경우 투찰시 내역서를 첨부해야함(Y/N) |  |
| `bidPrtcptLmtYn` | 입찰참가제한여부 | 1 | 공고의 입찰참가제한여부(Y/N) |  |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `asignBdgtAmt` | 배정예산금액 | 25 | 사업목적물을 달성하기 위하여 배정된 예산액 또는 설계금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `dcmtgOprtnDt` | 설명회실시일시 | 19 | 해당 공고에 대한 현장/입찰/과업 설명회를 실시하는 일시”YYYY-MM-DD HH:MM:SS” |  |
| `dcmtgOprtnPlce` | 설명회실시장소 | 100 | 해당 공고에 대한 설명회를 실시하는 경우 현장/입찰/과업 설명회를 실시하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기(Y/N) |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부 “전자납부허용”,”불허’으로 표기 |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `ppswGnrlSrvceYn` | 조달청일반용역여부 | 1 | 공고의 조달청일반용역여부(Y/N) |  |
| `srvceDivNm` | 용역구분명 | 30 | 공고의 용역구분명으로 일반용역/기술용역으로 구분 |  |
| `prdctClsfcLmtYn` | 물품분류제한여부 | 1 | 물품공고의 경우 물품분류번호로 제한할 경우 Y, 물품분류번호 제한없으면 N |  |
| `mnfctYn` | 제조여부 | 1 | 물품분류로 투찰제한시 제조물품으로 제한할 지 여부. "Y"일 경우 투찰시 업체의 경쟁입찰참가자격등록증에 공고서상 물품분류가 제조물품으로 등록되어 있어야 투찰가능(Y/N) | MCP 요약 노출(`mnfctYn`) |
| `purchsObjPrdctList` | 구매대상물품목록 | 4000 | 공고의 구매대상물품목록으로 [입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)],[입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)] 제공 |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 공500001 : 공동이행 공500002 : 분담이행 공500003 : 주계약자관리방식 공500004 : 단독계약 공500005 : 혼합방식 공500006 : 공동이행 또는 분담이행 공500007 : 혼합_단독 공500008 : 혼합_공동 공500012 : 해당없음으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급방식명 | 500 | 공고의 공동수급구성방식명 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `arsltCmptYn` | 실적경쟁여부 | 1 | 공고의 실적경쟁여부(Y/N) |  |
| `pqEvalYn` | PQ심사여부 | 1 | 공고의 PQ심사여부(Y/N) |  |
| `tpEvalYn` | TP심사여부 | 1 | 공고의 물품규격명(Y/N) |  |
| `ntceDscrptYn` | 공고설명여부 | 1 | 공고의 공고설명여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltReqstdocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주계획순번(6) 로 구성됨 | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `infoBizYn` | 정보화사업여부 | 1 | 정보화사업여부 Y/N |  |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 (연계공고건는 제외) |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `VAT` | 부가가치세 | 25 | 부가가치세 |  |
| `indutyVAT` | 주공종부가가치세 | 25 | 주공종부가가치세 |  |
| `rgnLmtBidLocplcJdgmBssCd` | 지역제한입찰소재지판단기준코드 | 1 | 지역제한입찰소재지판단기준코드 |  |
| `rgnLmtBidLocplcJdgmBssNm` | 지역제한입찰소재지판단기준명 | 25 | 지역제한입찰소재지판단기준명 |  |
| `pubPrcrmntLrgclsfcNm` | 공공조달대분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 대분류에 해당되는 명 |  |
| `pubPrcrmntMidclsfcNm` | 공공조달중분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 중분류에 해당되는 명 |  |
| `pubPrcrmntClsfcNo` | 공공조달분류번호 | 10 | 나라장터에서의 사업분류체계의 공공조달분류번호 |  |
| `techAbltEvlRt` | 기술능력평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 평가 비율 |  |
| `bidPrceEvlRt` | 입찰가격평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 입찰가격 평가 비율 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |
| `pubPrcrmntLrgClsfcNm` | 공공조달대분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 대분류에 해당되는 명 |  |
| `pubPrcrmntMidClsfcNm` | 공공조달중분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 중분류에 해당되는 명 |  |
| `pubPrcrmntClsfcNm` |  |  |  |  |

### `getBidPblancListInfoCnstwkPPSSrch02` — 나라장터검색조건에 의한 입찰공고공사조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoCnstwkPPSSrch02`
- 설명: 검색조건에 공고게시일시, 개찰일시 범위, 공고기관, 수요기관, 참조번호 등을 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 공사부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `prtcptLmtRgnNm` | 참가제한지역명 | 선택 | 100 | 검색하고자하는 참가제한지역명 ※ 참가제한지역명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 지역제한목록(areaLmttList) 내 지역명으로 검색) |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `indstrytyNm` | 업종명 | 선택 | 100 | 검색하고자하는 업종명 ※ 업종명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 면허제한목록(lcnsLmttList) 내 업종명으로 검색) |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 조회종료일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `ntceInsttNm` | 공고기관명 | 선택 | 400 | 검색하고자하는 공고기관명 ※ 공고기관명 일부 입력시에도 조회 가능 |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 17 | 검색하고자하는 조달요청번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 조회시작일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `bidNtceNm` | 입찰공고명 | 선택 | 1000 | 검색하고자하는 공고명 ※ 공고명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 입찰명(bidNm)) 으로 검색 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `prtcptLmtRgnCd` | 참가제한지역코드 | 선택 | 2 | 검색하고자하는 참가제한지역코드 11 : 서울특별시 26 : 부산광역시 27 : 대구광역시 28 : 인천광역시 29 : 광주광역시 30 : 대전광역시 31 : 울산광역시 36 : 세종특별자치시 41 : 경기도 42 : 강원도 43 : 충청북도 44 : 충청남도 45 : 전라북도 46 : 전라남도 47 : 경상북도 48 : 경상남도 50 : 제주도 51 : 강원특별자치도 52 : 전북특별자치도 12 : 전남광주통합특별시 99 : 기타 00: 전국 *전국 : 지역제한을 설정하지 않은 공고 |
| `presmptPrceEnd` | 추정가격종료 | 선택 | 25 | 검색하고자하는 추정가격범위종료금액이하(원화,원) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 ( 연계건의 경우 : 발주기관코드(orntCode)) 으로 검색 |
| `dminsttNm` | 수요기관명 | 선택 | 400 | 검색하고자하는 수요기관명 ※ 수요기관명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 발주기관(ornt)) 으로 검색 |
| `bidClseExcpYn` | 입찰마감제외여부 | 선택 | 1 | 검색하고자하는 입찰마감제외여부 |
| `intrntnlDivCd` | 국제입찰구분코드 | 선택 | 1 | 검색하고자하는 국제구분코드 국내:1, 국제:2 ( 연계건의 경우 아래 내용 참고하여 검색) 국내/시설 입찰 공고일 경우 : 1 국외 입찰 공고일 경우 : 2 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시, 2:개찰일시 ( 연계건의 경우 아래 내용 참고하여 검색) 1. 공고게시일시 : 공고일자(pblancDate) 2. 개찰일시 : 개찰일시(opengDt) |
| `indstrytyCd` | 업종코드 | 선택 | 4 | 검색하고자하는 업종코드 ( 연계건의 경우 : 면허제한목록(lcnsLmttList) 내 코드값으로 검색) |
| `presmptPrceBgn` | 추정가격시작 | 선택 | 25 | 검색하고자하는 추정가격범위시작금액이상(원화,원) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (143개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 일반, 변경, 취소, 재입찰, 연기, 긴급, 갱신, 긴급갱신 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400400400400400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식"전자","수기","없음","공고서참고" |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `pqApplDocRcptMthdNm` | PQ신청서접수방법명 | 30 | PQ대상공고에서 PQ심사신청서를 어떻게 받을지에 대한 코드명 |  |
| `pqApplDocRcptDt` | PQ신청서접수일시 | 19 | PQ심사신청서 접수 마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltApplDocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `jntcontrctDutyRgnNm1` | 공동도급의무지역명1 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm2` | 공동도급의무지역명2 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm3` | 공동도급의무지역명3 | 200 | 공고의 공동도급의무지역명 |  |
| `rgnDutyJntcontrctRt` | 지역의무공동도급비율 | 20 | 지역의무공동동급시 3개지역의 공동도급합산 하한 비율(%) | MCP 요약 노출(`rgnDutyJntcontrctRt`) |
| `dtlsBidYn` | 내역입찰여부 | 1 | 내역입찰인지는 나타내는 항목으로 내역입찰일 경우 투찰시 내역서를 첨부해야함(Y/N) |  |
| `bidPrtcptLmtYn` | 입찰참가제한여부 | 1 | 공고의 입찰참가제한여부(Y/N) |  |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `bdgtAmt` | 예산금액 | 25 | 공고의 예산금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `govsplyAmt` | 관급금액 | 21 | 공고의 관급금액(원화,원) |  |
| `aplBssCntnts` | 적용기준내용 | 500 | 공고의 적용기준내용 |  |
| `indstrytyEvlRt` | 업종평가비율 | 20 | 적격심사에서 사용하는 업종평가비율(%) |  |
| `mainCnsttyNm` | 주공종명 | 300 | 공고의 주공종명 |  |
| `mainCnsttyCnstwkPrearngAmt` | 주공종공사예정금액 | 21 | 적격심사시 주공종추정금액(원화,원) |  |
| `incntvRgnNm1` | 가산지역명1 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `incntvRgnNm2` | 가산지역명2 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `incntvRgnNm3` | 가산지역명3 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `incntvRgnNm4` | 가산지역명4 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `dcmtgOprtnDt` | 설명회실시일시 | 19 | 해당 공고에 대한 현장/입찰/과업 설명회를 실시하는 일시”YYYY-MM-DD HH:MM:SS” |  |
| `dcmtgOprtnPlce` | 설명회실시장소 | 100 | 해당 공고에 대한 설명회를 실시하는 경우 현장/입찰/과업 설명회를 실시하는 장소 |  |
| `contrctrcnstrtnGovsplyMtrlAmt` | 도급자설치관급자재금액 | 21 | 공고의 도급자설치관급자재금액(원화,원) |  |
| `govcnstrtnGovsplyMtrlAmt` | 관급자설치관급자재금액 | 21 | 공고의 관급자설치관급자재금액(원화,원) |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기(Y/N) |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부(Y/N) |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `cmmnSpldmdCnum` | 공동수급업체수 | 100 | 공고의 공동수급업체수 |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) |  |
| `sptDscrptDocUrl1` | 현장설명서URL1 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl2` | 현장설명서URL2 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl3` | 현장설명서URL3 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl4` | 현장설명서URL4 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl5` | 현장설명서URL5 | 500 | 공고의 현장설명서URL |  |
| `subsiCnsttyNm1` | 부대공종명1 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm2` | 부대공종명2 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm3` | 부대공종명3 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm4` | 부대공종명4 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm5` | 부대공종명5 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm6` | 부대공종명6 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm7` | 부대공종명7 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm8` | 부대공종명8 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm9` | 부대공종명9 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyIndstrytyEvlRt1` | 부공종업종평가비율1 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt2` | 부공종업종평가비율2 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt3` | 부공종업종평가비율3 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt4` | 부공종업종평가비율4 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt5` | 부공종업종평가비율5 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt6` | 부공종업종평가비율6 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt7` | 부공종업종평가비율7 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt8` | 부공종업종평가비율8 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt9` | 부공종업종평가비율9 | 20 | 공고의 부공종업종평가비율(%) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 1:공동이행, 2:분담이행, 3:공동+분담이행, 4:공동수급불허, 5:공동 or 분담, 6:주계약자관리방식으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급방식명 | 500 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 명임 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `cnsttyAccotShreRateList` | 공종별지분율목록 | 4000 | 공고의 공종별지분율 목록 [부업종코드명^부업종평가비율(%)],[부업종코드명^부업종평가비율(%)] | 민감: 전화/팩스 |
| `cnstrtnAbltyEvlAmtList` | 시공능력평가금액목록 | 4000 | 공고의 시공능력평가금액목록 [제한그룹번호^면허지역통합코드명^면허지역통합코드^시공능력평가금액],[제한그룹번호^면허지역통합코드명^면허지역통합코드^시공능력평가금액] |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `arsltCmptYn` | 실적경쟁여부 | 1 | 공고의 실적경쟁여부(Y/N) |  |
| `pqEvalYn` | PQ심사여부 | 1 | 공고의 PQ심사여부(Y/N) |  |
| `ntceDscrptYn` | 공고설명여부 | 1 | 공고의 공고설명여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `mainCnsttyPresmptPrce` | 주공종추정가격 | 25 | 주공종에 대한 추정가격(원화,원) |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주계획순번(6) 로 구성됨 | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `cnstrtsiteRgnNm` | 공사현장지역명 | 256 | 공사현장의 지역명 나라장터 화면에서 “공사현장” | MCP 요약 노출(`cnstrtsiteRgnNm`) |
| `rgnDutyJntcontrctYn` | 지역의무공동도급여부 | 1 | 지역업체 참여가 일정 지분율 이상일 경우에만 입창이 가능한 공고 여부 ( Y:해당 N:공고서에의함) |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ciblAplYn` | 건설산업법적용대상여부 | 1 | 건설산업기본법 적용 대상인지에 대한 여부 |  |
| `mtltyAdvcPsblYn` | 상호시장진출허용여부 | 1 | 건설업역(종합공사,전문공사)에 상호 진출 가능한지에 대한 여부 |  |
| `mtltyAdvcPsblYnCnstwkNm` | 건설산업법적용대상공사명 | 100 | 건설산업법 적용대상 공사명 |  |
| `VAT` | 부가가치세 | 25 | 부가가치세 |  |
| `indutyVAT` | 주공종부가가치세 | 25 | 주공종부가가치세 |  |
| `indstrytyMfrcFldEvlYn` | 주력분야평가여부 | 1 | 업종 주력분야 평가 대상 여부 |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `rgnLmtBidLocplcJdgmBssCd` | 지역제한입찰소재지판단기준코드 | 1 | 지역제한입찰소재지판단기준코드 |  |
| `rgnLmtBidLocplcJdgmBssNm` | 지역제한입찰소재지판단기준명 | 25 | 지역제한입찰소재지판단기준명 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |

### `getBidPblancSubsiCnsttyIndstrytyListInfo02` — 입찰공고목록 정보에 대한 부공종 정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancSubsiCnsttyIndstrytyListInfo02`
- 설명: 검색조건에 공고게시일시와 입찰공고번호, 입찰공고차수를 통해 부공종코드 ,부공종명, 공종업체평가비율을 조회 *입찰공고목록 정보에 대한 공사조회 응답메시지[부대공종명1~10] ,[ 부공종업종평가비율1~10]을 오퍼레이션으로 분리
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: Added in the 02 service version; request parameters captured from data.go.kr 활용신청 현황 and response fields from the provider reference document on 2026-11-09.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `ServiceKey` | ServiceKey | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시 2:입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 1달 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 1달 조회 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 '2'인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고차수 (조회구분이 2인 경우 필수) |

**응답항목** (7개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `ntceNticeDt` | 공고게시일시 | 20 | 공고의게시일시 “YYYY-MM-DD HH:MM:SS” |  |
| `sno` | 순번 | 6 | 부공종의 순번 |  |
| `subsiCnsttyCd` | 부공종코드 | 4 | 공고의 부대공종코드 |  |
| `subsiCnsttyNm` | 부공종명 | 300 | 공고의 부대공종명 | MCP 요약 노출(`subsiCnsttyNm`) |
| `subsiCnsttyIndstrytyEvlRt` | 부공종업종평가비율 | 0 | 공고의 부공종업종평가비율(%) |  |

### `getBidPblancListInfoServc02` — 입찰공고목록 정보에 대한 용역조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoServc02`
- 설명: 검색조건에 등록일시, 입찰공고번호, 변경일시를 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 용역부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryBgnDt` | 조회시작일시(등록일시시작) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `inqryEndDt` | 조회종료일시(등록일시끝) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 , 3.변경일시 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '2' 선택시 필수) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (116개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 등록공고, 변경공고, 취소공고, 재공고 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식"전자","수기","없음","공고서참고" |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `pqApplDocRcptMthdNm` | PQ신청서접수방법명 | 30 | PQ대상공고에서 PQ심사신청서를 어떻게 받을지에 대한 코드명 |  |
| `pqApplDocRcptDt` | PQ신청서접수일시 | 19 | PQ심사신청서 접수 마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `tpEvalApplMthdNm` | TP심사신청방법명 | 30 | 공고의 TP심사신청방법명 |  |
| `tpEvalApplClseDt` | TP심사신청마감일시 | 19 | 공고의 TP심사신청마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `jntcontrctDutyRgnNm1` | 공동도급의무지역명1 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm2` | 공동도급의무지역명2 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm3` | 공동도급의무지역명3 | 200 | 공고의 공동도급의무지역명 |  |
| `rgnDutyJntcontrctRt` | 지역의무공동도급비율 | 20 | 지역의무공동동급시 3개지역의 공동도급합산 하한 비율(%) | MCP 요약 노출(`rgnDutyJntcontrctRt`) |
| `dtlsBidYn` | 내역입찰여부 | 1 | 내역입찰인지는 나타내는 항목으로 내역입찰일 경우 투찰시 내역서를 첨부해야함(Y/N) |  |
| `bidPrtcptLmtYn` | 입찰참가제한여부 | 1 | 공고의 입찰참가제한여부(Y/N) |  |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `asignBdgtAmt` | 배정예산금액 | 25 | 사업목적물을 달성하기 위하여 배정된 예산액 또는 설계금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `dcmtgOprtnDt` | 설명회실시일시 | 19 | 해당 공고에 대한 현장/입찰/과업 설명회를 실시하는 일시”YYYY-MM-DD HH:MM:SS” |  |
| `dcmtgOprtnPlce` | 설명회실시장소 | 100 | 해당 공고에 대한 설명회를 실시하는 경우 현장/입찰/과업 설명회를 실시하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기(Y/N) |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부 “전자납부허용”,”불허’으로 표기 |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `ppswGnrlSrvceYn` | 조달청일반용역여부 | 1 | 공고의 조달청일반용역여부(Y/N) |  |
| `srvceDivNm` | 용역구분명 | 30 | 공고의 용역구분명으로 일반용역/기술용역으로 구분 |  |
| `prdctClsfcLmtYn` | 물품분류제한여부 | 1 | 물품공고의 경우 물품분류번호로 제한할 경우 Y, 물품분류번호 제한없으면 N |  |
| `mnfctYn` | 제조여부 | 1 | 물품분류로 투찰제한시 제조물품으로 제한할 지 여부. "Y"일 경우 투찰시 업체의 경쟁입찰참가자격등록증에 공고서상 물품분류가 제조물품으로 등록되어 있어야 투찰가능(Y/N) | MCP 요약 노출(`mnfctYn`) |
| `purchsObjPrdctList` | 구매대상물품목록 | 4000 | 공고의 구매대상물품목록으로 [입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)],[입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)] |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 1:공동이행, 2:분담이행, 3:공동+분담이행, 4:공동수급불허, 5:공동 or 분담, 6:주계약자관리방식으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급구성방식명 | 500 | 공고의 공동수급구성방식명 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `arsltCmptYn` | 실적경쟁여부 | 1 | 공고의 실적경쟁여부(Y/N) |  |
| `pqEvalYn` | PQ심사여부 | 1 | 공고의 PQ심사여부(Y/N) |  |
| `tpEvalYn` | TP심사여부 | 1 | 공고의 물품규격명(Y/N) |  |
| `ntceDscrptYn` | 공고설명여부 | 1 | 공고의 공고설명여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltReqstdocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰) TA(계약) DD:(발주계획) BD(사전규격), BK(통합입찰) | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `infoBizYn` | 정보화사업여부 | 1 | 정보화사업여부 Y/N |  |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `VAT` | 부가가치세 | 25 | 부가가치세 |  |
| `indutyVAT` | 주공종부가가치세 | 25 | 주공종부가가치세 |  |
| `rgnLmtBidLocplcJdgmBssCd` | 지역제한입찰소재지판단기준코드 | 1 | 지역제한입찰소재지판단기준코드 |  |
| `rgnLmtBidLocplcJdgmBssNm` | 지역제한입찰소재지판단기준명 | 25 | 지역제한입찰소재지판단기준명 |  |
| `pubPrcrmntLrgclsfcNm` | 공공조달대분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 대분류에 해당되는 명 |  |
| `pubPrcrmntMidclsfcNm` | 공공조달중분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 중분류에 해당되는 명 |  |
| `pubPrcrmntClsfcNo` | 공공조달분류번호 | 10 | 나라장터에서의 사업분류체계의 공공조달분류번호 |  |
| `pubPrcrmntClsfcNm` | 공공조달분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호명 |  |
| `techAbltEvlRt` | 기술능력평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 평가 비율 |  |
| `bidPrceEvlRt` | 입찰가격평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 입찰가격 평가 비율 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |
| `pubPrcrmntLrgClsfcNm` | 공공조달대분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 대분류에 해당되는 명 |  |
| `pubPrcrmntMidClsfcNm` | 공공조달중분류명 | 100 | 나라장터에서의 사업분류체계의 공공조달분류번호의 중분류에 해당되는 명 |  |

### `getBidPblancListInfoFrgcpt02` — 입찰공고목록 정보에 대한 외자조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoFrgcpt02`
- 설명: 검색조건에 등록일시, 입찰공고번호, 변경일시를 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 외자 부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `inqryBgnDt` | 조회시작일시(등록일시시작) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '1' 선택시 필수) |
| `inqryEndDt` | 조회종료일시(등록일시끝) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 , 3.변경일시 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (97개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 등록공고, 변경공고, 취소공고, 재공고 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식을 받지 않을 것인지 전자문서로 받을 것인지 또는 수기로 받을 것인지에 따라 “없음”,“전자문서”,“수기” |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `prdctClsfcLmtYn` | 물품분류제한여부 | 1 | 물품공고의 경우 물품분류번호로 제한할 경우 Y, 물품분류번호 제한없으면 N |  |
| `mnfctYn` | 제조여부 | 1 | 물품분류로 투찰제한시 제조물품으로 제한할 지 여부. "Y"일 경우 투찰시 업체의 경쟁입찰참가자격등록증에 공고서상 물품분류가 제조물품으로 등록되어 있어야 투찰가능(Y/N) | MCP 요약 노출(`mnfctYn`) |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `asignBdgtAmt` | 배정예산금액 | 25 | 사업목적물을 달성하기 위하여 배정된 예산액 또는 설계금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기 |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부 “전자납부허용”,”불허’으로 표기 |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `prdctSno` | 물품순번 | 6 | 공고의 물품목록순번 |  |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 물품분류번호(8자리) + 물품식별번호(앞2자리) [물품목록정보의 관리 및 이용에 관한 규정 제12조] | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctSpecNm` | 물품규격명 | 200 | 공고의 물품규격명 |  |
| `prdctQty` | 물품수량 | 25 | 공고의 물품수량 | MCP 요약 노출(`prdctQty`) |
| `prdctUnit` | 물품단위 | 30 | 공고의 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctUprc` | 물품단가 | 25 | 공고의 물품단가 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 공고의 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 공고의 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `dlvryCndtnNm` | 인도조건명 | 200 | 인도 받을 장소 |  |
| `purchsObjPrdctList` | 구매대상물품목록 | 4000 | 공고의 구매대상물품목록으로 [입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)],[입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)] 제공 |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 공500001 : 공동이행 공500002 : 분담이행 공500003 : 주계약자관리방식 공500004 : 단독계약 공500005 : 혼합방식 공500006 : 공동이행 또는 분담이행 공500007 : 혼합_단독 공500008 : 혼합_공동 공500012 : 해당없음으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급방식명 | 500 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 명임 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltApplDocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주계획순번(6) 로 구성됨 | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰) TA(계약) DD:(발주계획) BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `techAbltEvlRt` | 기술능력평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 평가 비율 |  |
| `bidPrceEvlRt` | 입찰가격평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 입찰가격 평가 비율 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |

### `getBidPblancListInfoThng02` — 입찰공고목록 정보에 대한 물품조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoThng02`
- 설명: 검색조건에 등록일시, 입찰공고번호, 변경일시를 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 물품부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '2' 선택시 필수) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 , 3.변경일시 |
| `inqryBgnDt` | 조회시작일시(등록일시시작) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryEndDt` | 조회종료일시(등록일시끝) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (101개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 일반, 변경, 취소, 재입찰, 연기, 긴급, 갱신, 긴급갱신 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식"전자","수기","없음","공고서참고" |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `prdctClsfcLmtYn` | 물품분류제한여부 | 1 | 물품공고의 경우 물품분류번호로 제한할 경우 Y, 물품분류번호 제한없으면 N |  |
| `mnfctYn` | 제조여부 | 1 | 물품분류로 투찰제한시 제조물품으로 제한할 지 여부. "Y"일 경우 투찰시 업체의 경쟁입찰참가자격등록증에 공고서상 물품분류가 제조물품으로 등록되어 있어야 투찰가능(Y/N) | MCP 요약 노출(`mnfctYn`) |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `asignBdgtAmt` | 배정예산금액 | 25 | 사업목적물을 달성하기 위하여 배정된 예산액 또는 설계금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기(Y/N) |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부(Y/N) |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 물품분류번호(8자리) + 물품식별번호(앞2자리) [물품목록정보의 관리 및 이용에 관한 규정 제12조] | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctSpecNm` | 물품규격명 | 200 | 공고의 물품규격명 |  |
| `prdctQty` | 물품수량 | 25 | 공고의 물품수량 | MCP 요약 노출(`prdctQty`) |
| `prdctUnit` | 물품단위 | 30 | 공고의 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctUprc` | 물품단가 | 25 | 공고의 물품단가 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 공고의 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 공고의 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `dlvryCndtnNm` | 인도조건명 | 200 | 인도 받을 장소 |  |
| `purchsObjPrdctList` | 구매대상물품목록 | 4000 | 공고의 구매대상물품목록으로 [입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)],[입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)] 제공 |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 공500001 : 공동이행 공500002 : 분담이행 공500003 : 주계약자관리방식 공500004 : 단독계약 공500005 : 혼합방식 공500006 : 공동이행 또는 분담이행 공500007 : 혼합_단독 공500008 : 혼합_공동 공500012 : 해당없음으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급방식명 | 500 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 명임 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltApplDocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰) TA(계약) DD:(발주계획) BD(사전규격), BK(통합입찰) | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `infoBizYn` | 정보화사업여부 | 1 | 정보화사업여부 Y/N |  |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `VAT` | 부가가치세 | 25 | 부가가치세 |  |
| `indutyVAT` | 주공종부가가치세 | 25 | 주공종부가가치세 |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `rgnLmtBidLocplcJdgmBssCd` | 지역제한입찰소재지판단기준코드 | 1 | 지역제한입찰소재지판단기준코드 |  |
| `rgnLmtBidLocplcJdgmBssNm` | 지역제한입찰소재지판단기준명 | 25 | 지역제한입찰소재지판단기준명 |  |
| `techAbltEvlRt` | 기술능력평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 평가 비율 |  |
| `bidPrceEvlRt` | 입찰가격평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 입찰가격 평가 비율 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |

### `getBidPblancListInfoCnstwkBsisAmount02` — 입찰공고목록 정보에 대한 공사기초금액조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoCnstwkBsisAmount02`
- 설명: 검색조건에 기초금액 등록일시, 입찰공고번호를 입력하여 입찰공고번호, 입찰공고명, 기초금액, 기초금액공개일시, 예비가격범위시작율, 평가기준금액, 난이도계수, 기타경비기준율 등의 공사의 기초금액정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분 “1” 선택시 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 “2” 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분 “1” 선택시 필수) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:입력일시 , 2.입찰공고번호 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (33개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `bssamt` | 기초금액 | 21 | 예정가격 작성 과정에서 거래실례가격, 원가계산가격 등에 의하여 조사한 가격이나 설계가격에 대하여 계약담당공무원이 그 적정여부를 검토조정한 가격(기초금액)(원화,원) | MCP 요약 노출(`base_price_band`, 금액대만) |
| `bssamtOpenDt` | 기초금액공개일시 | 19 | 기초금액공개일시 “YYYY-MM-DD HH:MM:SS” |  |
| `rsrvtnPrceRngBgnRate` | 예비가격범위시작률 | 7 | 예비가격범위시작율(%) |  |
| `rsrvtnPrceRngEndRate` | 예비가격범위종료율 | 7 | 예비가격범위종료율(%) |  |
| `evlBssAmt` | 평가기준금액 | 21 | 적정성 평가를 위한 평가기준금액(원화,원) |  |
| `dfcltydgrCfcnt` | 난이도계수 | 5 | 적정성 평가를 위한 난이도계수 |  |
| `etcGnrlexpnsBssRate` | 기타경비기준율 | 8 | 기타경비기준율(%) |  |
| `gnrlMngcstBssRate` | 일반관리비기준율 | 8 | 일반관리비기준율(%) |  |
| `prftBssRate` | 이윤기준율 | 8 | 이윤기준율(%) |  |
| `lbrcstBssRate` | 노무비기준율 | 8 | 노무비기준율(%) |  |
| `sftyMngcst` | 산업안전보건관리비 | 17 | 산업안전보건관리비(원화,원) |  |
| `rtrfundNon` | 퇴직공제부금비 | 17 | 퇴직공제부금비(원화,원) |  |
| `envCnsrvcst` | 환경보전비 | 15 | 환경보전비(원화,원) |  |
| `scontrctPayprcePayGrntyFee` | 하도급대금지급보증수수료 | 21 | 하도급대금지급보증수수료(원화,원) |  |
| `mrfnHealthInsrprm` | 국민건강보험료 | 18 | 국민건강보험료(원화,원) |  |
| `npnInsrprm` | 국민연금보험료 | 18 | 국민연금보험료(원화,원) |  |
| `rmrk1` | 비고1 | 1000 | 기초금액 공개시 업체에게 전달할 메세지사항1 |  |
| `rmrk2` | 비고2 | 1000 | 기초금액 공개시 업체에게 전달할 메세지사항2 |  |
| `odsnLngtrmrcprInsrprm` | 노인장기요양보험료 | 18 | 노인장기요양보험료(원화,원) |  |
| `usefulAmt` | 가용금액 | 21 | 수요기관 예산에서 수수료를 제외한 금액(원화,원) |  |
| `inptDt` | 입력일시 | 19 | 공고를 저장한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`inptDt`) |
| `sftyChckMngcst` | 안전관리비 | 17 | 안전관리비 (원화,원) |  |
| `bidPrceCalclAYn` | 입찰가격산식A여부 | 1 | 나라장터 화면의 입찰공고의 A값 표시여부 |  |
| `bssAmtPurcnstcst` | 기초금액순공사비 | 22 | 기초금액 중 순공사비 (재료비,노무비,경비,및 이에 대한 부가가치세 합산금액) |  |
| `qltyMngcst` | 품질관리비 | 22 | 건설공사의 시설물 안전 및 유지관리에 관한 품질시험비(품질시험에 필요한 재료비, 노무비, 경비)와 품질관리활동비(품질시험비 외 품질관리활동에 필요한 비용)에 소요되는 비용 |  |
| `qltyMngcstAObjYn` | 품질관리비A적용대상여부 | 1 | 품질관리비가 A값의 합산에 포함히 되는지 적용여부 |  |
| `smkpAmt` | 표준시장단가금액 | 22 | 표준시장단가금액 (원화,원) |  |
| `smkpAmtYn` | 표준시장단가금액A적용대상여부 | 1 | 표준시장단가금액이 A값의 합산에 포함히 되는지 적용여부 |  |
| `bidPrceCalclAValYn` | 입찰가격산식A여부 |  | 나라장터 화면의 입찰공고의 A값 표시여부 |  |

### `getBidPblancListBidPrceCalclAInfo02` — 입찰공고목록 정보에 대한 입찰가격산식A정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListBidPrceCalclAInfo02`
- 설명: 검색조건에 공고게시일시와 입찰공고번호를 입력하여 입찰가격산식 A값 적용 공고의 합산항목인 국민연금보험료, 국민건강보험료, 퇴직공제부금비, 노인장기요양보험료, 산업안전보건관리비, 안전관리비, 품질관리비, 품질관리비 적용대상여부등 입찰가격산식A정보 조회 ( 복수예가는 A값 공개 시 제공)
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1: 공고게시일시 , 2: 입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 등록일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 ) *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 등록일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 ) *입력값이 없을 경우 현재일로 부터 하루기준 조회 시 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '2' 선택시 필수) |

**응답항목** (18개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `ntceNticeDt` | 공고게시일시 | 20 | 공고게시일시 “YYYY-MM-DD HH:MM:SS” |  |
| `sno` | 순번 | 6 |  |  |
| `rgnDutyJntcontrctRt` | 지역의무공동도급비율 | 19 |  | MCP 요약 노출(`rgnDutyJntcontrctRt`) |
| `JntcontrctDutyRgnNm` | 공동도급의무지역명 | 200 |  | MCP 요약 노출(`JntcontrctDutyRgnNm`) |
| `mrfnHealthInsrprm` | 국민건강보험료 | 18 | 국민건강보험료(원화,원) |  |
| `npnInsrprm` | 국민연금보험료 | 18 | 국민연금보험료(원화,원) |  |
| `odsnLngtrmrcprInsrprm` | 노인장기요양보험료 | 18 | 노인장기요양보험료(원화,원) |  |
| `qltyMngcst` | 품질관리비 | 22 | 건설공사의 시설물 안전 및 유지관리에 관한 품질시험비(품질시험에 필요한 재료비, 노무비, 경비)와 품질관리활동비(품질시험비 외 품질관리활동에 필요한 비용)에 소요되는 비용 |  |
| `qltyMngcstAObjYn` | 품질관리비A적용대상여부 | 1 | 품질관리비가 A값의 합산에 포함히 되는지 적용여부 |  |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `bidPrceCalclAOpenDt` | 입찰가격산식A공개일시 | 19 | 입찰가격산식 A 값공개일시 “YYYY-MM-DD HH:MM:SS” |  |
| `sftyMngcst` | 산업안전보건관리비 | 17 | 산업안전보건관리비 (원화,원) |  |
| `sftyChckMngcst` | 안전관리비 | 17 | 안전관리비 (원화,원) |  |
| `rtrfundNon` | 퇴직공제부금비 | 17 | 퇴직공제부금비(원화,원) |  |
| `smkpAmt` | 표준시장단가금액 | 22 | 표준시장단가금액 (원화,원) |  |
| `smkpAmtYn` | 표준시장단가금액A적용대상여부 | 1 | 표준시장단가금액이 A값의 합산에 포함히 되는지 적용여부 |  |

### `getBidPblancListInfoFrgcptPPSSrch02` — 나라장터검색조건에 의한 입찰공고외자조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoFrgcptPPSSrch02`
- 설명: 검색조건에 공고게시일시, 개찰일시 범위, 공고기관, 수요기관, 참조번호 등을 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 외자부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `indstrytyCd` | 업종코드 | 선택 | 4 | 검색하고자하는 업종코드 |
| `indstrytyNm` | 업종명 | 선택 | 100 | 검색하고자하는 업종명 ※ 업종명 일부 입력시에도 조회 가능 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `dminsttNm` | 수요기관명 | 선택 | 400 | 검색하고자하는 수요기관명 ※ 수요기관명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 발주기관(ornt)) 으로 검색 |
| `presmptPrceBgn` | 추정가격시작 | 선택 | 25 | 검색하고자하는 추정가격범위시작금액이상(원화,원) (외자 업무의 경우 해당 컬럼 검색 불가) |
| `intrntnlDivCd` | 국제구분코드 | 선택 | 1 | 검색하고자하는 국제구분코드 국내:1, 국제:2 ( 연계건의 경우 아래 내용 참고하여 검색) 국내/시설 입찰 공고일 경우 : 1 국외 입찰 공고일 경우 : 2 |
| `bidNtceNm` | 입찰공고명 | 선택 | 1000 | 검색하고자하는 공고명 ※ 공고명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 사업명(bsnsNm)) 으로 검색 |
| `ntceInsttNm` | 공고기관명 | 선택 | 400 | 검색하고자하는 공고기관명 ※ 공고기관명 일부 입력시에도 조회 가능 |
| `presmptPrceEnd` | 추정가격종료 | 선택 | 25 | 검색하고자하는 추정가격범위종료금액이하(원화,원) (외자 업무의 경우 해당 컬럼 검색 불가) |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 조회종료일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 |
| `bidClseExcpYn` | 입찰마감제외여부 | 선택 | 1 | 검색하고자하는 입찰마감제외여부 |
| `prtcptLmtRgnCd` | 참가제한지역코드 | 선택 | 2 | 검색하고자하는 참가제한지역코드 11 : 서울특별시 26 : 부산광역시 27 : 대구광역시 28 : 인천광역시 29 : 광주광역시 30 : 대전광역시 31 : 울산광역시36 : 세종특별자치시 41 : 경기도 42 : 강원도 43 : 충청북도 44 : 충청남도 45 : 전라북도 46 : 전라남도 47 : 경상북도 48 : 경상남도 50 : 제주도 51 : 강원특별자치도 52 : 전북특별자치도 12 : 전남광주통합특별시 99 : 기타 00: 전국 *전국 : 지역제한을 설정하지 않은 공고 |
| `prtcptLmtRgnNm` | 참가제한지역명 | 선택 | 100 | 검색하고자하는 참가제한지역명 ※ 참가제한지역명 일부 입력시에도 조회 가능 *전국 : 지역제한을 설정하지 않은 공고 |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 17 | 검색하고자하는 조달요청번호 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시, 2:개찰일시 ( 연계건의 경우) 1. 공고게시일시 : 공고일자(pblancDate) 2. 개찰일시 : 개찰일시(opengDt) |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 조회시작일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `masYn` | 다수공급경쟁자여부 | 선택 | 1 | 검색하고자하는 다수공급경쟁자여부 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 검색하고자하는 세부품명번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (97개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 등록공고, 변경공고, 취소공고, 재공고 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식을 받지 않을 것인지 전자문서로 받을 것인지 또는 수기로 받을 것인지에 따라 “없음”,“전자문서”,“수기” |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `prdctClsfcLmtYn` | 물품분류제한여부 | 1 | 물품공고의 경우 물품분류번호로 제한할 경우 Y, 물품분류번호 제한없으면 N |  |
| `mnfctYn` | 제조여부 | 1 | 물품분류로 투찰제한시 제조물품으로 제한할 지 여부. "Y"일 경우 투찰시 업체의 경쟁입찰참가자격등록증에 공고서상 물품분류가 제조물품으로 등록되어 있어야 투찰가능(Y/N) | MCP 요약 노출(`mnfctYn`) |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `asignBdgtAmt` | 배정예산금액 | 25 | 사업목적물을 달성하기 위하여 배정된 예산액 또는 설계금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기 |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부(Y/N) |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `prdctSno` | 물품순번 | 6 | 공고의 물품목록순번 |  |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 물품분류번호(8자리) + 물품식별번호(앞2자리) [물품목록정보의 관리 및 이용에 관한 규정 제12조] | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctSpecNm` | 물품규격명 | 200 | 공고의 물품규격명 |  |
| `prdctQty` | 물품수량 | 25 | 공고의 물품수량 | MCP 요약 노출(`prdctQty`) |
| `prdctUnit` | 물품단위 | 30 | 공고의 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctUprc` | 물품단가 | 25 | 공고의 물품단가 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 공고의 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 공고의 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `dlvryCndtnNm` | 인도조건명 | 200 | 인도 받을 장소 |  |
| `purchsObjPrdctList` | 구매대상물품목록 | 4000 | 공고의 구매대상물품목록으로 [입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)],[입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)] 제공 |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 1:공동이행, 2:분담이행, 3:공동+분담이행, 4:공동수급불허, 5:공동 or 분담, 6:주계약자관리방식으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급방식명 | 500 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 명임 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltApplDocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주계획순번(6) 로 구성됨 | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 (연계공고건는 제외) |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `techAbltEvlRt` | 기술능력평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 평가 비율 |  |
| `bidPrceEvlRt` | 입찰가격평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 입찰가격 평가 비율 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |

### `getBidPblancListInfoThngPPSSrch02` — 나라장터검색조건에 의한 입찰공고물품조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoThngPPSSrch02`
- 설명: 검색조건에 공고게시일시, 개찰일시 범위, 공고기관, 수요기관, 참조번호 등을 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 물품부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `bidClseExcpYn` | 입찰마감제외여부 | 선택 | 1 | 검색하고자하는 입찰마감제외여부 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 조회종료일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `ntceInsttNm` | 공고기관명 | 선택 | 400 | 검색하고자하는 공고기관명 ※ 공고기관명 일부 입력시에도 조회 가능 |
| `presmptPrceBgn` | 추정가격시작 | 선택 | 25 | 검색하고자하는 추정가격범위시작금액이상(원화,원) |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 조회시작일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `bidNtceNm` | 입찰공고명 | 선택 | 1000 | 검색하고자하는 공고명 ※ 공고명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 입찰명(bidNm)) 으로 검색 |
| `dminsttCd` | 수요기관코드 | 선택 | 7 | 검색하고자하는 수요기관코드 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드 입력 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드 입력 ( 연계건의 경우 : 발주기관코드(orntCode)) 으로 검색 |
| `dminsttNm` | 수요기관명 | 선택 | 400 | 검색하고자하는 수요기관명 ※ 수요기관명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 발주기관(ornt)) 으로 검색 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `prtcptLmtRgnCd` | 참가제한지역코드 | 선택 | 2 | 검색하고자하는 참가제한지역코드 11 : 서울특별시 26 : 부산광역시 27 : 대구광역시 28 : 인천광역시 29 : 광주광역시 30 : 대전광역시 31 : 울산광역시 36 : 세종특별자치시 41 : 경기도 42 : 강원도 43 : 충청북도 44 : 충청남도 45 : 전라북도 46 : 전라남도 47 : 경상북도 48 : 경상남도 50 : 제주도 51 : 강원특별자치도 52 : 전북특별자치도 12 : 전남광주통합특별시 99 : 기타 00: 전국 *전국 : 지역제한을 설정하지 않은 공고 |
| `prcrmntReqNo` | 조달요청번호 | 선택 | 13 | 검색하고자하는 조달요청번호 |
| `intrntnlDivCd` | 국제구분코드 | 선택 | 1 | 검색하고자하는 국제구분코드 국내:1, 국제:2 ( 연계건의 경우 아래 내용 참고하여 검색) 국내/시설 입찰 공고일 경우 : 1 국외 입찰 공고일 경우 : 2 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `indstrytyNm` | 업종명 | 선택 | 100 | 검색하고자하는 업종명 ※ 업종명 일부 입력시에도 조회 가능 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시, 2:개찰일시 ( 연계건의 경우 아래 내용 참고하여 검색) 1. 공고게시일시 : 공고일자(pblancDate) 2. 개찰일시 : 개찰일시(opengDt) |
| `prtcptLmtRgnNm` | 참가제한지역명 | 선택 | 100 | 검색하고자하는 참가제한지역명 ※ 참가제한지역명 일부 입력시에도 조회 가능 ( 연계건의 경우 : 지역제한목록(areaLmttList) 내 지역명으로 검색) |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `dtilPrdctClsfcNo` | 세부품명번호 | 선택 | 10 | 검색하고자하는 세부품명번호 |
| `indstrytyCd` | 업종코드 | 선택 | 4 | 검색하고자하는 업종코드 |
| `presmptPrceEnd` | 추정가격종료 | 선택 | 25 | 검색하고자하는 추정가격범위종료금액이하(원화,원) |
| `masYn` | 다수공급경쟁자여부 | 선택 | 1 | 검색하고자하는 다수공급경쟁자여부 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (101개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 등록공고, 변경공고, 취소공고, 재공고 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 연계 데이터의 경우에서 부여한 발주기관코드(orntCode)가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식을 받지 않을 것인지 전자문서로 받을 것인지 또는 수기로 받을 것인지에 따라 “없음”,“전자문서”,“수기” |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 256400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `prdctClsfcLmtYn` | 물품분류제한여부 | 1 | 물품공고의 경우 물품분류번호로 제한할 경우 Y, 물품분류번호 제한없으면 N |  |
| `mnfctYn` | 제조여부 | 1 | 물품분류로 투찰제한시 제조물품으로 제한할 지 여부. "Y"일 경우 투찰시 업체의 경쟁입찰참가자격등록증에 공고서상 물품분류가 제조물품으로 등록되어 있어야 투찰가능(Y/N) | MCP 요약 노출(`mnfctYn`) |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `asignBdgtAmt` | 배정예산금액 | 25 | 사업목적물을 달성하기 위하여 배정된 예산액 또는 설계금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기 |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부 “전자납부허용”,”불허’으로 표기 |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 물품분류번호(8자리) + 물품식별번호(앞2자리) [물품목록정보의 관리 및 이용에 관한 규정 제12조] | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctSpecNm` | 물품규격명 | 200 | 공고의 물품규격명 |  |
| `prdctQty` | 물품수량 | 25 | 공고의 물품수량 | MCP 요약 노출(`prdctQty`) |
| `prdctUnit` | 물품단위 | 30 | 공고의 물품단위 | MCP 요약 노출(`prdctUnit`) |
| `prdctUprc` | 물품단가 | 25 | 공고의 물품단가 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 공고의 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 공고의 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `dlvryCndtnNm` | 인도조건명 | 200 | 인도 받을 장소 |  |
| `purchsObjPrdctList` | 구매대상물품목록 | 4000 | 공고의 구매대상물품목록으로 [입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)],[입찰분류번호^세부품명번호(세부물품분류번호)^세부품명(세부물품분류명)] 제공 |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 1:공동이행, 2:분담이행, 3:공동+분담이행, 4:공동수급불허, 5:공동 or 분담, 6:주계약자관리방식으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급방식명 | 500 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 명임 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltApplDocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주계획순번(6) 로 구성됨 | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `infoBizYn` | 정보화사업여부 | 1 | 정보화사업여부 Y/N |  |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 (연계공고건는 제외) |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `VAT` | 부가가치세 | 25 | 부가가치세 |  |
| `indutyVAT` | 주공종부가가치세 | 25 | 주공종부가가치세 |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `rgnLmtBidLocplcJdgmBssCd` | 지역제한입찰소재지판단기준코드 | 1 | 지역제한입찰소재지판단기준코드 |  |
| `rgnLmtBidLocplcJdgmBssNm` | 지역제한입찰소재지판단기준명 | 25 | 지역제한입찰소재지판단기준명 |  |
| `techAbltEvlRt` | 기술능력평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 평가 비율 |  |
| `bidPrceEvlRt` | 입찰가격평가비율 | 25 | 협상에 의한 낙찰자 결정의 경우 기술능력 입찰가격 평가 비율 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |

### `getBidPblancListInfoThngBsisAmount02` — 입찰공고목록 정보에 대한 물품기초금액조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoThngBsisAmount02`
- 설명: 검색조건에 기초금액 등록일시, 입찰공고번호를 입력하여 입찰공고번호, 입찰공고명, 기초금액, 기초금액공개일시, 예비가격범위시작율, 평가기준금액, 난이도계수, 기타경비기준율 등 물품의 기초금액정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:입력일시 , 2.입찰공고번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 “2” 선택시 필수) |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분 “1” 선택시 필수) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분 “1” 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (24개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `bssamt` | 기초금액 | 21 | 예정가격 작성 과정에서 거래실례가격, 원가계산가격 등에 의하여 조사한 가격이나 설계가격에 대하여 계약담당공무원이 그 적정여부를 검토조정한 가격(기초금액)(원화,원) | MCP 요약 노출(`base_price_band`, 금액대만) |
| `bssamtOpenDt` | 기초금액공개일시 | 19 | 기초금액공개일시 “YYYY-MM-DD HH:MM:SS” |  |
| `rsrvtnPrceRngBgnRate` | 예비가격범위시작률 | 7 | 예비가격범위시작율(%) |  |
| `rsrvtnPrceRngEndRate` | 예비가격범위종료율 | 7 | 예비가격범위종료율(%) |  |
| `evlBssAmt` | 평가기준금액 | 21 | 적정성 평가를 위한 평가기준금액(원화,원) |  |
| `dfcltydgrCfcnt` | 난이도계수 | 5 | 적정성 평가를 위한 난이도계수 |  |
| `etcGnrlexpnsBssRate` | 기타경비기준율 | 8 | 기타경비기준율(%) |  |
| `gnrlMngcstBssRate` | 일반관리비기준율 | 8 | 일반관리비기준율(%) |  |
| `prftBssRate` | 이윤기준율 | 8 | 이윤기준율(%) |  |
| `lbrcstBssRate` | 노무비기준율 | 8 | 노무비기준율(%) |  |
| `industSftyHelthMngcst` | 산업안전보건관리비 | 17 | 산업안전보건관리비(원화,원) |  |
| `rtrfundNon` | 퇴직공제부금비 | 17 | 퇴직공제부금비(원화,원) |  |
| `envCnsrvcst` | 환경보전비 | 15 | 환경보전비(원화,원) |  |
| `scontrctPayprcePayGrntyFee` | 하도급대금지급보증수수료 | 21 | 하도급대금지급보증수수료(원화,원) |  |
| `mrfnHealthInsrprm` | 국민건강보험료 | 18 | 국민건강보험료(원화,원) |  |
| `npnInsrprm` | 국민연금보험료 | 18 | 국민연금보험료(원화,원) |  |
| `rmrk1` | 비고1 | 1000 | 기초금액 공개시 업체에게 전달할 메세지사항1 |  |
| `rmrk2` | 비고2 | 1000 | 기초금액 공개시 업체에게 전달할 메세지사항2 |  |
| `usefulAmt` | 가용금액 | 21 | 수요기관 예산에서 수수료를 제외한 금액(원화,원) |  |
| `inptDt` | 입력일시 | 19 | 공고를 저장한 일시 (YYYY-MM-DD HH24:MM:SS) | MCP 요약 노출(`inptDt`) |

### `getBidPblancListInfoServcBsisAmount02` — 입찰공고목록 정보에 대한 용역기초금액조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoServcBsisAmount02`
- 설명: 검색조건에 기초금액 등록일시, 입찰공고번호를 입력하여 입찰공고번호, 입찰공고명, 기초금액, 기초금액공개일시, 예비가격범위시작율, 평가기준금액, 난이도계수, 기타경비기준율 등의 용역의 기초금액정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분 “1” 선택시 필수) |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 “2” 선택시 필수) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:입력일시 , 2.입찰공고번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분 “1” 선택시 필수) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (26개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `bssamt` | 기초금액 | 21 | 예정가격 작성 과정에서 거래실례가격, 원가계산가격 등에 의하여 조사한 가격이나 설계가격에 대하여 계약담당공무원이 그 적정여부를 검토조정한 가격(기초금액)(원화,원) | MCP 요약 노출(`base_price_band`, 금액대만) |
| `bssamtOpenDt` | 기초금액공개일시 | 19 | 기초금액공개일시 “YYYY-MM-DD HH:MM:SS” |  |
| `rsrvtnPrceRngBgnRate` | 예비가격범위시작률 | 7 | 예비가격범위시작율(%) |  |
| `rsrvtnPrceRngEndRate` | 예비가격범위종료율 | 7 | 예비가격범위종료율(%) |  |
| `evlBssAmt` | 평가기준금액 | 21 | 적정성 평가를 위한 평가기준금액(원화,원) |  |
| `dfcltydgrCfcnt` | 난이도계수 | 5 | 적정성 평가를 위한 난이도계수 |  |
| `etcGnrlexpnsBssRate` | 기타경비기준율 | 8 | 기타경비기준율(%) |  |
| `gnrlMngcstBssRate` | 일반관리비기준율 | 8 | 일반관리비기준율(%) |  |
| `prftBssRate` | 이윤기준율 | 8 | 이윤기준율(%) |  |
| `lbrcstBssRate` | 노무비기준율 | 8 | 노무비기준율(%) |  |
| `sftyMngcst` | 산업안전보건관리비 | 17 | 산업안전보건관리비(원화,원) |  |
| `rtrfundNon` | 퇴직공제부금비 | 17 | 퇴직공제부금비(원화,원) |  |
| `envCnsrvcst` | 환경보전비 | 15 | 환경보전비(원화,원) |  |
| `scontrctPayprcePayGrntyFee` | 하도급대금지급보증수수료 | 21 | 하도급대금지급보증수수료(원화,원) |  |
| `mrfnHealthInsrprm` | 국민건강보험료 | 18 | 국민건강보험료(원화,원) |  |
| `npnInsrprm` | 국민연금보험료 | 18 | 국민연금보험료(원화,원) |  |
| `rmrk1` | 비고1 | 1000 | 기초금액 공개시 업체에게 전달할 메세지사항1 |  |
| `rmrk2` | 비고2 | 1000 | 기초금액 공개시 업체에게 전달할 메세지사항2 |  |
| `odsnLngtrmrcprInsrprm` | 노인장기요양보험료 | 18 | 노인장기요양보험료(원화,원) |  |
| `usefulAmt` | 가용금액 | 21 | 수요기관 예산에서 수수료를 제외한 금액(원화,원) |  |
| `inptDt` | 입력일시 | 19 | 공고를 저장한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`inptDt`) |
| `sftyChckMngcst` | 안전관리비 | 17 | 안전관리비 (원화,원) |  |

### `getBidPblancListInfoChgHstryThng02` — 입찰공고목록 정보에 대한 물품변경이력조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoChgHstryThng02`
- 설명: 검색조건에 변경일시, 입찰공고번호를 입력하여 변경된 입찰공고번호, 입찰공고차수, 입찰분류번호, 재입찰번호, 변경항목명, 변경전후값 등 물품 입찰공고변경 데이터 조회 ※ 변경이력 추출 대상 항목 PQ신청서접수일시, 물품분류제한여부, 제조여부, 입찰서개시일시, 입찰서마감일시, 개찰일시, 입찰자격등록일시, 공동수급협정서마감일시, PQ신청서접수방법명, 참가가능지역, 면허제한코드, 설명회실시일시, 입찰참가제한여부, 공고서, 규격서, 공고규격화일, 공동수급구성방식코드, 입찰계약방법코드, 공동수급구성방식,실적신청서접수일시, 공고명, 재입찰허용여부, 실적신청서접수방법코드,예가방법구분코드, 집행관코드, 추첨복수예가개수, 배정예산금액,총예가개수, 추정가격, 내역입찰여부, 지사투찰허용여부
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:변경일시 , 2.입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 변경일시시작 'YYYYMMDDHHMM' 조회구분이 1일 경우 필수 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자하는 입찰공고번호 조회구분이 2일 경우 필수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 변경일시종료 'YYYYMMDDHHMM' 조회구분이 1일 경우 필수 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (11개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 30 | 입찰업무를 구분하는 명으로 물품, 용역, 공사, 외자로 구분함 | MCP 요약 노출(`procurement_type`) |
| `chgDataDivNm` | 변경데이터구분명 | 30 | "입찰공고"로 표기됨 |  |
| `chgDt` | 변경일시 | 19 | 입찰공고 내역이 변경된 일시 | MCP 요약 노출(`chgDt`) |
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `rbidNo` | 재입찰번호 | 11 | 재입찰번호 | MCP 요약 노출(`rbidNo`) |
| `chgItemNm` | 변경항목명 | 200 | 입찰공고 내역이 변경된 항목의 명으로 대상항목은 PQ신청서접수일시, 물품분류제한여부, 제조여부, 입찰서개시일시, 입찰서마감일시, 개찰일시, 입찰자격등록일시, 공동수급협정서마감일시, PQ신청서접수방법명, 참가가능지역, 면허제한코드, 설명회실시일시, 입찰참가제한여부, 공고서, 규격서, 공고규격화일, 공동수급구성방식코드, 입찰계약방법코드, 공동수급구성방식,실적신청서접수일시, 공고명, 재입찰허용여부, 실적신청서접수방법코드,예가방법구분코드, 집행관코드, 추첨복수예가개수, 배정예산금액,총예가개수, 추정가격, 내역입찰여부, 지사투찰허용여부 |  |
| `bfchgVal` | 변경전값 | 2000 | 변경항목명에 해당하는 변경전 값 예) 변경항목명이 입찰서개시일시일 경우 변경전값이 2015-05-04 09:00 |  |
| `afchgVal` | 변경후값 | 2000 | 변경항목명에 해당하는 변경후값 예) 변경항목명이 입찰서개시일시일 경우 변경후값이 2015-05-04 13:00 |  |
| `lcnsLmtCdRgstList` | 면허제한코드등록목록 | 4000 | 입찰공고 면허제한코드 등록목록 |  |

### `getBidPblancListInfoChgHstryCnstwk02` — 입찰공고목록 정보에 대한 공사변경이력조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoChgHstryCnstwk02`
- 설명: 검색조건에 변경일시, 입찰공고번호를 입력하여 변경된 입찰공고번호, 입찰공고차수, 입찰분류번호, 재입찰번호, 변경항목명, 변경전후값 등 공사 입찰공고변경 데이터 조회 ※ 변경이력 추출 대상 항목 PQ신청서접수일시, 물품분류제한여부, 제조여부, 입찰서개시일시, 입찰서마감일시, 개찰일시, 입찰자격등록일시, 공동수급협정서마감일시, PQ신청서접수방법명, 참가가능지역, 면허제한코드, 설명회실시일시, 입찰참가제한여부, 공고서, 규격서, 공고규격화일, 공동수급구성방식코드, 입찰계약방법코드, 공동수급구성방식,실적신청서접수일시, 공고명, 재입찰허용여부, 실적신청서접수방법코드,예가방법구분코드, 집행관코드, 추첨복수예가개수, 배정예산금액,총예가개수, 추정가격, 내역입찰여부, 지사투찰허용여부
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:변경일시 , 2.입찰공고번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자하는 입찰공고번호 조회구분이 2일 경우 필수 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 변경일시시작 'YYYYMMDDHHMM' 조회구분이 1일 경우 필수 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 변경일시종료 'YYYYMMDDHHMM' 조회구분이 1일 경우 필수 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (13개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 30 | 입찰업무를 구분하는 명으로 물품, 용역, 공사, 외자로 구분함 | MCP 요약 노출(`procurement_type`) |
| `chgDataDivNm` | 변경데이터구분명 | 30 | "입찰공고"로 표기됨 |  |
| `chgDt` | 변경일시 | 19 | 입찰공고 내역이 변경된 일시 | MCP 요약 노출(`chgDt`) |
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `rbidNo` | 재입찰번호 | 11 | 재입찰번호 | MCP 요약 노출(`rbidNo`) |
| `chgItemNm` | 변경항목명 | 200 | 입찰공고 내역이 변경된 항목의 명으로 대상항목은 PQ신청서접수일시, 물품분류제한여부, 제조여부, 입찰서개시일시, 입찰서마감일시, 개찰일시, 입찰자격등록일시, 공동수급협정서마감일시, PQ신청서접수방법명, 참가가능지역, 면허제한코드, 설명회실시일시, 입찰참가제한여부, 공고서, 규격서, 공고규격화일, 공동수급구성방식코드, 입찰계약방법코드, 공동수급구성방식,실적신청서접수일시, 공고명, 재입찰허용여부, 실적신청서접수방법코드,예가방법구분코드, 집행관코드, 추첨복수예가개수, 배정예산금액,총예가개수, 추정가격, 내역입찰여부, 지사투찰허용여부 |  |
| `bfchgVal` | 변경전값 | 2000 | 변경항목명에 해당하는 변경전 값 예) 변경항목명이 입찰서마감일시일 경우 변경전값이 '201605061000 |  |
| `afchgVal` | 변경후값 | 2000 | 변경항목명에 해당하는 변경후 값 예) 변경항목명이 입찰서마감일시일 경우 변경후값이 201605091000 |  |
| `lcnsLmtCdRgstList` | 면허제한코드변경후목록 | 4000 | 입찰공고 면허제한코드 변경후 목록 |  |
| `sucsfbidMthdCd` | 낙찰방법코드 |  | 낙찰방법명에 대한 코드 |  |
| `sucsfbidMthdNm` | 낙찰방법명 |  | 낙찰자를 결정하는 방법 |  |

### `getBidPblancListInfoChgHstryServc02` — 입찰공고목록 정보에 대한 용역변경이력조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoChgHstryServc02`
- 설명: 검색조건에 변경일시, 입찰공고번호를 입력하여 변경된 입찰공고번호, 입찰공고차수, 입찰분류번호, 재입찰번호, 변경항목명, 변경전후값 등 용역 입찰공고변경 데이터 조회 ※ 변경이력 추출 대상 항목 PQ신청서접수일시, 물품분류제한여부, 제조여부, 입찰서개시일시, 입찰서마감일시, 개찰일시, 입찰자격등록일시, 공동수급협정서마감일시, PQ신청서접수방법명, 참가가능지역, 면허제한코드, 설명회실시일시, 입찰참가제한여부, 공고서, 규격서, 공고규격화일, 공동수급구성방식코드, 입찰계약방법코드, 공동수급구성방식,실적신청서접수일시, 공고명, 재입찰허용여부, 실적신청서접수방법코드,예가방법구분코드, 집행관코드, 추첨복수예가개수, 배정예산금액,총예가개수, 추정가격, 내역입찰여부, 지사투찰허용여부
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 변경일시종료 'YYYYMMDDHHMM' 조회구분이 1일 경우 필수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:변경일시 , 2.입찰공고번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자하는 입찰공고번호 조회구분이 2일 경우 필수 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 변경일시시작 'YYYYMMDDHHMM' 조회구분이 1일 경우 필수 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (11개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bsnsDivNm` | 업무구분명 | 30 | 입찰업무를 구분하는 명으로 물품, 용역, 공사, 외자로 구분함 | MCP 요약 노출(`procurement_type`) |
| `chgDataDivNm` | 변경데이터구분명 | 30 | "입찰공고"로 표기됨 |  |
| `chgDt` | 변경일시 | 19 | 입찰공고 내역이 변경된 일시 | MCP 요약 노출(`chgDt`) |
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `rbidNo` | 재입찰번호 | 11 | 재입찰번호 | MCP 요약 노출(`rbidNo`) |
| `chgItemNm` | 변경항목명 | 200 | 입찰공고 내역이 변경된 항목의 명으로 대상항목은 PQ신청서접수일시, 물품분류제한여부, 제조여부, 입찰서개시일시, 입찰서마감일시, 개찰일시, 입찰자격등록일시, 공동수급협정서마감일시, PQ신청서접수방법명, 참가가능지역, 면허제한코드, 설명회실시일시, 입찰참가제한여부, 공고서, 규격서, 공고규격화일, 공동수급구성방식코드, 입찰계약방법코드, 공동수급구성방식,실적신청서접수일시, 공고명, 재입찰허용여부, 실적신청서접수방법코드,예가방법구분코드, 집행관코드, 추첨복수예가개수, 배정예산금액,총예가개수, 추정가격, 내역입찰여부, 지사투찰허용여부 |  |
| `bfchgVal` | 변경전값 | 2000 | 변경항목명에 해당하는 변경전 값 예) 변경항목명이 입찰서마감일시일 경우 변경전값이 '201605061000 |  |
| `afchgVal` | 변경후값 | 2000 | 변경항목명에 해당하는 변경후 값 예) 변경항목명이 입찰서마감일시일 경우 변경후값이 201605091000 |  |
| `lcnsLmtCdRgstList` | 면허제한코드변경후목록 | 4000 | 입찰공고 면허제한코드 변경후 목록 |  |

### `getBidPblancListInfoLicenseLimit02` — 입찰공고목록 정보에 대한 면허제한정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoLicenseLimit02`
- 설명: 검색조건에 등록일시범위(통합입찰공고)와 입찰공고번호를 입력하여 입찰공고번호, 입찰공고차수, 제한그룹번호, 제한순번, 면허제한명, 허용업종목록, 등록일시를 포함한 면허제한정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 '2'인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고차수 (조회구분이 2인 경우 필수) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (9개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `lmtGrpNo` | 제한그룹번호 | 3 | 제한면허의 제한그룹번호 |  |
| `lmtSno` | 제한순번 | 6 | 제한면허의 제한순번 |  |
| `lcnsLmtNm` | 면허제한명 | 200 | 면허제한코드/면허제한명 | MCP 요약 노출(`lcnsLmtNm`) |
| `permsnIndstrytyList` | 허용업종목록 | 4000 | 공고의 제한되는 면허에서 허용되는 업종 전체 목록 [허용업종명1/허용업종코드1],[허용업종명2/허용업종코드2] |  |
| `rgstDt` | 등록일시 | 19 | 등록일시(통합입찰공고의 등록일시) | MCP 요약 노출(`rgstDt`) |
| `bsnsDivNm` | 업무구분명 | 30 | 입찰업무를 구분하는 명으로 물품, 용역, 공사, 외자로 구분함 | MCP 요약 노출(`procurement_type`) |
| `indstrytyMfrcFldList` | 주력업종분야목록 | 4000 | 면허제한 업종의 주력분야 목록.[주력분야제한그룹순번^주력업종명1^주력업종명2^주력업종명3],[주력분야제한그룹순번^주력업종명1^주력업종명3]. 나라장터 화면에서 '와'는 '^'로 구분하여 표기하고 '또는'은 대괄호[]로 구분 |  |

### `getBidPblancListInfoPrtcptPsblRgn02` — 입찰공고목록 정보에 대한 참가가능지역정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoPrtcptPsblRgn02`
- 설명: 검색조건에 등록일시범위(통합입찰공고)와 입찰공고번호를 입력하여 입찰공고번호, 입찰공고차수, 제한그룹번호, 참가가능지역명, 등록일시 등 참가가능지역정보조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 '2'인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고차수 (조회구분이 2인 경우 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `lmtSno` | 제한순번 | 6 | 참가가능지역의 제한순번 |  |
| `prtcptPsblRgnNm` | 참가가능지역명 | 100 | 참가가능지역의 명 | MCP 요약 노출(`prtcptPsblRgnNm`) |
| `rgstDt` | 등록일시 | 19 | 등록일시(통합입찰공고의 등록일시) | MCP 요약 노출(`rgstDt`) |
| `bsnsDivNm` | 업무구분명 | 30 | 입찰업무를 구분하는 명으로 물품, 용역, 공사, 외자로 구분함 | MCP 요약 노출(`procurement_type`) |

### `getBidPblancListInfoThngPurchsObjPrdct02` — 입찰공고목록 정보에 대한 물품 구매대상물품조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoThngPurchsObjPrdct02`
- 설명: 검색조건에 등록일시범위(통합입찰공고)와 입찰공고번호를 입력하여 입찰공고번호, 입찰공고차수, 입찰분류번호, 물품순번, 수요기관코드, 수요기관명, 물품분류번호, 품명, 세부품명번호, 세부품명, 수량, 단위, 단가, 납품기한일시, 납품일수, 납품장소, 인도조건명 등 물품 구매대상물품 정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 공고게시일시 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 공고게시일시 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시(입찰공고) , 2.입찰공고번호 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 2인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고번호 (조회구분이 2인 경우 필수) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (19개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 입찰공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `prdctSno` | 물품순번 | 6 | 입찰공고의 물품순번 |  |
| `dminsttCd` | 수요기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 품명에 대한 분류번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctSpecNm` | 물품규격명 | 200 | 물품의 규격명 |  |
| `qty` | 수량 | 18 | 물품의 수량 |  |
| `unit` | 단위 | 30 | 물품의 단위 | MCP 요약 노출(`unit`) |
| `uprc` | 단가 | 18 | 물품의 단가(원화, 원) |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 물품의 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 물품의 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `dlvrPlce` | 납품장소 | 256 | 물품의 납품장소 |  |
| `dlvryCndtnNm` | 인도조건명 | 100 | 물품의 인도조건명 |  |
| `ntceNticeDt` | 공고게시일시 | 19 | 공고게시일시 “YYYY-MM-DD HH:MM:SS” |  |

### `getBidPblancListInfoServcPurchsObjPrdct02` — 입찰공고목록 정보에 대한 용역 구매대상물품조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoServcPurchsObjPrdct02`
- 설명: 검색조건에 등록일시범위(통합입찰공고)와 입찰공고번호를 입력하여 입찰공고번호, 입찰공고차수, 입찰분류번호, 물품순번, 수요기관코드, 수요기관명, 물품분류번호, 품명, 세부품명번호, 세부품명, 수량, 단위, 단가, 납품기한일시, 납품일수, 납품장소, 인도조건명 등 용역 구매대상물품 정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 공고게시일시 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고번호 (조회구분이 2인 경우 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 2인 경우 필수) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시(입찰공고) , 2.입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 공고게시일시 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (19개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 입찰공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `prdctSno` | 물품순번 | 6 | 입찰공고의 물품순번 |  |
| `dminsttCd` | 수요기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctClsfcNoNm` | 품명 | 200 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 품명에 대한 분류번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `prdctSpecNm` | 물품규격명 | 200 | 물품의 규격명 |  |
| `qty` | 수량 | 18 | 물품의 수량 |  |
| `unit` | 단위 | 30 | 물품의 단위 | MCP 요약 노출(`unit`) |
| `uprc` | 단가 | 18 | 물품의 단가 |  |
| `dlvrTmlmtDt` | 납품기한일시 | 19 | 물품의 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `dlvrDaynum` | 납품일수 | 5 | 물품의 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `dlvrPlce` | 납품장소 | 256 | 물품의 납품장소 |  |
| `dlvryCndtnNm` | 인도조건명 | 100 | 물품의 인도조건명 |  |
| `ntceNticeDt` | 공고게시일시 | 19 | 공고게시일시 “YYYY-MM-DD HH:MM:SS” |  |

### `getBidPblancListInfoFrgcptPurchsObjPrdct02` — 입찰공고목록 정보에 대한 외자 구매대상물품조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoFrgcptPurchsObjPrdct02`
- 설명: 검색조건에 등록일시범위(통합입찰공고)와 입찰공고번호를 입력하여 입찰공고번호, 입찰공고차수, 입찰분류번호, 물품순번, 수요기관코드, 수요기관명, HSK번호, 세부품명번호, 세부품명, 수량, 단위, 배정금액, 배정금액통화 등 외자 구매대상물품 정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 공고게시일시 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 2인 경우 필수) |
| `pageNo` | 페이지 수 | 필수 | 4 | 페이지 번호 |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고번호 (조회구분이 2인 경우 필수) |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 공고게시일시 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시(입찰공고) , 2.입찰공고번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (22개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `bidClsfcNo` | 입찰분류번호 | 5 | 입찰공고의 입찰분류번호 | MCP 요약 노출(`bidClsfcNo`) |
| `prdctSno` | 물품순번 | 6 | 입찰공고의 물품순번 |  |
| `dminsttCd` | 수요기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `hskNo` | HSK번호 | 10 | 물품에 대한 HSK번호 |  |
| `dtilPrdctClsfcNo` | 세부품명번호 | 10 | 품명에 대한 분류번호로서 10자리로 표시 | MCP 요약 노출(`dtilPrdctClsfcNo`) |
| `dtilPrdctClsfcNoNm` | 세부품명 | 200 | 세부품명번호 10자리에 대한 한글명 | MCP 요약 노출(`dtilPrdctClsfcNoNm`) |
| `qty` | 수량 | 18 | 물품의 수량 |  |
| `unit` | 단위 | 30 | 물품의 단위 | MCP 요약 노출(`unit`) |
| `asignAmt` | 배정금액 | 18 | 물품의 배정금액 |  |
| `asignAmtCrncy` | 배정금액통화 | 3 | 배정금액의 통화 |  |
| `ntceNticeDt` | 공고게시일시 | 19 | 공고게시일시 “YYYY-MM-DD HH:MM:SS” |  |
| `prdctClsfcNo` | 물품분류번호 |  | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `dlvrDaynum` | 납품일수 |  | 물품의 납품일수 | MCP 요약 노출(`dlvrDaynum`) |
| `uprc` | 단가 |  | 물품의 단가 |  |
| `dlvrPlce` | 납품장소 |  | 물품의 납품장소 |  |
| `dlvrTmlmtDt` | 납품기한일시 |  | 물품의 납품기한일시 “YYYY-MM-DD HH:MM:SS” |  |
| `prdctSpecNm` | 물품규격명 |  | 물품의 규격명 |  |
| `dlvryCndtnNm` | 인도조건명 |  | 물품의 인도조건명 |  |
| `prdctClsfcNoNm` | 품명 |  | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |

### `getBidPblancListInfoEorderAtchFileInfo02` — 입찰공고목록 정보에 대한 e발주 첨부파일정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoEorderAtchFileInfo02`
- 설명: 검색조건에 등록일시범위(통합입찰공고)와 입찰공고번호를 입력하여 입찰공고번호, 입찰공고차수, 첨부순번, e발주문서구분명, e발주첨부파일명, e발주첨부파일URL 정보 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 |
| `inqryBgnDt` | 조회시작일시(등록일시시작) | 선택 | 12 | 검색하고자하는 등록일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 '1' 선택시 필수) |
| `inqryEndDt` | 조회종료일시(등록일시끝) | 선택 | 12 | 검색하고자하는 등록일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 '1' 선택시 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '2' 선택시 필수) |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `atchSno` | 첨부순번 | 7 | 공고의 e발주 첨부파일 순번 |  |
| `eorderDocDivNm` | e발주문서구분명 | 50 | 공고의 e발주 첨부파일 문서구분 | MCP 요약 노출(`eorderDocDivNm`) |
| `eorderAtchFileNm` | e발주첨부파일명 | 200 | 공고의 e발주 첨부 파일명 |  |
| `eorderAtchFileUrl` | e발주첨부파일URL | 800 | 공고의 e발주 첨부파일 URL |  |

### `getBidPblancListInfoEtc02` — 입찰공고목록 정보에 대한 기타공고조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoEtc02`
- 설명: 검색조건에 등록일시, 입찰공고번호를 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 기타공고정보를 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 등록일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 '1' 선택시 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '2' 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 등록일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 '1' 선택시 필수) |

**응답항목** (39개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 공고기관의 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 일반, 변경, 취소, 재입찰, 연기, 긴급, 갱신, 긴급갱신 구분 |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttNm` | 수요기관명 | 400 | 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반•지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰허용 여부(Y/N) |  |
| `presmptPrce` | 추정가격 | 25 | 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntObjYn` | 입찰보증금납부대상여부 | 30 | 입찰보증금을 납부대상 여부(Y/N) |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) |  |
| `cmmnSpldmdYn` | 공동수급여부 | 1 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식으로 여부(Y/N) |  |
| `bidQlfctRgstCntnts` | 입찰참가자격내용 | 4000 | 공고의 투찰 참가자격 내용 |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법 |  |
| `rmrkCntnts` | 비고내용 | 4000 | 공고서의 비고 내용 |  |
| `bidPrtcptFeePaymntYn` | 입찰보증금납부대상여부 |  | 입찰보증금을 납부대상 여부(Y/N) |  |

### `getBidPblancListInfoEtcPPSSrch02` — 나라장터검색조건에 의한 입찰공고 기타조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoEtcPPSSrch02`
- 설명: 검색조건에 공고게시일시, 개찰일시 범위, 공고기관, 수요기관, 참조번호 등을 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 공사부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자 하는 조회시작일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `bidNtceNm` | 입찰공고명 | 선택 | 1000 | 검색하고자하는 공고명 ※ 공고명 일부 입력시에도 조회 가능 |
| `ntceInsttCd` | 공고기관코드 | 선택 | 7 | 검색하고자하는 공고기관코드 |
| `ntceInsttNm` | 공고기관명 | 선택 | 400 | 검색하고자하는 공고기관명 ※ 공고기관명 일부 입력시에도 조회 가능 |
| `dminsttNm` | 수요기관명 | 선택 | 400 | 검색하고자하는 수요기관명 ※ 수요기관명 일부 입력시에도 조회 가능 |
| `refNo` | 참조번호 | 선택 | 105 | 검색하고자하는 참조번호 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자 하는 조회종료일시 "YYYYMMDDHHMM" 조회구분이 '1'인 경우 공고게시일시 필수, '2'인 경우 개찰일시 필수 |
| `bidClseExcpYn` | 입찰마감제외여부 | 선택 | 1 | 검색하고자하는 입찰마감제외여부 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시, 2:개찰일시 |

**응답항목** (39개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 공고기관의 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 일반, 변경, 취소, 재입찰, 연기, 긴급, 갱신, 긴급갱신 구분 |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttNm` | 수요기관명 | 400 | 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간 |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반•지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰허용 여부(Y/N) |  |
| `presmptPrce` | 추정가격 | 25 | 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntObjYn` | 입찰보증금납부대상여부 | 30 | 입찰보증금을 납부대상 여부(Y/N) |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) |  |
| `cmmnSpldmdYn` | 공동수급여부 | 1 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식으로 여부(Y/N) |  |
| `bidQlfctRgstCntnts` | 입찰참가자격내용 | 4000 | 공고의 투찰 참가자격 내용 |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `rmrkCntnts` | 비고내용 | 4000 | 공고서의 비고 내용 |  |
| `bidPrtcptFeePaymntYn` | 입찰보증금납부대상여부 |  | 입찰보증금을 납부대상 여부(Y/N) |  |

### `getBidPblancListPPIFnlRfpIssAtchFileInfo02` — 입찰공고목록 정보에 대한 혁신장터 최종제안요청서 교부 첨부파일정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListPPIFnlRfpIssAtchFileInfo02`
- 설명: 낙찰자결정방법이 [경쟁적 대화에 의한 낙찰자 선정 낙찰방법] 일경우 검색조건에 등록일시, 입찰공고번호, 교부일시를 입력하여 혁신장터에서 교부된 최종제안요청서 첨부파일정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 실응답 미확인 (조회 결과 0건) (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1: 공고게시일시 , 2:교부일시, 3: 입찰공고번호 |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 등록일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 1,2인 경우 필수이며 범위는 최대 12개월로 제한 ) *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 등록일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 1,2인 경우 필수이며 범위는 최대 12개월로 제한 ) *입력값이 없을 경우 현재일로 부터 하루기준 조회 시 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '3' 선택시 필수) |

**응답항목** (8개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `issDt` | 교부일시 | 19 | 혁신장터 제안서 교부일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bsnsDivNm` | 업무구분명 | 30 | 입찰업무를 구분하는 명으로 물품, 용역, 공사, 외자로 구분함 | MCP 요약 노출(`procurement_type`) |
| `atchSno` | 첨부순번 | 7 | 공고의 최종 제안요청서 교부 첨부파일 순번 |  |
| `atchDocDivNm` | 첨부문서구분명 | 50 | 공고의 최종 제안요청서 교부 첨부파일 문서구분 | MCP 요약 노출(`atchDocDivNm`) |
| `atchFileNm` | 첨부파일명 | 200 | 공고의 최종 제안요청서 교부 첨부 파일명 |  |
| `atchFileUrl` | 첨부파일URL | 800 | 공고의 최종 제안요청서 교부 첨부파일 URL |  |

### `getBidPblancListEvaluationIndstrytyMfrcInfo02` — 입찰공고목록 정보에 대한 평가대상 주력분야 조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListEvaluationIndstrytyMfrcInfo02`
- 설명: 검색조건에 등록일시와 입찰공고번호를 입력하여 입찰 평가대상주력분야의 건산법적용여부, 건설업역상호진출가능여부, 건설업역구분코드, 낙찰자선정적용기준코드, 공종유형명, 공사대상업종명, 업종주력분야명, 추정금액, 추정가격, 부가가치세, 평가비율을 조회
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1: 공고게시일시 , 2: 입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 등록일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 ) *입력값이 없을 경우 현재일로 부터 하루기준 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 등록일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 1인 경우 필수이며 범위는 최대 12개월로 제한 ) *입력값이 없을 경우 현재일로 부터 하루기준 조회 시 필수 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '2' 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |

**응답항목** (27개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `pageNo` | 페이지 번호 | 4 | 페이지 번호 |  |
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고를 관리하기 위한 번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 | MCP 요약 노출(`bidNtceNo`) |
| `resultCode` | 결과코드 | 2 | 결과코드 |  |
| `resultMsg` | 결과메세지 | 50 | 결과메세지 |  |
| `totalCount` | 전체 결과 수 | 4 | 전체 결과 수 |  |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `CiblAplYn` | 건산법적용여부 | 1 | 건설산업기본법 적용 대상인지에 대한 여부 |  |
| `CnstrtWkaraMtltyAdvcPsblYn` | 건설업역상호진출가능여부 | 1 | 건설업역(종합공사,전문공사)에 상호 진출 가능한지에 대한 여부 |  |
| `CnstrtWkrarDivCd` | 건설업역구분코드 | 9 | 건설 업종의 영역을 구분하는 코드 |  |
| `BidwinrSlctnBssCd` | 낙찰자선정적용기준코드 | 9 | 낙찰자선정적용기준코드 |  |
| `CnsttyTyNm` | 공종유형명 | 30 | 공종의 유형명 |  |
| `tmpNm` | 공사대상업종명 | 4000 | 공사대상업종명 |  |
| `IndstrytyMfrcFldNm` | 업종주력분야명 | 4000 | 업종에 대하여 주력하고 있는 분야의 명칭 |  |
| `PresmptAmt` | 추정금액 | 22 | 추정금액 |  |
| `presmptPrce` | 추정가격 | 22 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `VAT` | 부가가치세 | 22 | 부가가치세 |  |
| `EvlRt` | 평가비율 | 6 | 평가비율 |  |
| `numOfRows` | 한 페이지 결과 수 | 4 | 한 페이지 결과 수 |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `ciblAplYn` | 건산법적용여부 | 1 | 건설산업기본법 적용 대상인지에 대한 여부 |  |
| `cnstrtWkaraMtltyAdvcPsblYn` | 건설업역상호진출가능여부 | 1 | 건설업역(종합공사,전문공사)에 상호 진출 가능한지에 대한 여부 |  |
| `cnstrtWkrarDivCd` | 건설업역구분코드 | 9 | 건설 업종의 영역을 구분하는 코드 건060001 : 종합공사 건060002 : 전문공사 건060003 : 유지보수공사 건060004 : 기타 |  |
| `bidwinrSlctnBssCd` | 낙찰자선정적용기준코드 | 9 | 낙찰자선정적용기준코드 계040000 : 해당없음 계040001 : 국가계약법 계040002 : 지방계약법 계040003 : 자체기준 |  |
| `cnsttyTyNm` | 공종유형명 | 30 | 공종의 유형명 |  |
| `indstrytyMfrcFldNm` | 업종주력분야명 | 4000 | 업종에 대하여 주력하고 있는 분야의 명칭 |  |
| `presmptAmt` | 추정금액 | 22 | 추정금액 |  |
| `evlRt` | 평가비율 | 6 | 평가비율 |  |

### `getBidPblancJntcontrctDutyRgnListInfo02` — 입찰공고목록 정보에 대한 공동도급의무지역 정보조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancJntcontrctDutyRgnListInfo02`
- 설명: 검색조건에 공고게시일시와 입찰공고번호, 입찰공고차수를 통해 공동도급의무지역의 입찰공고번호, 입찰공고차수, 공동도급의무지역명, 지역의무 공동도급비율 등 조회(지역의무공동도급여부 값이 'Y’인 공고정보) *입찰공고목록 정보에 대한 공사/용역 조회 응답메시지[공동도급의무지역명1~3], 지역의무공동도급비율을 오퍼레이션으로 분리
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: Added in the 02 service version; request parameters captured from data.go.kr 활용신청 현황 on 2026-11-09; not covered by reference document v1.3, so response fields are missing.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 선택 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 선택 | 4 | 페이지 번호 |
| `ServiceKey` | ServiceKey | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:공고게시일시 , 2.입찰공고번호 |
| `inqryBgnDt` | 조회시작일시 | 선택 | 12 | 검색하고자하는 조회시작일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 1달 조회 |
| `inqryEndDt` | 조회종료일시 | 선택 | 12 | 검색하고자하는 조회종료일시 "YYYYMMDDHHMM" (조회구분이 1인 경우 필수) *최대 1달 조회 |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분이 '2'인 경우 필수) |
| `bidNtceOrd` | 입찰공고차수 | 선택 | 3 | 검색하고자 하는 입찰공고차수 (조회구분이 2인 경우 필수) |

**응답항목** (6개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `ntceNticeDt` | 공고게시일시 | 20 | 공고의게시일시 “YYYY-MM-DD HH:MM:SS” |  |
| `sno` | 순번 | 6 | 공동도급 의무 지역의 순번 |  |
| `rgnDutyJntcontrctRt` | 지역의무공동도급비율 | 19 | 지역의무공동동급시 3개지역의 공동도급합산 하한 비율(%) | MCP 요약 노출(`rgnDutyJntcontrctRt`) |
| `JntcontrctDutyRgnNm` | 공동도급의무지역명 | 200 | 공동도급 의무 지역의 지역명 | MCP 요약 노출(`JntcontrctDutyRgnNm`) |

### `getBidPblancListInfoCnstwk02` — 입찰공고목록 정보에 대한 공사조회

- 호출 주소: `https://apis.data.go.kr/1230000/ad/BidPublicInfoService02/getBidPblancListInfoCnstwk02`
- 설명: 검색조건에 등록일시, 입찰공고번호, 변경일시를 입력하여 나라장터의 입찰공고번호, 공고명, 발주기관, 수요기관, 계약체결방법명 등 공사부분의 입찰공고정보를 조회함
- 조회기간 제한: `inqryBgnDt`~`inqryEndDt` 최대 7일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: data.g2b.go.kr 상세 화면에서 추출한 요청변수 schema. status=mvp-ready는 날짜범위/조회구분 기반 샘플 호출 검증 대상이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 1:등록일시 , 2.입찰공고번호 , 3.변경일시 |
| `inqryBgnDt` | 조회시작일시(등록일시시작) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회시작일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `bidNtceNo` | 입찰공고번호 | 선택 | 40 | 검색하고자 하는 입찰공고번호 (조회구분 '2' 선택시 필수) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `inqryEndDt` | 조회종료일시(등록일시끝) | 선택 | 12 | 검색하고자하는 등록일시 또는 변경일시 조회종료일시 "YYYYMMDDHHMM" (조회구분 '1', '3' 선택시 필수) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정 |

**응답항목** (143개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `bidNtceNo` | 입찰공고번호 | 40 | 입찰공고 관리번입찰공고 관리번호이며 조달청나라장터 공고건의 형식은 년도(4)+월(2)+순번(5)이며 자체전자조달시스템 보유기관은 각 기관별 형식 별도 사용 *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 -단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bidNtceNo`) |
| `bidNtceOrd` | 입찰공고차수 | 3 | 입찰공고차수는 해당 입찰공고에 대한 재공고 및 재입찰 등이 발생되었을 경우 증가되는 수 | MCP 요약 노출(`bidNtceOrd`) |
| `reNtceYn` | 재공고여부 | 1 | 본 입찰공고의 재공고 여부(Y/N) |  |
| `rgstTyNm` | 등록유형명 | 100 | 입찰공고가 "조달청 또는 나라장터 자체 공고건","'나라장터 기타 공고건" |  |
| `ntceKindNm` | 공고종류명 | 100 | 공고의 공고상태명으로 등록공고, 변경공고, 취소공고, 재공고 구분 |  |
| `intrbidYn` | 국제입찰여부 | 1 | 국제입찰대상인지의 여부를 나타내며 국제입찰 대상은 내외국인 또는 외국인을 대상으로 하여 물품, 공사 및 용역을 조달하기 위하여 행하는 입찰을 말하며 수의계약을 포함한다. 국가계약법 제4조에 의해 추정가격이 고시금액(국제입찰 적용 대상 기준금액으로 기획재정부장관 및 행정자치부장관이 매 2년마다 고시한 금액을 말하며 WTO 또는 양자간(FTA) 정부조달협정에 따르면 국제입찰 대상 기준 금액이 SDR(Special Drawing Rights:특별인출권) 통화단위로 되어 있어 주무부 장관이 이를 2년마다 원화로 환산하여 고시) 이상일 경우 국제입찰대상이 됨(Y/N) |  |
| `bidNtceDt` | 입찰공고일시 | 19 | 입찰공고서를 공고한 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`notice_date`) |
| `refNo` | 참조번호 | 105 | 조달청 입찰공고의 경우 참조공고번호는 자체 전자조달시스템에서 관리하는 공고번호를 의미하며 자체전자조달시스템의 경우 참조공고번호는 나라장터(G2B) 입찰공고번호를 의미함 |  |
| `bidNtceNm` | 입찰공고명 | 1000 | 공사명 또는 사업명이라고도 하며 입찰공고 내용을 요약한 이름 | MCP 요약 노출(`title`) |
| `ntceInsttCd` | 공고기관코드 | 7 | 공고를 하는 기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 공고기관 코드가 표기됨 |  |
| `ntceInsttNm` | 공고기관명 | 400 | 수요기관의 의뢰를 받아 공고하는 기관의 명 | MCP 요약 노출(`notice_org`) |
| `dminsttCd` | 수요기관코드 | 7 | 실제 수요기관의 코드로 행자부코드(행정자치부에서 부여한 기관코드)가 있는 경우 행자부코드가 행자부코드가 없는 경우 조달청에서 부여한 수요기관 코드가 표기됨 연계 데이터의 경우에서 부여한 발주기관코드(orntCode)가 표기됨 | MCP 요약 노출(`dminsttCd`) |
| `dminsttNm` | 수요기관명 | 400 | 중앙조달인 경우 조달사업에 관한 법률 제2조(정의)에 따라 수요물자의 구매 공급 또는 시설공사 계약의 체결을 조달청장에게 요청할 수 있도록 조달청장이 인정하여 등록한 기관 또는 자체전자조달시스템을 이용하는 기관인 경우 계약을 의뢰한 기관의 명으로 공고기관과 수요기관이 동일할 수 있음 | MCP 요약 노출(`demand_org`) |
| `bidMethdNm` | 입찰방식명 | 500 | 공고의 입찰방식명 직찰 전자입찰,전자입찰/직찰,전자/직찰/우편/상시,직찰/우편/상시,우편/상시,전자시담,복수견적(역경매),직찰/우편,전자시담(다자간) |  |
| `cntrctCnclsMthdNm` | 계약체결방법명 | 500 | 계약체결의 방법을 구분하는 명 *일반경쟁계약은 계약 대상 물품의 규격 및 시방서와 계약조건 등을 널리 공고하여 일정한 자격을 가진 불특정 다수인의 입찰희망자를 모두 경쟁 입찰하는 계약방법 *제한경쟁계약은 일반·지명경쟁계약제도의 단점을 보완하기 위해 실적제한, 기술보유제한, 특정물품제한, 지역제한 등을 두는 계약방법 *지명경쟁계약은 계약상대자의 신용과 실적 등에 있어 적당하다고 인정하는 특정 다수의 경쟁 참가자를 지명하여 계약 상대방을 결정하는 계약방법 *수의계약은 계약상대자를 결정함에 있어 경쟁방법에 의하지 않고 특정인을 선정하여 계약하는 계약방법 | MCP 요약 노출(`contract_method`) |
| `ntceInsttOfclNm` | 공고기관담당자명 | 35 | 공고기관의 공고를 담당하는 담당자의 명 | 민감: 담당자 |
| `ntceInsttOfclTelNo` | 공고기관담당자전화번호 | 25 | 공고기관의 공고를 담당하는 담당자의 전화번호 | 민감: 전화/팩스/담당자 |
| `ntceInsttOfclEmailAdrs` | 공고기관담당자이메일주소 | 100 | 공고기관의 공고를 담당하는 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `exctvNm` | 집행관명 | 35 | 공고의 집행관명 |  |
| `bidQlfctRgstDt` | 입찰참가자격등록마감일시 | 19 | 입찰참가등록이란 입찰사무를 효과적으로 집행하기 위하여 사전에 입찰참가자격등록을 해두었다가 필요 시 입찰에 참여하는 제도로 해당 공고에 대한 입찰참가자격의 등록이 완료되어야 하는 시점을 의미함 “YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdAgrmntRcptdocMethd` | 공동수급협정서접수방식 | 500 | 공동수급협정서의 접수방식을 받지 않을 것인지 전자문서로 받을 것인지 또는 수기로 받을 것인지에 따라 “없음”,“전자문서”,“수기” |  |
| `cmmnSpldmdAgrmntClseDt` | 공동수급협정마감일시 | 19 | 공동계약이 허용된 공고에 대해 공동수급체를 구성하여 입찰에 참여하고자 할 경우 구성원이 일정 분담내용에 따라 나누어 공동으로 이행하는 약속을 한 공동수급협정서를 작성하여야 하며 이때 공동수급협정서의 등록(작성) 마감 시점을 의미함”YYYY-MM-DD HH:MM:SS” |  |
| `cmmnSpldmdCorpRgnLmtYn` | 공동수급업체지역제한여부 | 1 | 공동수급협정시 구성원의 지역제한을 적용할지 여부. 지역제한인경우 협정 구성업체가 참가제한지역에 포함되어야 함.(Y/N) |  |
| `bidBeginDt` | 입찰개시일시 | 19 | 입찰서의 제출을 개시하는 일시 “YYYY-MM-DD HH:MM:SS” |  |
| `bidClseDt` | 입찰마감일시 | 19 | 입찰서의 제출을 마감하는 일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`close_date`) |
| `opengDt` | 개찰일시 | 19 | 집행관이 개찰을 수행할 수 있는 시작일시이며 개찰일시 이후에 개찰이 가능함 실제 개찰을 수행한 시간을 의미하지 않음 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`opening_date`) |
| `ntceSpecDocUrl1` | 공고규격서URL1 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl2` | 공고규격서URL2 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl3` | 공고규격서URL3 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl4` | 공고규격서URL4 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl5` | 공고규격서URL5 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl6` | 공고규격서URL6 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl7` | 공고규격서URL7 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl8` | 공고규격서URL8 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl9` | 공고규격서URL9 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecDocUrl10` | 공고규격서URL10 | 800 | 공고의 공고규격서URL |  |
| `ntceSpecFileNm1` | 공고규격파일명1 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm2` | 공고규격파일명2 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm3` | 공고규격파일명3 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm4` | 공고규격파일명4 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm5` | 공고규격파일명5 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm6` | 공고규격파일명6 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm7` | 공고규격파일명7 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm8` | 공고규격파일명8 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm9` | 공고규격파일명9 | 400 | 공고의 공고규격파일명 |  |
| `ntceSpecFileNm10` | 공고규격파일명10 | 400 | 공고의 공고규격파일명 |  |
| `rbidPermsnYn` | 재입찰허용여부 | 1 | 입찰이 유찰되는 경우 재공고 없이 다시 입찰(Y/N) |  |
| `pqApplDocRcptMthdNm` | PQ신청서접수방법명 | 30 | PQ대상공고에서 PQ심사신청서를 어떻게 받을지에 대한 코드명 |  |
| `pqApplDocRcptDt` | PQ신청서접수일시 | 19 | PQ심사신청서 접수 마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `arsltApplDocRcptMthdNm` | 실적신청서접수방법명 | 50 | 공고의 실적신청서접수방법명 |  |
| `arsltApplDocRcptDt` | 실적신청서접수일시 | 19 | 실적심사신청서 접수마감일시 “YYYY-MM-DD HH:MM:SS” |  |
| `jntcontrctDutyRgnNm1` | 공동도급의무지역명1 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm2` | 공동도급의무지역명2 | 200 | 공고의 공동도급의무지역명 |  |
| `jntcontrctDutyRgnNm3` | 공동도급의무지역명3 | 200 | 공고의 공동도급의무지역명 |  |
| `rgnDutyJntcontrctRt` | 지역의무공동도급비율 | 20 | 지역의무공동동급시 3개지역의 공동도급합산 하한 비율(%) | MCP 요약 노출(`rgnDutyJntcontrctRt`) |
| `dtlsBidYn` | 내역입찰여부 | 1 | 내역입찰인지는 나타내는 항목으로 내역입찰일 경우 투찰시 내역서를 첨부해야함(Y/N) |  |
| `bidPrtcptLmtYn` | 입찰참가제한여부 | 1 | 공고의 입찰참가제한여부(Y/N) |  |
| `prearngPrceDcsnMthdNm` | 예정가격결정방법명 | 20 | 예정가격의 결정을 위해 복수예정가격방식으로 산정하는지 단일 예정가격으로 산정하는지를 구분하는 명 | MCP 요약 노출(`prearngPrceDcsnMthdNm`) |
| `totPrdprcNum` | 총예가건수 | 20 | 공고의 총예가건수 |  |
| `drwtPrdprcNum` | 추첨예가건수 | 20 | 공고의 추첨예가건수 |  |
| `bdgtAmt` | 예산금액 | 25 | 공고의 예산금액(원화,원) | MCP 요약 노출(`budget_band`, 금액대만) |
| `presmptPrce` | 추정가격 | 25 | 물품/공사/용역 등의 조달 계약을 체결함에 있어 국제입찰 대상여부를 판단하는 기준 등으로 삼기 위하여 예정가격이 결정되기 전에 예산에 계상된 금액 등을 기준으로 하여 부가가치세 및 조달 수수료를 제외한 금액(원화,원) | MCP 요약 노출(`estimated_price_band`, 금액대만) |
| `govsplyAmt` | 관급금액 | 21 | 공고의 관급금액(원화,원) |  |
| `aplBssCntnts` | 적용기준내용 | 500 | 공고의 적용기준내용 |  |
| `indstrytyEvlRt` | 업종평가비율 | 20 | 적격심사에서 사용하는 업종평가비율(%) |  |
| `mainCnsttyNm` | 주공종명 | 300 | 공고의 주공종명 |  |
| `mainCnsttyCnstwkPrearngAmt` | 주공종공사예정금액 | 21 | 적격심사시 주공종추정금액(원화,원) |  |
| `incntvRgnNm1` | 가산지역명1 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `incntvRgnNm2` | 가산지역명2 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `incntvRgnNm3` | 가산지역명3 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `incntvRgnNm4` | 가산지역명4 | 200 | 적격심사를 실시할 경우 해당 지역 업체의 경우 가산점을 얻을 수 있는 지역명 |  |
| `opengPlce` | 개찰장소 | 100 | 집행관이 개찰을 하는 장소 |  |
| `dcmtgOprtnDt` | 설명회실시일시 | 19 | 해당 공고에 대한 현장/입찰/과업 설명회를 실시하는 일시”YYYY-MM-DD HH:MM:SS” |  |
| `dcmtgOprtnPlce` | 설명회실시장소 | 100 | 해당 공고에 대한 설명회를 실시하는 경우 현장/입찰/과업 설명회를 실시하는 장소 |  |
| `contrctrcnstrtnGovsplyMtrlAmt` | 도급자설치관급자재금액 | 21 | 공고의 도급자설치관급자재금액(원화,원) |  |
| `govcnstrtnGovsplyMtrlAmt` | 관급자설치관급자재금액 | 21 | 공고의 관급자설치관급자재금액(원화,원) |  |
| `bidNtceDtlUrl` | 입찰공고상세URL | 512 | 나라장터시스템의 입찰공고 상세화면 링크 |  |
| `bidNtceUrl` | 입찰공고URL | 500 | 해당 입찰공고를 인터넷상에서 확인할 수 있는 URL주소 |  |
| `bidPrtcptFeePaymntYn` | 입찰참가수수료납부여부 | 30 | 입찰참가 의사가 있는 자가 납부하여야하는 수수료의 유무 및 납부방법을 표기하는 것으로 "전자납부, 수기 및 전자납부, 수기, 없음"으로 표기 |  |
| `bidPrtcptFee` | 입찰참가수수료 | 21 | 입찰에 참가하기위해 납부하는 수수료(원화,원) |  |
| `bidGrntymnyPaymntYn` | 입찰보증금납부여부 | 30 | 입찰보증금을 나라장터에서 전자로 납부가능하게 할지 여부 “전자납부허용”,”불허’으로 표기 |  |
| `crdtrNm` | 채권자명 | 200 | 입찰보증금 항목의 "보증채권자명"으로 전자입찰보증 접수시 사용 |  |
| `cmmnSpldmdCnum` | 공동수급업체수 | 100 | 공고의 공동수급업체수 |  |
| `untyNtceNo` | 통합공고번호 | 40 | 입찰공고를 구분하는 번호로 입찰공고번호이며 형식은 년도(4)+월(2)+순번(5) *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) |  |
| `sptDscrptDocUrl1` | 현장설명서URL1 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl2` | 현장설명서URL2 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl3` | 현장설명서URL3 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl4` | 현장설명서URL4 | 500 | 공고의 현장설명서URL |  |
| `sptDscrptDocUrl5` | 현장설명서URL5 | 500 | 공고의 현장설명서URL |  |
| `subsiCnsttyNm1` | 부대공종명1 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm2` | 부대공종명2 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm3` | 부대공종명3 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm4` | 부대공종명4 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm5` | 부대공종명5 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm6` | 부대공종명6 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm7` | 부대공종명7 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm8` | 부대공종명8 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyNm9` | 부대공종명9 | 300 | 공고의 부대공종명 |  |
| `subsiCnsttyIndstrytyEvlRt1` | 부공종업종평가비율1 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt2` | 부공종업종평가비율2 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt3` | 부공종업종평가비율3 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt4` | 부공종업종평가비율4 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt5` | 부공종업종평가비율5 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt6` | 부공종업종평가비율6 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt7` | 부공종업종평가비율7 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt8` | 부공종업종평가비율8 | 20 | 공고의 부공종업종평가비율(%) |  |
| `subsiCnsttyIndstrytyEvlRt9` | 부공종업종평가비율9 | 20 | 공고의 부공종업종평가비율(%) |  |
| `cmmnSpldmdMethdCd` | 공동수급방식코드 | 15 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 코드로 공500001 : 공동이행 공500002 : 분담이행 공500003 : 주계약자관리방식 공500004 : 단독계약 공500005 : 혼합방식 공500006 : 공동이행 또는 분담이행 공500007 : 혼합_단독 공500008 : 혼합_공동 공500012 : 해당없음으로 구분됨 |  |
| `cmmnSpldmdMethdNm` | 공동수급방식명 | 500 | 공동수급이라 함은 구성원을 2인 이상으로 하여 수급인이 해당계약을 공동으로 수행하기 위하여 잠정적으로 결성한 실체를 의미하며 공동수급체가도급을 받아 이행하는 방식을 구분하는 명임 |  |
| `stdNtceDocUrl` | 표준공고서URL | 800 | 공고의 표준공고문URL |  |
| `brffcBidprcPermsnYn` | 지사투찰허용여부 | 1 | 지역제한 공고에 한해서 지사 투찰을 허용할지 여부. 투찰제어시 사용(Y/N) |  |
| `cnsttyAccotShreRateList` | 공종별지분율목록 | 4000 | 공고의 공종별지분율 목록 [부업종코드명^부업종평가비율(%)],[부업종코드명^부업종평가비율(%)] | 민감: 전화/팩스 |
| `cnstrtnAbltyEvlAmtList` | 시공능력평가금액목록 | 4000 | 공고의 시공능력평가금액목록 [제한그룹번호^면허지역통합코드명^면허지역통합코드^시공능력평가금액],[제한그룹번호^면허지역통합코드명^면허지역통합코드^시공능력평가금액] |  |
| `dsgntCmptYn` | 지명경쟁여부 | 1 | 공고의 지명경쟁여부(Y/N) |  |
| `arsltCmptYn` | 실적경쟁여부 | 1 | 공고의 실적경쟁여부(Y/N) |  |
| `pqEvalYn` | PQ심사여부 | 1 | 공고의 PQ심사여부(Y/N) |  |
| `ntceDscrptYn` | 공고설명여부 | 1 | 공고의 공고설명여부(Y/N) |  |
| `rsrvtnPrceReMkngMthdNm` | 예비가격재작성방법명 | 50 | 공고의 예비가격재작성방법명 |  |
| `mainCnsttyPresmptPrce` | 주공종추정가격 | 25 | 주공종에 대한 추정가격(원화,원) |  |
| `orderPlanUntyNo` | 발주계획통합번호 | 35 | 업무구분코드(1)-업무유형코드(3)-발주년도(4)-기관코드(7)-발주계획순번(6) 로 구성됨 | MCP 요약 노출(`orderPlanUntyNo`) |
| `sucsfbidLwltRate` | 낙찰하한율 | 22 | 개찰시 사용하는 낙찰하한율(%) |  |
| `rgstDt` | 등록일시 | 19 | 공고의 등록일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`rgstDt`) |
| `bfSpecRgstNo` | 사전규격등록번호 | 17 | *차세대나라장터 번호체계 개편 : R+년도(2)+단계구분(2)+순번(8) 총 13자리 구성 - 단계구분: BK(입찰), TA(계약), DD:(발주계획), BD(사전규격), BK(통합입찰) | MCP 요약 노출(`bfSpecRgstNo`) |
| `sucsfbidMthdCd` | 낙찰방법코드 | 9 | 낙찰방법명에 대한 코드 (한글 1자리 + 숫자 6자리) |  |
| `sucsfbidMthdNm` | 낙찰방법명 | 700 | 낙찰자를 결정하는 방법-낙찰방법 세부기준 |  |
| `chgDt` | 변경일시 | 19 | 공고의 변경일시 “YYYY-MM-DD HH:MM:SS” | MCP 요약 노출(`chgDt`) |
| `dminsttOfclEmailAdrs` | 수요기관담당자이메일주소 | 100 | 수요기관 담당자의 이메일주소 | 민감: 이메일/담당자/주소 |
| `indstrytyLmtYn` | 업종제한여부 | 1 | 해당 공고 입찰 시 업종(면허)제한을 두는지의 여부 예시)Y |  |
| `cnstrtsiteRgnNm` | 공사현장지역명 | 256 | 공사현장의 지역명 나라장터 화면에서 “공사현장” | MCP 요약 노출(`cnstrtsiteRgnNm`) |
| `rgnDutyJntcontrctYn` | 지역의무공동도급여부 | 1 | 지역업체 참여가 일정 지분율 이상일 경우에만 입창이 가능한 공고 여부 ( Y:해당 N:공고서에의함) |  |
| `chgNtceRsn` | 변경공고사유 | 4000 | 공고종류명(공고의 공고상태명) 이 변경일 경우 변경공고사유 , 취소일 경우 취소공고사유 (연계공고건는 제외) |  |
| `rbidOpengDt` | 재입찰개찰일시 | 19 | 공고종류명이 ‘재입찰’ 일 경우 재입찰공고의 개찰을 수행할 수 있는 시작일시 “YYYY-MM-DD HH:MM:SS” |  |
| `ciblAplYn` | 건설산업법적용대상여부 | 1 | 건설산업기본법 적용 대상인지에 대한 여부 |  |
| `mtltyAdvcPsblYn` | 상호시장진출허용여부 | 1 | 건설업역(종합공사,전문공사)에 상호 진출 가능한지에 대한 여부 |  |
| `mtltyAdvcPsblYnCnstwkNm` | 건설산업법적용대상공사명 | 100 | 건설산업법 적용대상 공사명 |  |
| `VAT` | 부가가치세 | 25 | 부가가치세 |  |
| `indutyVAT` | 주공종부가가치세 | 25 | 주공종부가가치세 |  |
| `indstrytyMfrcFldEvlYn` | 주력분야평가여부 | 1 | 업종 주력분야 평가 대상 여부 |  |
| `bidWgrnteeRcptClseDt` | 입찰보증서접수마감일시 | 19 | 입찰보증서접수마감일시 |  |
| `rgnLmtBidLocplcJdgmBssCd` | 지역제한입찰소재지판단기준코드 | 1 | 지역제한입찰소재지판단기준코드 |  |
| `rgnLmtBidLocplcJdgmBssNm` | 지역제한입찰소재지판단기준명 | 25 | 지역제한입찰소재지판단기준명 |  |
| `sucsfbidMthdAppStd` | 낙찰방법적용기준 | 500 | 낙찰자를 결정하 방법 적용기준 |  |
| `befBidBbancNo` | 이전입찰공고번호 | 40 | 재공고일 경우 이전 입찰공고번호 |  |
