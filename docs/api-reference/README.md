# 조달청 OpenAPI 서비스별 레퍼런스

서비스마다 오퍼레이션별 요청변수, 응답항목, 조회기간 제한, 실응답 확인 여부를 정리했습니다.
`scripts/generate_api_reference.py`가 `artifacts/catalog.json`과 `docs/api-sources/`에서 생성합니다.

| 서비스 | 슬러그 | 오퍼레이션 | 상태 |
|---|---|---|---|
| [종합 쇼핑몰 품목정보 서비스](shopping_mall_prdct_info.md) | `shopping_mall_prdct_info` | 9 | available |
| [나라장터 가격정보현황서비스](price_info.md) | `price_info` | 11 | available |
| [나라장터 계약과정통합공개서비스](cntrct_procss_intg_open.md) | `cntrct_procss_intg_open` | 4 | available |
| [조달청 물품관리정보서비스](prdct_mng_info.md) | `prdct_mng_info` | 1 | available |
| [조달청 물품목록정보서비스](thng_list_info.md) | `thng_list_info` | 13 | available |
| [나라장터 업종 및 근거법규서비스](indstryty_base_lawrglt_info.md) | `indstryty_base_lawrglt_info` | 1 | available |
| [나라장터 낙찰정보서비스](scsbid_info.md) | `scsbid_info` | 23 | available |
| [나라장터 계약정보서비스](cntrct_info.md) | `cntrct_info` | 21 | available |
| [나라장터 발주계획현황서비스](order_plan_sttus.md) | `order_plan_sttus` | 8 | available |
| [나라장터 사전규격정보서비스](hrcsp_ssstndrd_info.md) | `hrcsp_ssstndrd_info` | 20 | available |
| [나라장터 입찰공고정보서비스](bid_public_info.md) | `bid_public_info` | 29 | available |
| [나라장터 조달요청서비스](prcrmnt_req_info.md) | `prcrmnt_req_info` | 12 | available |
| [공공조달통계정보서비스](pub_prcrmnt_stat_info.md) | `pub_prcrmnt_stat_info` | 14 | suspended |
| [누리장터 민간입찰공고서비스](prvt_bid_ntce.md) | `prvt_bid_ntce` | 10 | available |
| [나라장터 사용자정보서비스](usr_info.md) | `usr_info` | 5 | available |
| [누리장터 민간낙찰정보서비스](prvt_scsbid_info.md) | `prvt_scsbid_info` | 7 | available |
| [누리장터 민간계약정보서비스](prvt_cntrct_info.md) | `prvt_cntrct_info` | 4 | available |
| [나라장터 공공데이터개방표준서비스](pub_data_opn_std.md) | `pub_data_opn_std` | 3 | available |

## 읽는 방법

- **필수/선택**: 카탈로그의 필수 표시입니다. 제공기관 문서는 조건부 필수 항목(예: `inqryDiv` 값에 따라 날짜 필수)을 선택으로 표기하므로 설명 열을 함께 확인하세요.
- **조회기간 제한**: 요청 한 번에 허용되는 최대 범위입니다. `실측 확인`은 2026-12-08 실호출로 확인한 값입니다.
- **비고 열**: MCP 라이브 도구는 요약에 쓰는 소수의 필드(공고명, 기관명, 일자, 계약방법, 금액대)만 내보내고 나머지 응답항목은 모두 제외합니다. `MCP 요약 노출`은 그 필드를, `민감`은 담당자·연락처·주소·사업자번호 등이 담긴 항목을 표시합니다.
- 실제 응답 샘플 값은 개인정보가 섞여 있어 싣지 않았습니다.
