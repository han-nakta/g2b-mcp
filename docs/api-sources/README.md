# 조달청 OpenAPI 원문 자료 (api-sources)

`artifacts/catalog.json`의 근거가 되는 제공기관 문서를 두 사이트에서 수집해 저장한 디렉터리입니다.
같은 18개 서비스가 공공데이터포털(data.go.kr)과 조달데이터허브(data.g2b.go.kr)에 중복 게시되어 있으며,
사이트별로 담긴 정보와 최신성이 다릅니다.

| 디렉터리 | 출처 | 내용 | 수집 스크립트 |
|---|---|---|---|
| `data-go-kr/` | www.data.go.kr `/data/{publicDataPk}/openapi.do` | 기본정보(수정일, 트래픽, 관리부서), 서비스 설명과 공지(※), 참고문서 파일명, 상세기능 Swagger 2.0 명세(오퍼레이션·요청변수·응답항목), 게이트웨이 에러코드 표 | `scripts/collect_datagokr_specs.py` |
| `reference-docs/` | data.go.kr 참고문서(`조달청_OpenAPI참고자료_*.docx`) | 개정이력, 서비스 정보, 오퍼레이션별 요청/응답 명세(항목크기, 필수 여부, 설명, `최대 N일/개월` 조회기간), 최대 TPS·응답시간, 요청 예시 | 브라우저로 내려받은 docx → `scripts/parse_api_reference_docs.py` |
| `data-g2b-hub/` | data.g2b.go.kr 데이터이용안내 > 오픈API 목록/상세 | 서비스 상세, 기능별 설명·요청주소·신청가능트래픽, 요청변수, 출력결과, 샘플URL, 메세지(결과코드) 표 | `scripts/collect_g2b_hub.js`(브라우저 UI 탐색) → `scripts/convert_g2b_hub_capture.py` |

수집일: 2026-12-02. 각 JSON에 `source_url`과 `fetched_at`(또는 원본 파일명)이 들어 있습니다.

## 사이트별 차이

- **최신성**: data.go.kr의 설명과 참고문서가 가장 최신입니다(입찰공고·낙찰·계약 2026-11-10, 누리장터 3종 2026-11-11,
  발주계획 2026-11-20 갱신). 조달데이터허브는 갱신일자가 2024-08-05로 남아 있고, 첨부 참고문서도 한 단계 이전 판입니다.
- **오퍼레이션 이름**: 허브와 입찰공고 참고문서는 `02` 접미사가 없는 옛 이름(`getBidPblancListInfoThng`)을 쓰고,
  실제 게이트웨이와 data.go.kr Swagger는 `getBidPblancListInfoThng02`를 씁니다.
- **허브 요청변수 표의 오류**: 허브의 일부 요청변수 표에는 응답 항목(`totalCount`, `resultMsg` 등)이 잘못 섞여 있습니다.
  요청변수는 data.go.kr Swagger와 참고문서를 기준으로 봐야 합니다.
- **결과코드 설명**: 허브 "메세지" 탭에만 제공기관 결과코드(01~32)의 이름·설명·조치방법이 있고,
  data.go.kr에는 게이트웨이 에러코드 표가 있습니다.

## 카탈로그와 MCP에 반영한 내용

`python3 scripts/apply_api_sources_to_catalog.py`가 아래 항목을 `artifacts/catalog.json`에 추가합니다(기존 검증 필드는 유지).

| 카탈로그 필드 | 근거 | MCP 동작 |
|---|---|---|
| 오퍼레이션 `query_windows` | data.go.kr 공지(전체 오퍼레이션 7일 등), 참고문서 요청변수 설명의 `최대 N일/개월/년`, 실측 `live-window-probe.json` | `g2b_call_operation_summary`와 검색 도구가 범위를 넘는 요청을 API 호출 전에 `[FAILED] INVALID_DATE_RANGE`로 반환 |
| 서비스 `availability`, `provider_notices` | data.go.kr 설명의 ※ 공지 | 일시 중단된 서비스(공공조달통계정보서비스) 결과에 `service_availability`, `service_notice` 표시. `g2b_list_services`에 공지 노출 |
| 서비스 `provider_docs` | data.go.kr 페이지, 참고문서 최신 개정 | `g2b_list_services` / `g2b_describe_operation`에 원문 링크·개정일 노출 |
| 서비스 `documented_operations_not_in_catalog` | Swagger·참고문서에 있으나 승인 목록에 없는 오퍼레이션 | 정보 제공용 |
| 최상위 `result_codes` | 허브 메세지 표, data.go.kr 게이트웨이 에러코드 표 | `UPSTREAM_ERROR`에 `upstream_error_info`(이름·설명·조치) 추가, `07`이면 문서상 최대 조회기간 `hint` 추가 |

### 조회기간 제한 요약

2026-12-08 실호출 측정(`docs/api-sources/live-window-probe.json`, 결과코드·totalCount만 저장) 결과를 반영한 값입니다.
일 단위 범위는 시작·종료일 포함 일수, `YYYYMM` 쌍의 "N개월"은 시작월과 종료월의 차이입니다(예: 최대 12개월 → `202512`~`202612` 허용, `202511`~`202612`는 `07`).
일 단위 "N개월"은 종료일 ≤ 시작일 + N개월입니다.

| 서비스 | 날짜 파라미터 | 최대 범위 | 근거 | 실측(2026-12-08) |
|---|---|---|---|---|
| 입찰공고정보, 낙찰정보, 계약정보 | `inqryBgnDt`~`inqryEndDt`, `inqryBgnDate`~`inqryEndDate` | 7일 | data.go.kr 공지 2026-11-10 | 일치(67개 오퍼레이션, 7일 `00`/8일 `07`) |
| 누리장터 민간입찰공고·민간낙찰·민간계약 | 동일 | 7일 | data.go.kr 공지 2026-11-11 | 일치(17개). 단 `getPrvtBidPblancListInfoPrtcptPsblRgn`은 **366일**(불일치, 실측값 적용) |
| 공공데이터개방표준 | 입찰공고 `bidNtceBgnDt`~ / 계약 `cntrctCnclsBgnDate`~ / 낙찰 `opengBgnDt`~ | **1일** / 1일 / 1일 | 공지 2026-11-10(입찰공고 7일, 계약 1일), 낙찰 2026-11-10 실호출 | 입찰공고 불일치(1일 `00`, 2일 `07`, 실측값 적용), 계약·낙찰 일치 |
| 발주계획현황 | `orderBgnYm`~`orderEndYm` | 목록 12개월, 검색조건(PPSSrch) 1개월 | 참고문서 1.1 | 일치(월 차이 기준) |
| 발주계획현황 | `inqryBgnDt`~`inqryEndDt` | 1개월 | 참고문서 1.1(외자 PPSSrch는 문서에 없음, 실측 추가) | 일치(31일 `00`, 32일 `07`) |
| 물품목록정보 | 분류변경이력 / 내용연수 변경이력 | 12개월 / 1개월 | 참고문서 1.2 | 일치 |
| 나라장터쇼핑몰 품목정보 | 납품요구 2종 / 품목·특정품목 3종 / 벤처나라 | 1개월 / 12개월 / 36개월 | 참고문서 1.3 | 일치(벤처나라 1097일 `00`, 1098일 `07`) |
| 나라장터쇼핑몰 품목정보 | MAS·우수·제3자단가 계약품목 `rgstDtBgnDt`~, `chgDtBgnDt`~ | 366일 | 실측(문서에 없음) | 신규. 제3자단가 `rgstDtBgnDt`는 32일 `00`, 100·366일 응답 없음, 367일 `07` → 상한 366일 |
| 조달요청정보 | `inqryBgnDt`~`inqryEndDt` | 목록 366일, 검색조건(PPSSrch) 31일 | 실측(문서에 없음) | 신규 |
| 사용자정보 | 수요기관·조달업체 기본 / 업종·공급물품 | 366일 / 31일 | 실측(문서에 없음) | 신규 |
| 가격정보 | 표준시장단가, 시설공통자재 총괄 `inqryBgnDate`~ | 366일 | 실측(문서에 없음) | 신규 |
| 공공조달 물품 규격·표준(hrcsp) | 공공조달물품정보 8종 `inqryBgnDt`~ | 366일 | 실측(문서에 없음) | 신규 |

367일까지 거부가 없어 제한을 두지 않은 오퍼레이션(17개): hrcsp 기관별물품목록·물품상세메타·의견정보 12종,
`getIndstrytyBaseLawrgltInfoList`, `getUnptRsttCorpInfo02`, `getPrdctClsfcNoChgHstry02`, `getThngPrdnmLocplcAccotListInfoInfoPrdlstSearch02`(2쌍).
공공조달통계정보서비스(일시 중단)는 `srchBssYmBgn`~`srchBssYmEnd` 12개월 `00`/13개월 `07`(월 차이 11)이 측정됐으나 참고로만 기록하고 카탈로그에 반영하지 않았습니다.

참고문서에 적힌 값 중 서비스 공지보다 오래된 것(예: 입찰공고 참고문서 일부 항목의 "최대 1개월")은 공지 값으로 대체했습니다.

`scripts/apply_api_sources_to_catalog.py`가 `live-window-probe.json`을 읽어 반영합니다: 일치하면 window에 `verified_live`,
불일치하면 실측값으로 바꾸고 문서값을 `documented_max_days`/`documented_max_months`로 보존, 문서에 없던 제한(`07`)은 `source: live probe ...`로 새 window를 추가합니다.

다시 측정하려면 키를 설정한 뒤 실행합니다(결과 코드만 저장, 같은 출력 파일로 재실행하면 이어서 측정).

```bash
python3 scripts/g2b_window_limit_probe.py /tmp/g2b_window_probe.json [service-slug ...]
python3 scripts/g2b_window_limit_probe.py --refine /tmp/g2b_window_probe.json   # 간격이 남은 항목 이진탐색
```

## 개인정보 처리

제공기관 문서의 샘플 값에는 실제 행에서 가져온 담당자 이름·전화번호·사업자번호가 들어 있습니다.
저장 전 `scripts/api_source_privacy.py`로 응답 항목 샘플 값과 샘플 응답 본문을 제거하고, 민감한 이름의 요청 항목 샘플을 제거하며,
남은 전화번호·이메일·사업자번호 형태 문자열을 `[REDACTED]`로 바꿉니다. 원본 docx는 저장하지 않습니다.
`tests/test_provider_docs.py`가 이 디렉터리에 전화번호 형태 값이 없는지 확인합니다.

## 다시 수집하기

```bash
python3 scripts/collect_datagokr_specs.py --out docs/api-sources/data-go-kr
# 참고문서: data.go.kr 각 페이지의 "다운로드" 버튼으로 받은 docx를 <publicDataPk>__<이름>.docx로 저장한 뒤
python3 scripts/parse_api_reference_docs.py DOCX_DIR --out docs/api-sources/reference-docs
# 조달데이터허브: Playwright가 필요합니다(Chrome/Edge 계열 브라우저만 접속 허용)
node scripts/collect_g2b_hub.js CAPTURE_DIR
python3 scripts/convert_g2b_hub_capture.py CAPTURE_DIR --out docs/api-sources/data-g2b-hub
python3 scripts/apply_api_sources_to_catalog.py
```
