# 나라장터 가격정보현황서비스 (`price_info`)

`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.

- 서비스 번호: 00002 · 엔드포인트: `https://apis.data.go.kr/1230000/ao/PriceInfoService`
- 오퍼레이션 11개 · 형식 XML/JSON · 방식 GET · 상태 available
- 업무 구분: 일반용역 · 단계: 이행
- 승인: 개발 자동승인 / 운영 자동승인
- 공공데이터포털: [15129415](https://www.data.go.kr/data/15129415/openapi.do) · 수정일 2026-03-25
- 참고문서: 조달청_OpenAPI참고자료_나라장터_가격정보현황서비스_1.1.docx (최근 개정 1.1 2026.03 항목추가)
- 조달데이터허브: 서비스번호 00002 · 갱신일자 20240612
- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `G2B_PRICE_INFO_API_KEY`)

## 오퍼레이션 목록

| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |
|---|---|---|---|---|
| [`getPriceInfoListFcltyCmmnMtrilEngrk`](#getpriceinfolistfcltycmmnmtrilengrk--시설공통자재토목-가격정보) | 시설공통자재(토목) 가격정보 | - | 8 | 32 |
| [`getPriceInfoListFcltyCmmnMtrilBildng`](#getpriceinfolistfcltycmmnmtrilbildng--시설공통자재건축-가격정보) | 시설공통자재(건축) 가격정보 | - | 8 | 32 |
| [`getPriceInfoListFcltyCmmnMtrilMchnEqp`](#getpriceinfolistfcltycmmnmtrilmchneqp--시설공통자재기계설비-가격정보) | 시설공통자재(기계설비) 가격정보 | - | 8 | 32 |
| [`getPriceInfoListFcltyCmmnMtrilElctyIrmc`](#getpriceinfolistfcltycmmnmtrilelctyirmc--시설공통자재전기-정보통신-가격정보) | 시설공통자재(전기, 정보통신) 가격정보 | - | 8 | 32 |
| [`getPriceInfoListMrktCnstrctPcEngrk`](#getpriceinfolistmrktcnstrctpcengrk--시장시공가격토목-가격정보) | 시장시공가격(토목) 가격정보 | - | 8 | 32 |
| [`getPriceInfoListMrktCnstrctPcBildng`](#getpriceinfolistmrktcnstrctpcbildng--시장시공가격건축-가격정보) | 시장시공가격(건축) 가격정보 | - | 8 | 32 |
| [`getPriceInfoListMrktCnstrctPcMchnEqp`](#getpriceinfolistmrktcnstrctpcmchneqp--시장시공가격기계설비-가격정보) | 시장시공가격(기계설비) 가격정보 | - | 8 | 32 |
| [`getCnsttyClsfcInfoList`](#getcnsttyclsfcinfolist--공종분류및세부공종) | 공종분류및세부공종 | - | 4 | 23 |
| [`getStdMarkUprcinfoList`](#getstdmarkuprcinfolist--표준시장단가및시장시공가격-정보) | 표준시장단가및시장시공가격 정보 | 366일 | 7 | 12 |
| [`getPriceInfoListFcltyCmmnMtrilTotal`](#getpriceinfolistfcltycmmnmtriltotal--시설공통자재종합-가격정보) | 시설공통자재(종합) 가격정보 | 366일 | 7 | 32 |
| [`getNetRsceinfoList`](#getnetrsceinfolist--자원분류및순수자원) | 자원분류및순수자원 | - | 4 | 23 |

## 오퍼레이션 상세

### `getPriceInfoListFcltyCmmnMtrilEngrk` — 시설공통자재(토목) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListFcltyCmmnMtrilEngrk`
- 설명: 시설공통자재(토목) 가격정보의 검색조건(물품분류번호,품명,물품식별번호,규격명)을 입력하면 물품분류번호,관련부서정보,관련계약정보,가격 등 조회.
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: 시설공통자재 가격정보는 물품분류번호/품명/물품식별번호/규격명 중심 검색이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 품명에 대한 분류번호로서 8자리로 표시 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 물품분류번호 8자리에 대한 한글명 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 품목에 대한 고유번호로서 8자리로 표시 |
| `krnPrdctNm` | 규격명(한글품목명) | 선택 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시설공통자재(토목)의 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시설공통자재(토목)의 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시설공통자재(토목)의 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시설공통자재(토목)의 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시설공통자재(토목)의 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시설공통자재(토목)의 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시설공통자재(토목)의 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시설공통자재(토목)의 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시설공통자재(토목)의 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시설공통자재(토목)의 기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시설공통자재(토목)의 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시설공통자재(토목)의 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시설공통자재(토목)의 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시설공통자재(토목)의 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시설공통자재(토목)의 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시설공통자재(토목)의 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시설공통자재(토목)의 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시설공통자재(토목)의 결제조건 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |
| `specRootDmLen` |  |  |  |  |

### `getPriceInfoListFcltyCmmnMtrilBildng` — 시설공통자재(건축) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListFcltyCmmnMtrilBildng`
- 설명: 시설공통자재(건축) 가격정보의 검색조건(물품분류번호,품명,물품식별번호,규격명)을 입력하면 물품분류번호,관련부서정보,관련계약정보,가격 등 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: 시설공통자재 가격정보는 물품분류번호/품명/물품식별번호/규격명 중심 검색이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 품명에 대한 분류번호로서 8자리로 표시 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 물품분류번호 8자리에 대한 한글명 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 품목에 대한 고유번호로서 8자리로 표시 |
| `krnPrdctNm` | 규격명(한글품목명) | 선택 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시설공통자재(건축)의 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시설공통자재(건축)의 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시설공통자재(건축)의 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시설공통자재(건축)의 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시설공통자재(건축)의 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시설공통자재(건축)의 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시설공통자재(건축)의 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시설공통자재(건축)의 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시설공통자재(건축)의 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시설공통자재(건축)의 기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시설공통자재(건축)의 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시설공통자재(건축)의 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시설공통자재(건축)의 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시설공통자재(건축)의 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시설공통자재(건축)의 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시설공통자재(건축)의 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시설공통자재(건축)의 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시설공통자재(건축)의 결제조건 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |
| `specRootDmLen` |  |  |  |  |

### `getPriceInfoListFcltyCmmnMtrilMchnEqp` — 시설공통자재(기계설비) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListFcltyCmmnMtrilMchnEqp`
- 설명: 시설공통자재(기계설비) 가격정보의 검색조건(물품분류번호,품명,물품식별번호,규격명)을 입력하면 물품분류번호,관련부서정보,관련계약정보,가격 등 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: 시설공통자재 가격정보는 물품분류번호/품명/물품식별번호/규격명 중심 검색이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 품명에 대한 분류번호로서 8자리로 표시 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 물품분류번호 8자리에 대한 한글명 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 품목에 대한 고유번호로서 8자리로 표시 |
| `krnPrdctNm` | 규격명(한글품목명) | 선택 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시설공통자재(기계설비)의 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시설공통자재(기계설비)의 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시설공통자재(기계설비)의 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시설공통자재(기계설비)의 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시설공통자재(기계설비)의 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시설공통자재(기계설비)의 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시설공통자재(기계설비)의 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시설공통자재(기계설비)의 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시설공통자재(기계설비)의 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시설공통자재(기계설비)의 기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시설공통자재(기계설비)의 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시설공통자재(기계설비)의 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시설공통자재(기계설비)의 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시설공통자재(기계설비)의 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시설공통자재(기계설비)의 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시설공통자재(기계설비)의 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시설공통자재(기계설비)의 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시설공통자재(기계설비)의 결제조건 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |
| `specRootDmLen` |  |  |  |  |

### `getPriceInfoListFcltyCmmnMtrilElctyIrmc` — 시설공통자재(전기, 정보통신) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListFcltyCmmnMtrilElctyIrmc`
- 설명: 시설공통자재(전기,정보통신) 가격정보의 검색조건(물품분류번호,품명,물품식별번호,규격명)을 입력하면 물품분류번호,관련부서정보,관련계약정보,가격 등 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: 시설공통자재 가격정보는 물품분류번호/품명/물품식별번호/규격명 중심 검색이다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 품명에 대한 분류번호로서 8자리로 표시 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 물품분류번호 8자리에 대한 한글명 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 품목에 대한 고유번호로서 8자리로 표시 |
| `krnPrdctNm` | 규격명(한글품목명) | 선택 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시설공통자재(전기,정보통신)의 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시설공통자재(전기,정보통신)의 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시설공통자재(전기,정보통신)의 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시설공통자재(전기,정보통신)의 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시설공통자재(전기,정보통신)의 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시설공통자재(전기,정보통신)의 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시설공통자재(전기,정보통신)의 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시설공통자재(전기,정보통신)의 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시설공통자재(전기,정보통신)의 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시설공통자재(전기,정보통신)의 기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시설공통자재(전기,정보통신)의 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시설공통자재(전기,정보통신)의 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시설공통자재(전기,정보통신)의 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시설공통자재(전기,정보통신)의 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시설공통자재(전기,정보통신)의 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시설공통자재(전기,정보통신)의 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시설공통자재(전기,정보통신)의 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시설공통자재(전기,정보통신)의 결제조건 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |
| `specRootDmLen` |  |  |  |  |

### `getPriceInfoListMrktCnstrctPcEngrk` — 시장시공가격(토목) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListMrktCnstrctPcEngrk`
- 설명: 시장시공가격(토목) 정보의 검색조건(물품분류번호,품명,물품식별번호,규격명)을 입력하면 물품분류번호,관련부서정보,관련계약정보,시장시공가격 등 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: 시장시공가격 가격정보는 `prdctClsfcNo=0` 샘플로 정상 rows를 확인했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 품명에 대한 분류번호로서 8자리로 표시 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 물품분류번호 8자리에 대한 한글명 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 품목에 대한 고유번호로서 8자리로 표시 |
| `krnPrdctNm` | 규격명(한글품목명) | 선택 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시장시공가격(토목)의 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시장시공가격(토목)의 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시장시공가격(토목)의 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시장시공가격(토목)의 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시장시공가격(토목)의 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시장시공가격(토목)의 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시장시공가격(토목)의 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시장시공가격(토목)의 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시장시공가격(토목)의 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시장시공가격(토목)의 기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시장시공가격(토목)의 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시장시공가격(토목)의 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시장시공가격(토목)의 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시장시공가격(토목)의 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시장시공가격(토목)의 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시장시공가격(토목)의 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시장시공가격(토목)의 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시장시공가격(토목)의 결제조건 |  |
| `specRootDmLen` | 규격근원직경길이 |  | 조경수목전용 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |

### `getPriceInfoListMrktCnstrctPcBildng` — 시장시공가격(건축) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListMrktCnstrctPcBildng`
- 설명: 시장시공가격(건축) 정보의 검색조건(물품분류번호,품명,물품식별번호,규격명)을 입력하면 물품분류번호,관련부서정보,관련계약정보,시장시공가격 등 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: 시장시공가격 가격정보는 `prdctClsfcNo=0` 샘플로 정상 rows를 확인했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 품명에 대한 분류번호로서 8자리로 표시 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 물품분류번호 8자리에 대한 한글명 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 품목에 대한 고유번호로서 8자리로 표시 |
| `krnPrdctNm` | 규격명(한글품목명) | 선택 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시장시공가격(건축)의 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시장시공가격(건축)의 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시장시공가격(건축)의 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시장시공가격(건축)의 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시장시공가격(건축)의 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시장시공가격(건축)의 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시장시공가격(건축)의 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시장시공가격(건축)의 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시장시공가격(건축)의 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시장시공가격(건축)의 기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시장시공가격(건축)의 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시장시공가격(건축)의 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시장시공가격(건축)의 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시장시공가격(건축)의 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시장시공가격(건축)의 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시장시공가격(건축)의 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시장시공가격(건축)의 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시장시공가격(건축)의 결제조건 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |
| `specRootDmLen` |  |  |  |  |

### `getPriceInfoListMrktCnstrctPcMchnEqp` — 시장시공가격(기계설비) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListMrktCnstrctPcMchnEqp`
- 설명: 시장시공가격(기계설비) 정보의 검색조건(물품분류번호, 품명, 물품식별번호, 규격명)을 입력하면 물품분류번호, 관련부서정보, 관련계약정보, 시장시공가격 등 조회
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: 시장시공가격 가격정보는 `prdctClsfcNo=0` 샘플로 정상 rows를 확인했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `prdctClsfcNo` | 물품분류번호 | 선택 | 8 | 품명에 대한 분류번호로서 8자리로 표시 |
| `prdctClsfcNoNm` | 품명 | 선택 | 100 | 물품분류번호 8자리에 대한 한글명 |
| `krnPrdctNm` | 규격명(한글품목명) | 선택 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 |
| `prdctIdntNo` | 물품식별번호 | 선택 | 8 | 품목에 대한 고유번호로서 8자리로 표시 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시장시공가격(기계설비)의 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 "YYYY-MM-DD HH24:MI" | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시장시공가격(기계설비)의 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시장시공가격(기계설비)의 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시장시공가격(기계설비)의 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시장시공가격(기계설비)의 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시장시공가격(기계설비)의 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시장시공가격(기계설비)의 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시장시공가격(기계설비)의 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시장시공가격(기계설비)의 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시장시공가격(기계설비)의 기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시장시공가격(기계설비)의 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시장시공가격(기계설비)의 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시장시공가격(기계설비)의 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시장시공가격(기계설비)의 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시장시공가격(기계설비)의 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시장시공가격(기계설비)의 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시장시공가격(기계설비)의 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시장시공가격(기계설비)의 결제조건 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |
| `specRootDmLen` |  |  |  |  |

### `getCnsttyClsfcInfoList` — 공종분류및세부공종

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getCnsttyClsfcInfoList`
- 설명: 시설공사공종분류 검색조건(공사분류코드)을 입력하면 수량산출공종분류코, 수량산출코드명 등 조회.
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 공종분류및세부공종 기준정보 operation이며 pagination만으로 rows를 확인했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `cnstwkDivCd` | 공사구분코드 | 1 | 공사를 분류하는 코드 |  |
| `cnstwkDivNm` | 공사구분코드명 | 200 | 공사를 분류하는 코드명 | MCP 요약 노출(`cnstwkDivNm`) |
| `LvlqtyCalcCtyclCd1` | 일레벨수량산출공종분류코드 | 8 | 일레벨수량산출분류코드 |  |
| `LvlqtyCalcCtyclNm1` | 일레벨수량산출공종분류명 | 100 | 일레벨수량산출공종분류명 |  |
| `LvlqtyCalcCtyclDscrpt1` | 일레벨수량산출공종분류설명 | 200 | 일레벨수량산출설명 |  |
| `LvlqtyCalcCtyclCd2` | 이레벨수량산출공종분류코드 | 8 | 이레벨수량산출분류코드 |  |
| `LvlqtyCalcCtyclNm2` | 이레벨수량산출공종분류명 | 100 | 이레벨수량산출공종분류명 |  |
| `LvlqtyCalcCtyclDscrpt2` | 이레벨수량산출공종분류설명 | 200 | 이레벨수량산출설명 |  |
| `LvlqtyCalcCtyclCd3` | 삼레벨수량산출공종분류코드 | 8 | 삼레벨수량산출분류코드 |  |
| `LvlqtyCalcCtyclNm3` | 삼레벨수량산출공종분류명 | 100 | 삼레벨수량산출공종분류명 |  |
| `LvlqtyCalcCtyclDscrpt3` | 삼레벨수량산출공종분류설명 | 200 | 삼레벨수량산출설명 |  |
| `LvlqtyCalcCtyclCd4` | 사레벨수량산출공종분류코드 | 8 | 사레벨수량산출분류코드 |  |
| `LvlqtyCalcCtyclNm4` | 사레벨수량산출공종분류명 | 100 | 사레벨수량산출공종분류명 |  |
| `LvlqtyCalcCtyclDscrpt4` | 사레벨수량산출공종분류설명 | 200 | 사레벨수량산출설명 |  |
| `LvlqtyCalcCtyclCd5` | 오레벨수량산출공종분류코드 | 8 | 오레벨수량산출분류코드 |  |
| `LvlqtyCalcCtyclNm5` | 오레벨수량산출공종분류명 | 100 | 오레벨수량산출공종분류명 |  |
| `LvlqtyCalcCtyclDscrpt5` | 오레벨수량산출공종분류설명 | 200 | 오레벨수량산출설명 |  |
| `qtyCalcCtyclcd` | 수량산출공종코드 | 16 | 수량산출공종코드 |  |
| `qtyCalcCtyclNm` | 수량산출공종명 | 100 | 수량산출공종명 | MCP 요약 노출(`qtyCalcCtyclNm`) |
| `spec` | 규격 | 200 | 규격 | MCP 요약 노출(`spec`) |
| `unit` | 단위 | 20 | 단위 | MCP 요약 노출(`unit`) |
| `dscrpt` | 설명 | 4000 | 세부공종 설명 |  |
| `SpectnYn` | 규격화여부 | 1 | 규격화 여부 |  |

### `getStdMarkUprcinfoList` — 표준시장단가및시장시공가격 정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getStdMarkUprcinfoList`
- 설명: 시설공사 표준시장단가 공사구분(토목,건축,전기,통신,설비) 발표일에 구성된 세부공종, 품명, 규격,단위, 재료비,노무비,경비 합계
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 표준시장단가및시장시공가격 정보는 `inqryDiv=1`, `inqryBgnDate`/`inqryEndDate` 조회가 대표 happy-path다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 공표일자 |
| `inqryBgnDate` | 조회시작일시 | 선택 | 8 | 검색하고자하는 공표일자 "YYYYMMDD” 조회구분이 1인 경우 필수 |
| `inqryEndDate` | 조회종료일자 | 선택 | 8 | 검색하고자하는 공표일자 "YYYYMMDD” 조회구분이 1인 경우 필수 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (12개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `pblctDate` | 공표일자 | 8 | 자원단가 발표일자 | MCP 요약 노출(`pblctDate`) |
| `cnstwkDivCd` | 공사구분코드 | 1 | 공사를 분류하는 코드 |  |
| `cnstwkDivCdNm` | 공사구분코드명 | 200 | 공사를 분류하는 코드명 | MCP 요약 노출(`cnstwkDivCdNm`) |
| `uprcDivNm` | 단가구분명 | 200 | 세부공종구분 | MCP 요약 노출(`uprcDivNm`) |
| `qtyCalcCtyclcd` | 수량산출공종코드 | 16 | 시설공사세부공종코드 |  |
| `prdnm` | 품명 | 100 | 품명 | MCP 요약 노출(`prdnm`) |
| `spec` | 규격 | 200 | 규격 | MCP 요약 노출(`spec`) |
| `unit` | 단위 | 20 | 단위 | MCP 요약 노출(`unit`) |
| `mtrlcstUprc` | 재료비단가 | 22 | 재료비단가 |  |
| `lbrcstUprc` | 노무비단가 | 22 | 노무비단가 |  |
| `gnrexpnsUprc` | 경비단가 | 22 | 경비단가 |  |
| `uprcAplCndtnCntnts` | 단가적용조건내용 | 4000 | 단가를적용하는조건내용 |  |

### `getPriceInfoListFcltyCmmnMtrilTotal` — 시설공통자재(종합) 가격정보

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getPriceInfoListFcltyCmmnMtrilTotal`
- 설명: 시설공통자재(토목, 건축, 기계설비, 전기·정보통신) 가격정보의 검색조건(물품분류번호,품명,물품식별번호,규격명)을 입력하면 물품분류번호,관련부서정보,관련계약정보,가격 등 조회.
- 조회기간 제한: `inqryBgnDate`~`inqryEndDate` 최대 366일 (실측 확인)
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: extra_fields_added (2026-11-10)
- 참고: DataHub URL/sample은 토목 시장시공가격 endpoint를 가리키지만 function name은 `getPriceInfoListFcltyCmmnMtrilTotal`; live Total endpoint는 날짜 범위 조회에서 `resultCode=00`으로 정상 응답하지만 검증 시점 rows는 0건이었다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |
| `inqryBgnDate` | 조회시작일자 | 필수 | 8 | 검색하고자하는 가격게시일시 "YYYYMMDD” |
| `inqryEndDate` | 조회종료일자 | 필수 | 8 | 검색하고자하는 가격게시일시 "YYYYMMDD” |
| `inqryDiv` | 조회구분 | 필수 | 1 | 검색하고자하는 조회구분 입력 1: 가격게시일시 |

**응답항목** (32개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `prceNticeNo` | 가격게시번호 | 20 | 시설공통자재 가격게시번호 |  |
| `nticeDt` | 게시일시 | 20 | 게시일시 'YYYY-MM-DD HH24:MI' | MCP 요약 노출(`nticeDt`) |
| `bsnsDivCd` | 업무구분코드 | 2 | 시설공통자재 업무구분코드 |  |
| `bsnsDivNm` | 업무구분명 | 40 | 시설공통자재 업무구분명 | MCP 요약 노출(`procurement_type`) |
| `prdctClsfcNo` | 물품분류번호 | 8 | 품명에 대한 분류번호로서 8자리로 표시 | MCP 요약 노출(`prdctClsfcNo`) |
| `prdctIdntNo` | 물품식별번호 | 8 | 품목에 대한 고유번호로서 8자리로 표시 | MCP 요약 노출(`prdctIdntNo`) |
| `invstDeptNm` | 조사부서명 | 30 | 시설공통자재 조사부서명 |  |
| `invstDeptTelNo` | 조사부서전화번호 | 20 | 시설공통자재 조사부서전화번호 | 민감: 전화/팩스 |
| `invstOfclNm` | 조사담당자명 | 10 | 시설공통자재 조사담당자명 | 민감: 담당자 |
| `prdctClsfcNoNm` | 품명 | 100 | 물품분류번호 8자리에 대한 한글명 | MCP 요약 노출(`prdctClsfcNoNm`) |
| `krnPrdctNm` | 한글품목명 | 200 | 세부품명, 제조업체명, 제작국/모델명, 특성값 등 기본적인 규격사항 등이 기록된 품목의 명칭 | MCP 요약 노출(`krnPrdctNm`) |
| `unit` | 단위 | 10 | 시설공통자재 단위 | MCP 요약 노출(`unit`) |
| `prce` | 가격 | 25 | 시설공통자재 가격(원화,단위:원) |  |
| `splyJrsdctRgnNm` | 공급관할지역명 | 200 | 시설공통자재 공급관할지역명 | MCP 요약 노출(`splyJrsdctRgnNm`) |
| `etcCntnts` | 기타내용 | 1000 | 시설공통자재기타내용 |  |
| `mtrlcst` | 재료비 | 22 | 시설공통자재 재료비(원화,단위:원) |  |
| `lbrcst` | 노무비 | 22 | 시설공통자재 노무비(원화,단위:원) |  |
| `gnrlexpns` | 경비 | 22 | 시설공통자재 경비(원화,단위:원) |  |
| `vatYnNm` | 부가가치세여부명 | 100 | 시설공통자재 부가가치세여부명 |  |
| `prceDiv` | 가격구분 | 200 | 시설공통자재 가격구분 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 시설공통자재 인도조건명 |  |
| `distbStep` | 유통단계 | 100 | 시설공통자재 유통단계 |  |
| `payCndtn` | 결제조건 | 100 | 시설공통자재 결제조건 |  |
| `cntrctCorpNm` |  |  |  |  |
| `cntrctCorpTelNo` |  |  |  | 민감: 전화/팩스 |
| `prodctFld` |  |  |  |  |
| `treekndNo` |  |  |  |  |
| `specThtLen` |  |  |  |  |
| `specWtrtbBtLen` |  |  |  |  |
| `specWtrtbLen` |  |  |  |  |
| `specBhtDmLen` |  |  |  |  |
| `specRootDmLen` |  |  |  |  |

### `getNetRsceinfoList` — 자원분류및순수자원

- 호출 주소: `https://apis.data.go.kr/1230000/ao/PriceInfoService/getNetRsceinfoList`
- 설명: 조달청 시설공사 가격조사 및 관리업무 규정에 따라 자원분류 및 순수자원을 정기적으로 가격을 조사한 자료
- 조회기간 제한: 확인된 제한 없음
- 트래픽: 일일 100,000회, 초당 최대 30 tps
- 실응답 확인: 응답 필드가 카탈로그와 일치 (2026-11-10)
- 참고: 자원분류및순수자원 기준정보 operation이며 pagination만으로 rows를 확인했다.

**요청변수**

| 이름 | 국문명 | 필수 | 크기 | 설명 |
|---|---|---|---|---|
| `ServiceKey` | 서비스키 | 필수 | 400 | 공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음) |
| `numOfRows` | 한 페이지 결과 수 | 필수 | 4 | 한 페이지 결과 수 |
| `pageNo` | 페이지 번호 | 필수 | 4 | 페이지 번호 |
| `type` | 타입 | 선택 | 4 | 오픈API 리턴 타입을 JSON으로 받고 싶을 경우 'json' 으로 지정함 |

**응답항목** (23개)

| 이름 | 국문명 | 크기 | 설명 | 비고 |
|---|---|---|---|---|
| `rsceTyExtrnlCd` | 자원유형외부코드 | 1 | 경제 생산에 이용되는 원료의 유형을 구분하는 외부사용 코드 |  |
| `grpUnitCnstwkExtrnlCdNm` | 그룹단위공사외부코드명 | 200 | 통합코드의 명칭 |  |
| `lvlRsceClsfcNo1` | 일레벨자원분류번호 | 8 | 자원분류번호 |  |
| `lvlRsceClsfcNm1` | 일레벨자원분류명 | 100 | 자원분류명 | MCP 요약 노출(`lvlRsceClsfcNm1`) |
| `lvlRsceClsfcDscrpt1` | 일레벨자원분류설명 | 4000 | 자원분류설명 |  |
| `lvlRsceClsfcNo2` | 이레벨자원분류번호 | 8 | 자원분류번호 |  |
| `lvlRsceClsfcNm2` | 이레벨자원분류명 | 100 | 자원분류명 |  |
| `lvlRsceClsfcDscrpt2` | 이레벨자원분류설명 | 4000 | 자원분류설명 |  |
| `lvlRsceClsfcNo3` | 삼레벨자원분류번호 | 8 | 자원분류번호 |  |
| `lvlRsceClsfcNm3` | 삼레벨자원분류명 | 100 | 자원분류명 |  |
| `lvlRsceClsfcDscrpt3` | 삼레벨자원분류설명 | 4000 | 자원분류설명 |  |
| `lvlRsceClsfcNo4` | 사레벨자원분류번호 | 8 | 자원분류번호 |  |
| `lvlRsceClsfcNm4` | 사레벨자원분류명 | 100 | 자원분류명 |  |
| `lvlRsceClsfcDscrpt4` | 사레벨자원분류설명 | 4000 | 자원분류설명 |  |
| `gnrlexpnsItemGrpExtrnCd` | 경비항목그룹외부코드 | 4 | 물품관리구분코드 |  |
| `prdctMngDivNm` | 경비항목그룹외부코드명 | 200 | 물품관리구분명 |  |
| `netRsceCd` | 순수자원코드 | 16 | 순수자원코드 | MCP 요약 노출(`netRsceCd`) |
| `rsceNm` | 자원명 | 200 | 품명 | MCP 요약 노출(`rsceNm`) |
| `rsceSpecNm` | 자원규격명 | 200 | 규격 | MCP 요약 노출(`rsceSpecNm`) |
| `unit` | 단위 | 20 | 단위 | MCP 요약 노출(`unit`) |
| `rsceDscrpt` | 자원설명 | 4000 | 설명 |  |
| `dlvryCndtnNm` | 인도조건명 | 200 | 인도조건명 |  |
| `lbrcst` | 노무비 | 22 | 순수자원의 노무비(원화,단위:원) |  |
