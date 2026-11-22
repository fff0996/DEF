# CLOSHA 3.0 CNV 배포 (2026-11-23)

`Somatic_Copy_Number_Variation_Pipeline`의 포탈 공개 배포입니다. **공개 시점이므로 모든 모듈을 1.0으로 냅니다**(사용자 결정, 2026-11-23). 공개 전 등록(`release/CLOSHA3/CNV/2026-11-18/`) 뒤 예제 데이터(PRJNA1087680 조기 발병 HR+ 유방암 종양-혈액 WES 10쌍)를 CLOSHA에서 끝까지 돌리며 찾은 문제를 cnvkit_call에서 고쳤고, 원고와 그림을 이 예제 결과로 바꿨습니다. 이 폴더는 배포 시점의 기록이므로 **배포 후에는 고치지 않습니다.** 다음 배포는 새 날짜 폴더로 만듭니다.

## 배포 스크립트

네 모듈 모두 1.0입니다. cnvkit_call은 작업 파일 1.3을 버전 블록 없이 1.0 이름으로 냅니다(다른 1.0 스크립트처럼 버전 블록 없음). 나머지 셋은 작업 파일과 같습니다.

| 모듈 | 배포 파일 | CLOSHA 2.0 | 작업 파일(내용 출처) | 실행 이미지 | 등록 자원 |
|---|---|---|---|---|---|
| cnvkit_reference | `cnvkit_reference.1.0.py` | (3.0 신규) | `scripts/CNV/cnvkit_reference.1.0.py` | bx_cnvkit 1.0 | 4코어, 16GB |
| cnv_facets | `cnv_facets.1.0.R` | (3.0 신규) | `scripts/CNV/cnv_facets.1.0.R` | bx_facets 1.0 | 4코어, 32GB |
| cnvkit_call | `cnvkit_call.1.0.py` | (3.0 신규) | `scripts/CNV/cnvkit_call.1.3.py` | bx_cnvkit 1.0 | 4코어, 16GB |
| cnv_summary | `cnv_summary.1.0.py` | (3.0 신규) | `scripts/CNV/cnv_summary.1.0.py` | bx_cnvkit 1.0 | 1코어, 8GB |

- 이미지는 바뀌지 않았습니다. **cnv_facets만 bx_facets 이미지**입니다.
- 작업 번호와 배포 번호: 작업 1.2(판정·오류 수정)는 CLOSHA에서 한 번 돌렸고, 작업 1.3(그림)이 최종입니다. 작업 번호는 배포 파일에 나타나지 않습니다.

## cnvkit_call: 2026-11-18 등록본(작업 1.1) 이후 고친 것 (작업 1.2, 1.3)

- **판정:** 여성 샘플(Sex female 또는 커버리지로 female 추정)은 chrY를 빼고 판정합니다. 1.0은 여성 chrY의 잘못 정렬된 read를 DEEPDEL·AMP로 판정해 코호트 빈도 그림에 chrY 소실이 거의 100%로 나왔습니다.
- **판정:** FACETS가 "Low purity" 경고를 단 샘플은 순도 보정 없이 CNVkit 기본(threshold) 방식으로 판정하고 Note에 남깁니다. 예제의 순도 0.23 샘플에서 chr19 전체가 DEEPDEL(유전자 665개)로 부풀려졌던 문제입니다.
- **오류:** 시작할 때 `cnvkit.py`(cbs면 `Rscript`)를 확인합니다(1.0은 Python traceback). BAM을 못 찾거나 둘 이상이면 stderr 마지막 줄에 샘플 ID를 다시 씁니다(CLOSHA stderr 창은 마지막 줄만 보임).
- **그림:** 유전자 이름을 데이터 위 한 줄에 겹치지 않게 놓고 선으로 잇습니다(1.0은 가까운 이름이 쌓이고 범례를 덮음). y축은 bin 1–99 백분위 기준, 10 bin 미만 구간은 범위에서 제외, -3.5..4.5 안.

## 원고와 그림

- 모듈 원고: 결과 그림 18장과 레전드를 PRJNA1087680 예제(샘플별 그림 P08_T)로 교체, 업로드 목록 표 추가, 개념도 4장을 CC BY 논문 그림 리터치로 교체(CNVkit, HATCHet, CNApp), 카테고리(Preprocessing/Reference_Building, Calling/CNV_Calling 신규), 샘플시트 포탈 칸 형식(bullet), 스크립트 예제에 선택 인자 예시 값, cnv_summary 주석 표 예시(`tools/cnv/prjna1087680_sample_info.csv`).
- 파이프라인 원고: 대표 이미지 = `cnv_summary_result_3.png`(위치별 gain·loss 빈도). 분석 개념 그림은 TITAN(Genome Res 2014, CC BY) Fig. 2A, B를 리터치해 교체했습니다.
- `portal_images/`와 `portal_images.zip`: 포탈에 올릴 PNG(모듈별 개념도 4장, 결과 18장, 파이프라인 노선도·개념도).

## 만든 방법과 확인

- `build_release.py`가 작업 파일을 복사하고(cnvkit_call은 버전 블록 교체·이름 바꿈) 원고·포탈 이미지·파이프라인 그림을 복사하며 `portal_images.zip`을 만듭니다.
- `python3 tools/check_release.py release/CLOSHA3/CNV/2026-11-23`: 4개 모두 일치.
- cnvkit_call 작업 1.2/1.3: 예제 결과(CLOSHA 2026-11-22)의 CNVkit batch 출력과 같은 CNVkit 0.9.14로 판정 이후 단계를 실행해 확인(10샘플, chrY 행 0, 판정은 CLOSHA 1.2 결과와 동일), 강제 실패(필수 인자 누락, cnvkit.py 없음, BAM 없음, 도구 실패) 확인. 실행 이미지 안에서는 돌리지 않았고, CLOSHA에서 사용자가 1.2와 1.3을 예제로 실행해 완료했습니다(2026-11-22/23).

## 알려진 한계 (다음 작업)

- CNVkit 정수 복제수는 배수성 2를 가정해, WGD 종양(예제 P08_T)에서 FACETS와 일치율이 낮습니다(0.41).
- 예제 순도가 낮아(FFPE, 대부분 0.2–0.3) 코호트 그림이 옅습니다. 돌연변이 MAF가 공개된 피부 편평상피암 12쌍(PRJNA743078, `tools/cnv/fetch_prjna743078_pairs.sh`)으로 cnv_summary 예제를 바꾸는 작업을 시작했습니다.
