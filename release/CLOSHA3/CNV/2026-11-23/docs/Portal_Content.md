# CNV 모듈 포탈 등록 콘텐츠

KOBIC 포탈의 "파이프라인 모듈" 등록 화면에 들어갈 모듈별 원고입니다. 항목 순서는 등록 화면을 따릅니다. 인자 정의는 `docs/CNV/modules/Registration.md`와 같습니다. 작성 방법은 `docs/CLOSHA_Portal_Guide_v1.md`를 따릅니다.

등록 화면 공통 안내:
- 모든 스크립트는 `key=value` 형식 인자를 받습니다. 등록 화면의 Name은 인자 이름, Value는 기본값입니다.
- 필수(Required) 입력·출력은 Value가 비어 있으면 포탈에 등록되지 않으므로 예시 경로(`/data/…`, `/ref/…`)를 넣었습니다. 기본값이 아니며, 실행할 때 캔버스에서 실제 경로로 바꿉니다. 예시 경로가 그대로 넘어가면 스크립트가 "not found"로 멈춥니다.
- 스레드 수 옵션(`threads`)은 포탈에 등록하지 않습니다. 실행 환경의 Processor Core 선택이 곧 스레드 수입니다(스크립트가 `auto`로 할당된 코어 수를 읽습니다).
- 선택(Optional) 입력은 빈 값이 "사용 안 함"입니다. 경로를 넣어 두면 그 경로를 실제로 찾으므로 Value를 비워 둡니다.
- 스크립트 사용 예제는 포탈에 등록하는 인자를 선택 인자까지 모두 적었습니다(threads는 등록하지 않으므로 뺌). 기본값이 있는 옵션은 기본값으로, 기본값이 빈 선택 인자는 예시 값으로 적었습니다. 예시 값은 사람 GRCh38 WES 기준입니다. 예시 값이 든 선택 인자(access_bed, bam_suffix, sample_data, maf, cytoband 등)는 해당 파일이 없거나 쓰지 않을 때 비워 둡니다. bam_suffix=_marked.bam은 GATK_MarkDuplicates 결과(<이름>_marked.bam)만 고르는 예입니다.
- 포탈 등록 화면의 기반 이미지 출처(Bootstrap) 칸은 `Apptainer`입니다(작업이 SIF로 실행되므로). 모듈별 "실행 이미지" 절의 DEF Bootstrap(`docker`)은 이미지를 만들 때 쓴 DEF 파일의 값이라 다릅니다. 기반 이미지(From)는 모든 모듈이 Rocky Linux 9.8(`rockylinux/rockylinux:9.8.20260525.0`)입니다.
- CNV 파이프라인은 CLOSHA 3.0에서 처음 배포합니다(2026-11-18, 모든 모듈 1.0). 2026-11-23 배포에서 cnvkit_call만 1.1로 올렸습니다(여성 chrY 제외, FACETS "Low purity" 경고 샘플은 순도 보정 안 함, 그림 개선). 나머지 모듈은 1.0 그대로입니다.
- 모든 모듈은 `output_dir/logs/`에 실행 로그(`.log`)와 오류 로그(`.error.log`)를 남기고, 실행할 때마다 `output_dir`에서 `logs/`를 뺀 나머지를 지웁니다.
- 카테고리: 대분류 = 분석 단계, 중분류 = 구체적 작업이라는 규칙(`docs/CLOSHA_Portal_Guide_v1.md` 5.2)에 따라 모듈의 목적대로 나눴습니다(2026-11-22 결정). cnv_facets와 cnvkit_call은 분절마다 복제수와 LOH를 판정하므로 Calling / CNV_Calling(신규, Peak_Calling 옆)입니다. cnvkit_reference는 판정을 하지 않고 정상 시료로 bin과 기준 커버리지(reference.cnn)를 만드는 준비 단계라 Preprocessing / Reference_Building(신규)입니다. 기존 Normalization은 데이터를 정규화해 넘기는 칸이고(종양 커버리지 정규화는 cnvkit_call 안에서 함), Data_Preparation은 분석 대상 데이터를 다듬는 칸이라 맞지 않습니다. cnv_summary는 새로 판정하지 않고 코호트 통계와 그림·표를 만드는 모듈이라 기존 Statistics_and_Visualization / Genomic_Visualization에 둡니다.


### 결과 그림 업로드 목록 (포탈 "주요 결과 이미지", 18장)
올릴 파일은 모두 `D:\CNV_release_2026-11-23\portal_images\` 아래 모듈 폴더에 있습니다(같은 파일이 저장소 `docs/CNV/modules/figures/` 아래에도 있음). 원본은 예제 실행(PRJNA1087680, 2026-11-22 CLOSHA)의 각 모듈 출력 폴더 파일이고, 샘플별 그림은 P08_T입니다. 표 그림 2장은 `make_result_tables.py`로 TSV에서 그렸습니다.

| 모듈 | 항목 | 올릴 파일 | 원본(모듈 output 기준) |
|---|---|---|---|
| cnvkit_reference | 결과 1 | `D:\CNV_release_2026-11-23\portal_images\cnvkit_reference\cnvkit_reference_result_1.png` | `03_qc/normal_qc.tsv (표 그림)` |
| cnv_facets | 결과 1 | `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_1.png` | `03_plots/P08_T.allele_specific.png` |
| cnv_facets | 결과 2 | `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_2.png` | `03_plots/P08_T.facets_cncf.png` |
| cnv_facets | 결과 3 | `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_3.png` | `03_plots/P08_T.baf.png` |
| cnv_facets | 결과 4 | `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_4.png` | `04_summary/facets_summary.tsv (표 그림)` |
| cnvkit_call | 결과 1 | `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_1.png` | `04_plots/P08_T.genome_profile.png` |
| cnvkit_call | 결과 2 | `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_2.png` | `04_plots/P08_T.focal_genes.png` |
| cnvkit_call | 결과 3 | `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_3.png` | `04_plots/P08_T.chromosomes.png` |
| cnvkit_call | 결과 4 | `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_4.png` | `04_plots/P08_T.chromosome_diagram.png` |
| cnvkit_call | 결과 5 | `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_5.png` | `04_plots/P08_T.cn_state_hist.png` |
| cnvkit_call | 결과 6 | `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_6.png` | `04_plots/P08_T.qc.png` |
| cnv_summary | 결과 1 | `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_1.png` | `03_plots/gene_oncoprint.png` |
| cnv_summary | 결과 2 | `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_2.png` | `03_plots/cohort_heatmap.png` |
| cnv_summary | 결과 3 | `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_3.png` | `03_plots/frequency.png` |
| cnv_summary | 결과 4 | `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_4.png` | `03_plots/arm_heatmap.png` |
| cnv_summary | 결과 5 | `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_5.png` | `03_plots/purity_ploidy.png` |
| cnv_summary | 결과 6 | `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_6.png` | `03_plots/instability.png` |
| cnv_summary | 결과 7 | `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_7.png` | `03_plots/concordance.png` |

---

## 1. cnvkit_reference

### 기본 정보
| 항목 | 국문 | 영문 |
|---|---|---|
| 모듈명 | cnvkit_reference | cnvkit_reference |
| 서브 타이틀 | 정상 시료 복제수 기준 만들기 | Copy-number reference from normal samples |
| 버전 | 1.0 | |
| 카테고리 대분류 | Preprocessing | Preprocessing |
| 카테고리 중분류 | Reference_Building (신규) | Reference_Building (new) |
| 태그 | CNV, copy number, CNVkit, reference, WES, WGS, targeted panel | |
| 레퍼런스 URL | https://cnvkit.readthedocs.io/ | |
| 컨테이너 이미지 | bx_cnvkit.1.0 | |
| 실행 스크립트 파일 | cnvkit_reference.1.0.py | |
| Processor Core | 4코어, 메모리 16GB | 4 cores, 16 GB of memory |

### 실행 이미지
이미지: bx_cnvkit 1.0

| 항목 / Item | 값 / Value |
|---|---|
| DEF 파일 | `defs/CNV/bx_cnvkit.1.0.def` |
| DEF Bootstrap | `docker` |
| DEF From | Rocky Linux 9.8 (`rockylinux/rockylinux:9.8.20260525.0`) |
| conda 설치 도구 / installer | Miniforge3 26.7.2-0 (conda-forge, bioconda) |

| 분석도구 | 버전 | 홈페이지 |
|---|---|---|
| CNVkit | 0.9.14 | https://cnvkit.readthedocs.io/ |
| Python | 3.12.15 | https://www.python.org/ |
| R | 4.5.3 | https://www.r-project.org/ |
| DNAcopy | 1.86.0 | https://bioconductor.org/packages/DNAcopy/ |
| SAMtools | 1.22.1 | https://www.htslib.org/ |
| pandas | 3.0.6 | https://pandas.pydata.org/ |
| NumPy | 2.5.4 | https://numpy.org/ |
| SciPy | 1.18.1 | https://scipy.org/ |
| Matplotlib | 3.11.2 | https://matplotlib.org/ |
| UCSC cytoBand (hg38, hg19) | - | https://hgdownload.soe.ucsc.edu/ |

- **태그(키워드):** copy number variation, somatic CNV, CNVkit, cohort summary
- **내용(국문):** 종양 시료의 체세포 복제수 변이(CNV)를 CNVkit으로 분석하는 실행 환경입니다. 정상 시료로 기준을 만들고, 종양의 커버리지를 보정·분절·판정하며, 샘플별 그림과 코호트 그림, HTML 리포트를 만듭니다. 염색체 팔 경계를 위한 UCSC cytoband 표(hg38, hg19)가 들어 있어 실행 중 인터넷을 쓰지 않습니다.
- **내용(영문):** Runtime environment for somatic copy-number variation (CNV) analysis of tumor samples with CNVkit. It builds a reference from normal samples, corrects, segments and calls tumor coverage, and draws per-sample and cohort figures with an HTML report. UCSC cytoband tables (hg38, hg19) for chromosome arms are bundled, so no internet access is needed at run time.

### 내용(국문)
정상 시료의 BAM에서 커버리지를 구해 CNVkit 기준(reference.cnn)을 만듭니다. 종양의 커버리지를 이 기준과 비교해야 시퀀싱 깊이, GC 함량, 캡처 효율 차이를 빼고 복제수 변화만 볼 수 있습니다.
- WES·캡처 패널(hybrid)은 타깃 영역과 그 사이의 반타깃(off-target) 영역을 bin으로 나누고, WGS는 유전체 전체를, 앰플리콘은 타깃만 bin으로 나눕니다.
- 샘플 시트의 `NormalID`에 적힌 정상 시료를 모두 모아 기준 하나를 만듭니다. 정상 시료가 없으면 모든 bin의 기대값이 같은 flat 기준을 만듭니다(종양만 분석).
- 정상 시료마다 기준 대비 편차(노이즈)를 계산한 QC 표를 만들어, 기준에 넣기 부적절한 정상 시료를 찾을 수 있습니다.
- 결과 폴더는 cnvkit_call 모듈의 기준 폴더(`reference_dir`)로 씁니다.

### 내용(영문)
Builds a CNVkit copy-number reference (reference.cnn) from the coverage of normal BAM files. Comparing tumor coverage with this reference removes differences in sequencing depth, GC content and capture efficiency, so that only copy-number changes remain.
- For WES and capture panels (hybrid), targets and the off-target regions between them are split into bins; WGS uses the whole genome and amplicon panels use the targets only.
- All normal samples named in the `NormalID` column of the sample sheet are pooled into one reference. Without normal samples a flat reference with the same expected coverage in every bin is built (tumor-only analysis).
- A QC table gives the noise of each normal against the reference, so normals unfit for the reference can be found.
- The output folder is the reference folder (`reference_dir`) of the cnvkit_call module.

### 입출력 / 파라미터
| 탭 | 필수 | 형식 | Name | Value | Description | English Description |
|---|---|---|---|---|---|---|
| Input | Required | Directory | input_dir | /data/bam | 정렬·중복 표시를 마친 BAM과 인덱스(.bai) 폴더(하위 폴더 포함). 파일 이름이 샘플 ID로 시작해야 함 | Folder of coordinate-sorted, duplicate-marked BAM files with .bai indexes (subfolders included); file names start with the sample ID |
| Input | Required | File | sample_data | /data/sample_data.csv | 샘플 시트(CSV). 열: SampleID(종양), NormalID(짝 정상, 종양만이면 빈칸), Sex(선택). NormalID가 모두 비면 flat 기준 | Sample sheet (CSV) with SampleID (tumor), NormalID (matched normal; empty for tumor-only), and optional Sex. All NormalID empty gives a flat reference |
| Input | Required | File | genome_fasta | /ref/GRCh38.fa | BAM 정렬에 쓴 참조 FASTA. 같은 폴더에 .fai가 있어야 함 | Reference FASTA used for the alignment, with its .fai index beside it |
| Output | Required | Directory | output_dir | /data/cnvkit_reference | 결과 폴더(01_reference/reference.cnn, 타깃·반타깃 BED, 02_normal_coverage/, 03_qc/normal_qc.tsv, 04_metadata/reference_info.tsv) | Output folder (01_reference/reference.cnn, target and antitarget BED, 02_normal_coverage/, 03_qc/normal_qc.tsv, 04_metadata/reference_info.tsv) |
| Option | Optional | List | seq_method | hybrid | 시퀀싱 방식. hybrid = WES·캡처 패널, wgs = 전장 유전체, amplicon = 앰플리콘 패널 | Sequencing type: hybrid = WES or capture panel, wgs = whole genome, amplicon = amplicon panel |
| Input | Optional | File | targets_bed | | 캡처 타깃 BED. hybrid, amplicon이면 필수. wgs에서 비우면 유전체 전체 분석 | Capture target BED; required for hybrid and amplicon. Empty with wgs: the whole genome |
| Input | Optional | File | annotation | | UCSC refFlat 유전자 주석. bin에 유전자 이름을 붙임. 비우면 유전자 이름이 없어 유전자별 표와 유전자 표시가 빔 | UCSC refFlat gene annotation that labels bins with gene names. Empty: no gene names, so gene tables and gene labels stay empty |
| Input | Optional | File | access_bed | | 접근 가능 영역 BED. 비우면 genome_fasta에서 N 구간을 빼고 만듦 | Accessible regions (BED). Empty: computed from genome_fasta without runs of N |
| Option | Optional | String | target_avg_size | auto | 타깃 bin 평균 크기(bp). auto = CNVkit이 정함(wgs는 정상 BAM 깊이로 계산) | Average target bin size (bp); auto lets CNVkit choose (from normal depth for wgs) |
| Option | Optional | String | antitarget_avg_size | auto | 반타깃 bin 평균 크기(bp, hybrid만). auto = CNVkit 기본값 | Average off-target bin size (bp, hybrid only); auto uses the CNVkit default |
| Option | Optional | String | bam_suffix | | 이름이 이 글자로 끝나는 BAM만 사용(예: _marked.bam). 비우면 폴더의 모든 BAM | Only BAM files whose name ends with this text (for example _marked.bam). Empty: every BAM in the folder |

### 샘플시트
| 칸 | 국문 | 영문 |
|---|---|---|
| 샘플시트 제목 | 종양-정상 쌍 샘플 정보 | Tumor-normal sample sheet |
| 샘플시트 예시 제목 | sample_data.csv | |

샘플시트 본문(국문):
한 행에 종양 시료 하나를 적은 CSV 표이며, 첫 행은 열 이름입니다. ID에는 영문, 숫자, 점(.), 밑줄(_), 하이픈(-)만 씁니다.
- SampleID (필수): 종양 시료 ID입니다. BAM 파일 이름이 이 ID로 시작해야 합니다.
- NormalID (필수 열): 짝 정상 시료 ID입니다. 이 모듈은 NormalID에 적힌 서로 다른 정상 시료들로 기준을 만들고, 모든 행이 비어 있으면(종양 단독 분석) 균일한 flat 기준을 만듭니다.
- Sex (선택): female 또는 male(f, m도 가능)입니다. 이 모듈은 값의 형식만 확인하고, 성염색체 판정은 cnvkit_call에서 합니다.

cnvkit_reference, cnv_facets, cnvkit_call에 같은 파일을 씁니다.

샘플시트 본문(영문):
A CSV table with one tumor sample per row and column names in the first row. IDs use letters, digits, dot (.), underscore (_) and hyphen (-) only.
- SampleID (required): tumor sample ID; the BAM file name must start with it.
- NormalID (required column): ID of the matched normal. This module builds the reference from the distinct normals in NormalID; when every row is empty (tumor-only analysis) it builds a uniform flat reference.
- Sex (optional): female or male (f or m also accepted). This module only checks the value; cnvkit_call uses it for the sex chromosomes.

The same file is used by cnvkit_reference, cnv_facets and cnvkit_call.

샘플시트 예시 본문:
```
SampleID,NormalID,Sex
P01_T,P01_N,female
P02_T,P02_N,female
P03_T,P03_N,female
P04_T,P04_N,female
P05_T,P05_N,female
P06_T,P06_N,female
P07_T,P07_N,female
P08_T,P08_N,female
P09_T,P09_N,female
P10_T,P10_N,female
```

### 주요 사항
| 국문 | 영문 |
|---|---|
| 정상 시료는 종양과 같은 캡처 키트, 같은 참조 유전체로 시퀀싱·정렬한 것이어야 합니다. 다른 키트의 정상 시료를 섞으면 기준 노이즈가 커집니다. | Normal samples must use the same capture kit and reference genome as the tumors; mixing normals from other kits makes the reference noisy. |
| hybrid와 amplicon은 targets_bed가 없으면 멈춥니다. 키트 제조사가 준 BED를 BAM과 같은 염색체 이름(chr1 또는 1)으로 맞춰 주세요. | hybrid and amplicon stop without targets_bed. Use the BED from the kit vendor with the same chromosome names as the BAM files (chr1 or 1). |
| 정상 시료가 없으면 flat 기준으로 분석합니다. 이때 복제수 비는 균일한 기대값에 대한 값이라 노이즈가 크고, 캡처 효율 차이가 변화처럼 보일 수 있습니다. | Without normal samples a flat reference is used; copy ratios are then relative to a uniform expectation, are noisier, and capture bias can look like copy changes. |
| `03_qc/normal_qc.tsv`에서 다른 정상보다 노이즈가 크게 높은 시료는 샘플 시트에서 빼고 다시 실행하는 것을 권장합니다. | Normals with much higher noise than the others in `03_qc/normal_qc.tsv` are best removed from the sample sheet before rerunning. |
| annotation을 비우면 bin에 유전자 이름이 붙지 않아, 이후 유전자별 표(genes.tsv)와 관심 유전자 그림이 비게 됩니다. | Without annotation, bins carry no gene names, so the later gene tables (genes.tsv) and gene-of-interest plots stay empty. |

### 분석 개념 이미지
그림: `docs/CNV/modules/figures/module_concepts/cnvkit_reference_concept.png`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_reference\cnvkit_reference_concept.png`**

- 레전드(국문): **그림. 정상 시료로 복제수 기준 만들기.** ① 유전체 FASTA에서 N 구간을 뺀 접근 가능 영역을 구하고, 캡처 타깃(targets_bed) 사이 공간을 off-target bin으로 나눕니다. bin은 캡처 키트마다 한 번 만들면 됩니다. seq_method가 wgs이면 유전체 전체를, amplicon이면 타깃만 씁니다. ② 정상 시료 BAM마다 target·off-target bin의 read 수를 셉니다. ③ 정상 시료들의 bin 커버리지를 유전체의 GC·반복 서열 정보와 합쳐 bin마다 기대 깊이와 퍼짐을 담은 reference.cnn을 만들고 cnvkit_call에 넘깁니다. 정상 시료마다 기준 대비 노이즈를 normal_qc.tsv에 적습니다. 정상 시료가 없으면 균일한 flat 기준을 만듭니다. 색은 파일의 역할(입력, 중간, 출력)입니다. Talevich E. et al., PLoS Comput Biol 12, e1004873 (2016), Fig. 1을 수정(CC BY 4.0).
- 레전드(영문): **Figure. Building a copy-number reference from normal samples.** (1) Accessible regions are taken from the genome FASTA without runs of N, and the space between the capture targets (targets_bed) is divided into off-target bins; the bins are made once per capture kit. With seq_method wgs the whole genome is used, with amplicon the targets only. (2) Reads are counted in the target and off-target bins of each normal BAM. (3) The bin coverages of the normals are combined with the GC and repeat content of the genome into reference.cnn, which holds the expected depth and spread of every bin and goes to cnvkit_call. The noise of each normal against the reference is written to normal_qc.tsv. Without normals a uniform flat reference is built. Colours show the role of each file (input, intermediate, output). Adapted from Talevich E. et al., PLoS Comput Biol 12, e1004873 (2016), Fig. 1 (CC BY 4.0).
- 출처: Talevich E, Shain AH, Botton T, Bastian BC. CNVkit: Genome-Wide Copy Number Detection and Visualization from Targeted DNA Sequencing. *PLoS Comput Biol* 12, e1004873 (2016). https://doi.org/10.1371/journal.pcbi.1004873, Fig. 1(오른쪽, Initial configuration)을 수정. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

### 스크립트 사용 예제
```
python cnvkit_reference.1.0.py \
  input_dir=/data/bam \
  sample_data=/data/sample_data.csv \
  genome_fasta=/ref/GRCh38.fa \
  output_dir=/data/cnvkit_reference \
  seq_method=hybrid \
  targets_bed=/ref/exome_targets.bed \
  annotation=/ref/refFlat.txt \
  access_bed=/ref/access.hg38.bed \
  target_avg_size=auto \
  antitarget_avg_size=auto \
  bam_suffix=_marked.bam
```

### 주요 결과 이미지
예시 데이터는 PRJNA1087680의 조기 발병 HR+ 유방암 환자 10명(23~49세)의 종양(FFPE)-혈액 WES 쌍입니다(IDT xGen Exome Research Panel v1.0, 각 FASTQ의 앞 2천만 read 쌍). CLOSHA에서 fastp, bwa_mem(Broad GRCh38), SAMtools_sort, GATK_MarkDuplicates로 만든 BAM을 썼고, 타깃은 xGen v1.0 BED를 hg38로 옮긴 것, SNP 위치는 dbSNP b151 common입니다.

The example data are tumor (FFPE) and blood WES pairs of 10 patients with early-onset HR+ breast cancer (age 23-49) from PRJNA1087680 (IDT xGen Exome Research Panel v1.0, first 20 million read pairs of each FASTQ). BAMs were made on CLOSHA with fastp, bwa_mem (Broad GRCh38), SAMtools_sort and GATK_MarkDuplicates; targets are the xGen v1.0 BED lifted to hg38, SNP sites dbSNP b151 common.

**결과 1. 정상 시료 QC 표**
- 결과 파일: `03_qc/normal_qc.tsv` (이 모듈은 그림을 만들지 않으므로 표를 그림으로 만들었습니다, `make_result_tables.py`)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_reference\cnvkit_reference_result_1.png`** (원본: `cnvkit_reference/output/03_qc/normal_qc.tsv`)

그림: `docs/CNV/modules/figures/results/cnvkit_reference_result_1.png`

- 레전드(국문): **기준에 넣은 정상 시료의 노이즈.** 정상 시료마다 bin 수(Bins), 기준 대비 bin log2 비의 퍼짐(MAD, IQR, SD)과 상태(Status)를 보여 줍니다. 값이 낮을수록 노이즈가 적고, 다른 시료보다 크게 높은 시료는 기준에서 빼는 것이 좋습니다. 예시 데이터에서는 혈액 10개로 기준을 만들었고(target bin 203,388개, off-target bin 39,854개), MAD가 0.24~0.29로 고르게 모여 뺄 시료가 없었습니다. SD가 0.45~1.67로 큰 것은 read가 아주 적은 off-target bin 때문이며(off-target bin의 퍼짐이 target bin의 약 6배), MAD로 비교하는 것이 맞습니다.
- 레전드(영문): **Noise of the normal samples in the reference.** For each normal: number of bins (Bins), spread of bin log2 ratios against the reference (MAD, IQR, SD), and status. Lower values mean less noise; a normal much noisier than the others is best left out. In the example data the reference was built from 10 blood samples (203,388 target and 39,854 off-target bins); the MAD ranged 0.24-0.29 with no outlier. The large SD (0.45-1.67) comes from off-target bins with very few reads (about six times the spread of target bins), so the MAD is the measure to compare.

---

## 2. cnv_facets

### 기본 정보
| 항목 | 국문 | 영문 |
|---|---|---|
| 모듈명 | cnv_facets | cnv_facets |
| 서브 타이틀 | 순도·배수성·대립유전자별 복제수 추정 | Purity, ploidy and allele-specific copy number |
| 버전 | 1.0 | |
| 카테고리 대분류 | Calling | Calling |
| 카테고리 중분류 | CNV_Calling (신규) | CNV_Calling (new) |
| 태그 | CNV, FACETS, tumor purity, ploidy, LOH, allele-specific copy number | |
| 레퍼런스 URL | https://github.com/mskcc/facets | |
| 컨테이너 이미지 | bx_facets.1.0 | |
| 실행 스크립트 파일 | cnv_facets.1.0.R | |
| Processor Core | 4코어(쌍을 동시에 처리), 메모리 32GB | 4 cores (pairs run in parallel), 32 GB of memory |

### 실행 이미지
이미지: bx_facets 1.0

| 항목 / Item | 값 / Value |
|---|---|
| DEF 파일 | `defs/CNV/bx_facets.1.0.def` |
| DEF Bootstrap | `docker` |
| DEF From | Rocky Linux 9.8 (`rockylinux/rockylinux:9.8.20260525.0`) |
| conda 설치 도구 / installer | Miniforge3 26.7.2-0 (conda-forge, bioconda) |

| 분석도구 | 버전 | 홈페이지 |
|---|---|---|
| FACETS | 0.6.2 | https://github.com/mskcc/facets |
| snp-pileup | 0.6.2 | https://github.com/mskcc/facets |
| R | 4.4.3 | https://www.r-project.org/ |
| HTSlib | 1.24 | https://www.htslib.org/ |

- **태그(키워드):** tumor purity, ploidy, LOH, FACETS
- **내용(국문):** 종양-정상 쌍에서 FACETS로 종양 순도, 배수성, 대립유전자별 복제수(LOH 포함)를 추정하는 실행 환경입니다. snp-pileup으로 SNP 위치의 read 수를 세고, FACETS로 분절과 적합을 합니다. FACETS가 R 4.4까지만 지원해 CNVkit 이미지와 나눴습니다.
- **내용(영문):** Runtime environment for estimating tumor purity, ploidy and allele-specific copy number (including LOH) from tumor-normal pairs with FACETS. snp-pileup counts reads at SNP sites and FACETS segments and fits them. It is separate from the CNVkit image because FACETS supports R up to 4.4.

### 내용(국문)
종양-정상 쌍에서 종양 순도(종양 세포 비율), 배수성(평균 복제수), 구간별 총 복제수와 작은 쪽 대립유전자 복제수를 추정합니다. 순도와 배수성을 알아야 read 깊이의 비를 정수 복제수로 바꿀 수 있고, 작은 쪽 복제수가 0인 구간이 이형접합성 소실(LOH)입니다.
- snp-pileup으로 일반 SNP 위치마다 종양과 정상의 기준·변이 read 수를 셉니다.
- FACETS가 깊이 비(log ratio)와 대립유전자 불균형(BAF)을 함께 분절하고, 순도·배수성과 구간별 복제수를 맞춥니다(EM 적합).
- 샘플별로 FACETS 4단 그림, 대립유전자별 복제수 그림, BAF 그림과 순도·배수성 요약표를 만듭니다.
- 결과 폴더는 cnvkit_call의 `facets_dir`로 써서 CNVkit 결과를 순도·배수성으로 보정하고, cnv_summary의 `facets_dir`로 써서 LOH와 WGD를 요약합니다.

### 내용(영문)
Estimates tumor purity (the fraction of tumor cells), ploidy (the mean copy number), and per segment the total and minor allele copy number from tumor-normal pairs. Purity and ploidy turn depth ratios into integer copy numbers, and segments with a minor copy number of 0 show loss of heterozygosity (LOH).
- snp-pileup counts reference and alternate reads of the tumor and the normal at common SNP sites.
- FACETS segments the depth ratio (log ratio) and allelic imbalance (BAF) jointly and fits purity, ploidy and the copy number of each segment (EM fit).
- Each sample gets the FACETS four-panel plot, an allele-specific copy-number plot, a BAF plot, and a purity and ploidy summary.
- The output folder is the `facets_dir` of cnvkit_call (purity and ploidy correction of the CNVkit result) and of cnv_summary (LOH and WGD summary).

### 입출력 / 파라미터
| 탭 | 필수 | 형식 | Name | Value | Description | English Description |
|---|---|---|---|---|---|---|
| Input | Required | Directory | input_dir | /data/bam | 정렬·중복 표시를 마친 BAM과 인덱스(.bai) 폴더(하위 폴더 포함). 파일 이름이 샘플 ID로 시작해야 함 | Folder of coordinate-sorted, duplicate-marked BAM files with .bai indexes (subfolders included); file names start with the sample ID |
| Input | Required | File | sample_data | /data/sample_data.csv | 샘플 시트(CSV). 열: SampleID(종양), NormalID(짝 정상). NormalID가 빈 행은 건너뜀(모두 비면 FACETS 생략) | Sample sheet (CSV) with SampleID (tumor) and NormalID (matched normal); rows without NormalID are skipped (all empty: FACETS is skipped) |
| Input | Required | File | snp_vcf | /ref/dbsnp_common.vcf.gz | 일반 생식세포 SNP 위치 VCF(dbSNP common 등, bgzip 또는 일반 VCF). 염색체 이름이 BAM과 같아야 함 | Common germline SNP sites (VCF, for example dbSNP common; bgzip or plain), with the same chromosome names as the BAM files |
| Output | Required | Directory | output_dir | /data/cnv_facets | 결과 폴더(01_pileup/, 02_segments/<SampleID>.facets_segments.tsv, 03_plots/, 04_summary/facets_summary.tsv) | Output folder (01_pileup/, 02_segments/<SampleID>.facets_segments.tsv, 03_plots/, 04_summary/facets_summary.tsv) |
| Option | Optional | List | genome | hg38 | 유전체 버전(hg38, hg19) | Genome build (hg38, hg19) |
| Option | Optional | Integer | cval | 150 | 본 분절 임계값. 클수록 구간이 적고 굵어짐 | Critical value of the main segmentation; larger gives fewer, longer segments |
| Option | Optional | Integer | pre_cval | 25 | 전처리 분절 임계값(2배체 기준 찾기용) | Critical value of the pre-processing segmentation (finds the diploid level) |
| Option | Optional | Integer | ndepth | 35 | SNP를 쓰는 최소 정상 깊이 | Minimum normal depth for a SNP to be used |
| Option | Optional | Integer | snp_nbhd | 250 | 가까운 SNP를 솎는 창(bp). WES 250, WGS 1000 권장 | SNP thinning window (bp); 250 for WES, 1000 for WGS |
| Option | Optional | Integer | min_map_q | 15 | snp-pileup 최소 mapping quality | Minimum mapping quality in snp-pileup |
| Option | Optional | Integer | min_base_q | 20 | snp-pileup 최소 base quality | Minimum base quality in snp-pileup |
| Option | Optional | Integer | pseudo_snps | 100 | N bp마다 가짜 SNP를 넣어 SNP 사이 커버리지도 셈 | A pseudo SNP every N bp so coverage between SNPs is counted |
| Option | Optional | Float | min_purity | 0.2 | 이보다 낮거나 정할 수 없는 순도는 low_purity 상태로 기록 | Purity below this (or undetermined) gets the status low_purity |
| Option | Optional | Integer | seed | 1234 | 난수 시드(FACETS가 SNP를 무작위로 솎으므로 결과 재현용) | Random seed (FACETS thins SNPs at random) |
| Option | Optional | String | bam_suffix | | 이름이 이 글자로 끝나는 BAM만 사용(예: _marked.bam). 비우면 폴더의 모든 BAM | Only BAM files whose name ends with this text (for example _marked.bam). Empty: every BAM in the folder |

### 샘플시트
| 칸 | 국문 | 영문 |
|---|---|---|
| 샘플시트 제목 | 종양-정상 쌍 샘플 정보 | Tumor-normal sample sheet |
| 샘플시트 예시 제목 | sample_data.csv | |

샘플시트 본문(국문):
한 행에 종양 시료 하나를 적은 CSV 표이며, 첫 행은 열 이름입니다. ID에는 영문, 숫자, 점(.), 밑줄(_), 하이픈(-)만 씁니다.
- SampleID (필수): 종양 시료 ID입니다. BAM 파일 이름이 이 ID로 시작해야 합니다.
- NormalID (필수 열): 짝 정상 시료 ID입니다. FACETS는 짝 정상이 있어야 하므로 NormalID가 빈 행은 건너뜁니다. 모든 행이 비어 있으면(종양 단독 분석) 헤더만 있는 요약표를 쓰고 정상 종료합니다.
- Sex (선택): 이 모듈은 쓰지 않습니다.

cnvkit_reference, cnv_facets, cnvkit_call에 같은 파일을 씁니다.

샘플시트 본문(영문):
A CSV table with one tumor sample per row and column names in the first row. IDs use letters, digits, dot (.), underscore (_) and hyphen (-) only.
- SampleID (required): tumor sample ID; the BAM file name must start with it.
- NormalID (required column): ID of the matched normal. FACETS needs a matched normal, so rows without NormalID are skipped; when every row is empty (tumor-only analysis) the module writes a summary with the header only and exits normally.
- Sex (optional): not used by this module.

The same file is used by cnvkit_reference, cnv_facets and cnvkit_call.

샘플시트 예시 본문:
```
SampleID,NormalID,Sex
P01_T,P01_N,female
P02_T,P02_N,female
P03_T,P03_N,female
P04_T,P04_N,female
P05_T,P05_N,female
P06_T,P06_N,female
P07_T,P07_N,female
P08_T,P08_N,female
P09_T,P09_N,female
P10_T,P10_N,female
```

### 주요 사항
| 국문 | 영문 |
|---|---|
| FACETS는 짝을 이룬 정상 시료가 필요해 NormalID가 있는 행만 분석합니다. 모든 행의 NormalID가 비어 있으면(종양 단독) 분석을 건너뛰고 빈 요약표만 남긴 채 정상 종료하며, cnvkit_call과 cnv_summary는 순도 보정 없이 진행합니다. 종양-정상과 종양 단독을 같은 파이프라인으로 실행할 수 있습니다. | FACETS needs a matched normal, so only rows with a NormalID are analysed. When every NormalID is empty (tumor-only), the analysis is skipped, an empty summary is written and the module ends normally; cnvkit_call and cnv_summary then run without purity correction. Tumor-normal and tumor-only data run through the same pipeline. |
| snp_vcf의 염색체 이름(chr1 또는 1)과 참조 버전이 BAM과 같아야 합니다. 다르면 SNP가 잡히지 않아 그 쌍은 실패 상태(pileup_failed 또는 fit_failed)로 끝납니다. | The chromosome names (chr1 or 1) and build of snp_vcf must match the BAM files; otherwise no SNP is counted and the pair ends with a failed status (pileup_failed or fit_failed). |
| 순도가 min_purity보다 낮거나 적합이 수렴하지 않으면 오류가 아니라 상태(low_purity, fit_failed)로 기록하고 종료 코드 0으로 끝납니다. 이 샘플은 cnvkit_call에서 보정 없이 처리됩니다. 모든 쌍이 실패할 때만 실패(종료 코드 1)입니다. | Purity below min_purity or a fit that does not converge is recorded as a status (low_purity, fit_failed) with exit code 0, and cnvkit_call then handles the sample without correction. The run fails (exit code 1) only when no pair is fitted. |
| WGS는 snp_nbhd를 1000 정도로 올려 주세요. 기본값 250은 WES 기준이라 WGS에서는 SNP가 너무 많아 시간이 오래 걸립니다. | For WGS raise snp_nbhd to about 1000; the default of 250 suits WES, and WGS then keeps too many SNPs and runs long. |
| 염색체 일부만 분석하면 배수성이 그 염색체들에 치우쳐 추정되어, 같은 비율이 배수 단위로 다른 정수 복제수로 나올 수 있습니다(예: 6/3 대신 4/2). 전체 유전체로 실행해 주세요. | Analysing only some chromosomes biases the ploidy to them, so the same ratios can come out as integer copy numbers off by a multiple (for example 4/2 instead of 6/3). Run on the whole genome. |

### 분석 개념 이미지
그림: `docs/CNV/modules/figures/module_concepts/cnv_facets_concept.png`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_concept.png`**

- 레전드(국문): **그림. 깊이 비와 대립유전자 불균형으로 복제수 상태 맞추기.** snp-pileup이 종양·정상 BAM에서 일반 SNP 위치마다 두 대립유전자의 read를 셉니다. (A) SNP마다 두 신호를 구합니다. 깊이 비(log-ratio)는 총 복제수를, 정상에서 이형접합인 SNP의 대립유전자 불균형(log-odds-ratio, 0에서 위아래로 벌어질수록 불균형)은 두 대립유전자의 차이를 보여 줍니다. 색 선은 두 신호를 함께 나눈 구간입니다. 2/1과 2/0(복제수 중립 LOH)은 깊이 비가 같아 불균형으로만 구별됩니다. (B) 구간을 두 신호의 평면에 놓으면 같은 복제수 상태끼리 모입니다. FACETS는 2/1 수준(dipLogR)을 찾고 순도와 배수성을 적합해 구간마다 총(tcn)·작은 쪽(lcn) 복제수를 정합니다. 라벨은 "총/작은 쪽" 복제수이고, lcn이 0이면 LOH입니다. 값은 모식적인 값입니다(순도 0.8, 배수성 2). Zaccaria S. & Raphael B.J., Nat Commun 11, 4301 (2020), Fig. 1b, d를 수정(CC BY 4.0).
- 레전드(영문): **Figure. Fitting copy-number states from the depth ratio and allelic imbalance.** snp-pileup counts the reads of both alleles of the tumor and normal BAMs at common SNP sites. (A) Two signals per SNP: the depth ratio (log-ratio) reflects the total copy number, and the allelic imbalance of SNPs heterozygous in the normal (log-odds-ratio; the farther from 0 above and below, the stronger) the difference between the two alleles. Coloured lines are the segments found from both signals together. 2/1 and 2/0 (copy-neutral LOH) have the same depth ratio and differ only in imbalance. (B) Placed on the plane of the two signals, segments of the same copy-number state cluster. FACETS finds the 2/1 level (dipLogR) and fits purity and ploidy to give the total (tcn) and minor (lcn) copy number of every segment. Labels are total/minor copy number; lcn 0 is LOH. Values are schematic (purity 0.8, ploidy 2). Adapted from Zaccaria S. & Raphael B.J., Nat Commun 11, 4301 (2020), Fig. 1b, d (CC BY 4.0).
- 출처: Zaccaria S, Raphael BJ. Accurate quantification of copy-number aberrations and whole-genome duplications in multi-sample tumor sequencing data. *Nat Commun* 11, 4301 (2020). https://doi.org/10.1038/s41467-020-17967-y, Fig. 1b, d를 수정. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). FACETS 원 논문(Shen R, Seshan VE. *Nucleic Acids Res* 2016)은 CC BY-NC라 쓰지 않음.

### 스크립트 사용 예제
```
Rscript cnv_facets.1.0.R \
  input_dir=/data/bam \
  sample_data=/data/sample_data.csv \
  snp_vcf=/ref/dbsnp_common.vcf.gz \
  output_dir=/data/cnv_facets \
  genome=hg38 \
  cval=150 \
  pre_cval=25 \
  ndepth=35 \
  snp_nbhd=250 \
  min_map_q=15 \
  min_base_q=20 \
  pseudo_snps=100 \
  min_purity=0.2 \
  seed=1234 \
  bam_suffix=_marked.bam
```

### 주요 결과 이미지
예시 데이터는 PRJNA1087680의 조기 발병 HR+ 유방암 환자 10명(23~49세)의 종양(FFPE)-혈액 WES 쌍입니다(IDT xGen Exome Research Panel v1.0, 각 FASTQ의 앞 2천만 read 쌍). CLOSHA에서 fastp, bwa_mem(Broad GRCh38), SAMtools_sort, GATK_MarkDuplicates로 만든 BAM을 썼고, 타깃은 xGen v1.0 BED를 hg38로 옮긴 것, SNP 위치는 dbSNP b151 common입니다.

The example data are tumor (FFPE) and blood WES pairs of 10 patients with early-onset HR+ breast cancer (age 23-49) from PRJNA1087680 (IDT xGen Exome Research Panel v1.0, first 20 million read pairs of each FASTQ). BAMs were made on CLOSHA with fastp, bwa_mem (Broad GRCh38), SAMtools_sort and GATK_MarkDuplicates; targets are the xGen v1.0 BED lifted to hg38, SNP sites dbSNP b151 common.

샘플별 그림은 순도가 가장 높은 P08_T(순도 0.61, 배수성 3.25, WGD)입니다.

Per-sample figures show P08_T, the sample with the highest purity (0.61; ploidy 3.25, WGD).

**결과 1. 대립유전자별 복제수(대표 그림)**
- 결과 파일: `03_plots/<SampleID>.allele_specific.png` (PDF도 있음)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_1.png`** (원본: `cnv_facets/output/03_plots/P08_T.allele_specific.png`)

그림: `docs/CNV/modules/figures/results/cnv_facets_result_1.png`

- 레전드(국문): **FACETS로 추정한 구간별 총 복제수와 작은 쪽 복제수.** 검은 선은 총 복제수(Total CN), 주황 선은 작은 쪽 대립유전자 복제수(Minor CN)이고, 분홍 음영은 작은 쪽이 0인 이형접합성 소실(LOH) 구간입니다. 제목에 순도와 배수성이 적힙니다. P08_T는 순도 0.61, 배수성 3.25로 전체 유전체 배가(WGD)가 있는 종양입니다. 1번 긴 팔이 7카피(작은 쪽 1)로 늘었고, 6번 전체, 8번 짧은 팔, 9번 짧은 팔, 10번 긴 팔, 11번 긴 팔, 16번 긴 팔, 17번 짧은 팔, 18번 긴 팔이 2카피 LOH(2/0)입니다. 1q gain과 16q·17p 소실은 HR+ 유방암에서 흔한 변화입니다. 위쪽 작은 숫자는 그래프 범위를 넘는 고도 증폭 구간(11q13 CCND1 부근 최대 19카피, 10q26 13카피 등)입니다.
- 레전드(영문): **Total and minor copy number per segment estimated by FACETS.** Black lines are the total copy number (Total CN), orange lines the minor allele copy number (Minor CN), and pink shading marks loss of heterozygosity (LOH, minor = 0). The title gives purity and ploidy. P08_T has purity 0.61 and ploidy 3.25 with whole-genome doubling (WGD). 1q is at 7 copies (minor 1), and all of chromosome 6, 8p, 9p, 10q, 11q, 16q, 17p and 18q are 2-copy LOH (2/0). 1q gain and 16q and 17p loss are common in HR+ breast cancer. The small numbers at the top mark high-level amplifications beyond the axis (up to 19 copies near CCND1 on 11q13, 13 copies on 10q26).

**결과 2. FACETS 4단 그림**
- 결과 파일: `03_plots/<SampleID>.facets_cncf.png` (PDF도 있음)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_2.png`** (원본: `cnv_facets/output/03_plots/P08_T.facets_cncf.png`)

그림: `docs/CNV/modules/figures/results/cnv_facets_result_2.png`

- 레전드(국문): **FACETS 기본 그림.** 위에서부터 (1) 종양/정상 깊이 비(log-ratio, 점은 SNP와 가상 SNP, 빨간 선은 구간 값, 보라 선은 2배체 기준(dipLogR), 초록 선은 전체 중앙값), (2) 대립유전자 불균형(log-odds-ratio, 0에서 멀수록 불균형), (3) 정수 복제수(copy number (em), 검정 총 복제수, 빨강 작은 쪽 복제수), (4) 구간별 종양 세포 분율(cf-em)을 색 막대로 나타낸 것입니다. 점 색은 염색체마다 번갈아 바뀝니다. P08_T는 dipLogR이 -0.47로 전체 중앙값보다 낮아, 2카피 구간이 이 종양에서는 평균보다 적은 쪽임을 보여 줍니다(WGD). 1q, 6번, 16q, 17p, 18q에서 log-odds-ratio가 ±1.3 이상으로 벌어지고(불균형·LOH), 11q13에서 log-ratio가 3 가까이 솟습니다(CCND1 증폭).
- 레전드(영문): **Default FACETS plot.** From the top: (1) tumor/normal depth ratio (log-ratio; points are SNPs and pseudo SNPs, red lines segment values, purple line the diploid level (dipLogR), green line the overall median), (2) allelic imbalance (log-odds-ratio; farther from 0 means more imbalance), (3) integer copy number (copy number (em): black total, red minor), and (4) the cellular fraction per segment (cf-em) as a colour bar. Point colours alternate by chromosome. In P08_T dipLogR is -0.47, below the overall median: 2-copy regions are on the low side of this tumor (WGD). The log-odds-ratio opens to ±1.3 or more on 1q, chromosome 6, 16q, 17p and 18q (imbalance and LOH), and the log-ratio rises to nearly 3 on 11q13 (CCND1 amplification).

**결과 3. 이형접합 SNP의 B-allele 빈도**
- 결과 파일: `03_plots/<SampleID>.baf.png` (PDF도 있음)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_3.png`** (원본: `cnv_facets/output/03_plots/P08_T.baf.png`)

그림: `docs/CNV/modules/figures/results/cnv_facets_result_3.png`

- 레전드(국문): **정상에서 이형접합인 SNP의 종양 B-allele 빈도(Tumor BAF).** 점선은 0.5입니다. 두 대립유전자가 같으면 0.5에 모이고, 불균형이면 0.5 위아래 두 띠로 갈라지며, 한쪽 대립유전자를 잃으면(LOH) 0과 1 쪽으로 벌어집니다. 정상 세포가 섞이면(순도가 낮으면) 벌어짐이 작아집니다. P08_T(이형접합 SNP 8,216개)에서는 1q, 6번, 8p, 9p, 10q, 11q 일부, 16q, 17p, 18q가 0.2/0.8 부근 두 띠로 갈라집니다. 순도가 0.61이라 LOH 구간도 0과 1까지 가지 않고 0.15~0.2/0.8~0.85에 머뭅니다. 2번, 3번처럼 5/2 상태인 구간은 0.4/0.6으로 조금만 벌어집니다.
- 레전드(영문): **Tumor B-allele frequency (Tumor BAF) of SNPs heterozygous in the normal.** The dashed line is 0.5. Balanced alleles cluster at 0.5, imbalance splits them into two bands around it, and loss of one allele (LOH) moves them towards 0 and 1; admixed normal cells (lower purity) narrow the split. In P08_T (8,216 heterozygous SNPs) 1q, chromosome 6, 8p, 9p, 10q, part of 11q, 16q, 17p and 18q split into bands near 0.2/0.8. With a purity of 0.61 even the LOH regions stay at 0.15-0.2/0.8-0.85 instead of 0 and 1; 5/2 regions such as chromosomes 2 and 3 open only to 0.4/0.6.

**결과 4. 순도·배수성 요약표**
- 결과 파일: `04_summary/facets_summary.tsv` (표를 그림으로 만들었습니다, `make_result_tables.py`. SNPs, Segments 열은 생략, Emflags는 "Low purity" 여부만 표시)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_facets\cnv_facets_result_4.png`** (원본: `cnv_facets/output/04_summary/facets_summary.tsv`)

그림: `docs/CNV/modules/figures/results/cnv_facets_result_4.png`

- 레전드(국문): **샘플별 FACETS 적합 결과.** 상태(Status: ok, low_purity, fit_failed, pileup_failed), 순도(Purity), 배수성(Ploidy), 2배체 기준 log 비(DipLogR), 이형접합 SNP 수(HetSNPs), LOH 비율, 변이 유전체 비율(FGA), 전체 유전체 배가(WGD), FACETS 경고(Emflags)를 보여 줍니다. Status가 ok가 아니거나 Emflags에 "Low purity"가 있으면 cnvkit_call은 그 샘플을 순도 보정 없이 판정합니다. 예시 데이터는 FFPE 종양이라 순도가 대부분 0.19~0.32로 낮았습니다. P02_T와 P09_T는 순도를 추정하지 못했고(low_purity), P06_T는 0.19로 기준(min_purity 0.2) 미만, P01_T와 P03_T는 FACETS가 "Low purity" 경고를 달았습니다. 순도가 높은 P08_T(0.61)만 WGD였습니다.
- 레전드(영문): **FACETS fit per sample.** Status (ok, low_purity, fit_failed, pileup_failed), Purity, Ploidy, the diploid log ratio (DipLogR), heterozygous SNPs (HetSNPs), LOH fraction, fraction of the genome altered (FGA), whole-genome doubling (WGD) and the FACETS flag (Emflags). A sample whose status is not ok, or whose Emflags say "Low purity", is called by cnvkit_call without purity correction. The example tumors are FFPE and mostly of low purity (0.19-0.32). Purity could not be estimated for P02_T and P09_T (low_purity), P06_T is below the min_purity of 0.2 (0.19), and FACETS flagged P01_T and P03_T "Low purity". Only P08_T, the purest (0.61), had WGD.

---

## 3. cnvkit_call

### 기본 정보
| 항목 | 국문 | 영문 |
|---|---|---|
| 모듈명 | cnvkit_call | cnvkit_call |
| 서브 타이틀 | 종양 복제수 분절과 판정 | Tumor copy-number segmentation and calling |
| 버전 | 1.1 | |
| 카테고리 대분류 | Calling | Calling |
| 카테고리 중분류 | CNV_Calling (신규) | CNV_Calling (new) |
| 태그 | CNV, CNVkit, copy number, segmentation, amplification, deletion | |
| 레퍼런스 URL | https://cnvkit.readthedocs.io/ | |
| 컨테이너 이미지 | bx_cnvkit.1.0 | |
| 실행 스크립트 파일 | cnvkit_call.1.1.py | |
| Processor Core | 4코어, 메모리 16GB | 4 cores, 16 GB of memory |

등록 메모: 작업 파일 `scripts/CNV/cnvkit_call.1.3.py`를 배포 번호 1.1로 올립니다(2026-11-23 배포, `release/CLOSHA3/CNV/2026-11-23/cnvkit_call.1.1.py`). 1.0 대비: 여성 샘플 chrY 제외, FACETS "Low purity" 경고 샘플은 순도 보정 없이 판정, 시작할 때 필요한 명령 확인, BAM을 못 찾을 때 마지막 줄에 샘플 ID, 유전자 이름 겹침과 y축 범위 개선.

### 실행 이미지
이미지: bx_cnvkit 1.0

| 항목 / Item | 값 / Value |
|---|---|
| DEF 파일 | `defs/CNV/bx_cnvkit.1.0.def` |
| DEF Bootstrap | `docker` |
| DEF From | Rocky Linux 9.8 (`rockylinux/rockylinux:9.8.20260525.0`) |
| conda 설치 도구 / installer | Miniforge3 26.7.2-0 (conda-forge, bioconda) |

| 분석도구 | 버전 | 홈페이지 |
|---|---|---|
| CNVkit | 0.9.14 | https://cnvkit.readthedocs.io/ |
| Python | 3.12.15 | https://www.python.org/ |
| R | 4.5.3 | https://www.r-project.org/ |
| DNAcopy | 1.86.0 | https://bioconductor.org/packages/DNAcopy/ |
| SAMtools | 1.22.1 | https://www.htslib.org/ |
| pandas | 3.0.6 | https://pandas.pydata.org/ |
| NumPy | 2.5.4 | https://numpy.org/ |
| SciPy | 1.18.1 | https://scipy.org/ |
| Matplotlib | 3.11.2 | https://matplotlib.org/ |
| UCSC cytoBand (hg38, hg19) | - | https://hgdownload.soe.ucsc.edu/ |

- **태그(키워드):** copy number variation, somatic CNV, CNVkit, cohort summary
- **내용(국문):** 종양 시료의 체세포 복제수 변이(CNV)를 CNVkit으로 분석하는 실행 환경입니다. 정상 시료로 기준을 만들고, 종양의 커버리지를 보정·분절·판정하며, 샘플별 그림과 코호트 그림, HTML 리포트를 만듭니다. 염색체 팔 경계를 위한 UCSC cytoband 표(hg38, hg19)가 들어 있어 실행 중 인터넷을 쓰지 않습니다.
- **내용(영문):** Runtime environment for somatic copy-number variation (CNV) analysis of tumor samples with CNVkit. It builds a reference from normal samples, corrects, segments and calls tumor coverage, and draws per-sample and cohort figures with an HTML report. UCSC cytoband tables (hg38, hg19) for chromosome arms are bundled, so no internet access is needed at run time.

### 내용(국문)
종양 BAM의 커버리지를 정상 기준과 비교해 복제수 비(log2 ratio)를 구하고, 유전체를 같은 복제수의 구간으로 나눈 뒤 구간과 유전자마다 증폭·결실을 판정합니다.
- CNVkit으로 커버리지, 기준·GC 보정(fix), 분절(segment), 판정(call)을 차례로 합니다.
- FACETS 결과가 있으면 FACETS가 2/1(총 복제수 2, 작은 쪽 1)로 본 구간을 기준점으로 재중심화하고, FACETS 순도로 정수 복제수를 계산합니다. 배수성이 2.7 이상이면 기준 복제수를 4로 봅니다.
- 유전자마다 복제수와 판정(AMP, GAIN, NEUTRAL, LOSS, DEEPDEL)을 표로 만들고, FACETS가 있으면 LOH를 함께 적습니다.
- 샘플별로 유전체 전체 그림, 염색체별 그림, 염색체 모식도, 관심 유전자 확대 그림, 복제수 분포, QC 그림과 IGV용 SEG를 만듭니다. 결과 폴더는 cnv_summary의 입력입니다.

### 내용(영문)
Compares tumor BAM coverage with the normal reference to get copy ratios (log2), splits the genome into segments of equal copy number, and calls amplifications and deletions per segment and gene.
- CNVkit computes coverage, corrects it with the reference and GC content (fix), segments it, and calls it.
- With a FACETS result, the ratios are recentred on the regions FACETS calls 2/1 (total copy number 2, minor 1), and integer copy numbers are computed with the FACETS purity. A ploidy of 2.7 or more sets the baseline copy number to 4.
- A gene table lists the copy number and call (AMP, GAIN, NEUTRAL, LOSS, DEEPDEL) of each gene, with LOH when FACETS is given.
- Each sample gets a genome-wide plot, per-chromosome plots, a chromosome diagram, gene-of-interest zooms, a copy-number distribution, QC plots, and a SEG file for IGV. The output folder is the input of cnv_summary.

### 입출력 / 파라미터
| 탭 | 필수 | 형식 | Name | Value | Description | English Description |
|---|---|---|---|---|---|---|
| Input | Required | Directory | input_dir | /data/bam | 정렬·중복 표시를 마친 BAM과 인덱스(.bai) 폴더(하위 폴더 포함). 파일 이름이 샘플 ID로 시작해야 함 | Folder of coordinate-sorted, duplicate-marked BAM files with .bai indexes (subfolders included); file names start with the sample ID |
| Input | Required | File | sample_data | /data/sample_data.csv | 샘플 시트(CSV). 열: SampleID(종양), NormalID, Sex(선택; 비우면 추정). 모든 SampleID를 분석 | Sample sheet (CSV) with SampleID (tumor), NormalID, and optional Sex (empty: inferred); every SampleID is analysed |
| Input | Required | Directory | reference_dir | /data/cnvkit_reference | CNVkit 기준 폴더. 안에 01_reference/reference.cnn과 04_metadata/reference_info.tsv가 있어야 함 | CNVkit reference folder holding 01_reference/reference.cnn and 04_metadata/reference_info.tsv |
| Output | Required | Directory | output_dir | /data/cnvkit_call | 결과 폴더(02_calls/ .cnr·.cns·.call.cns·.seg·.segments.tsv, 03_genes/<SampleID>.genes.tsv, 04_plots/, 05_summary/cnvkit_summary.tsv, all_samples.seg) | Output folder (02_calls/ .cnr, .cns, .call.cns, .seg, .segments.tsv; 03_genes/<SampleID>.genes.tsv; 04_plots/; 05_summary/cnvkit_summary.tsv and all_samples.seg) |
| Input | Optional | Directory | facets_dir | | FACETS 결과 폴더. 안에 04_summary/facets_summary.tsv와 02_segments/<SampleID>.facets_segments.tsv가 있어야 함. FACETS가 "Low purity" 경고를 단 샘플은 보정에 쓰지 않음. 비우면 순도·배수성 보정 없이 판정 | FACETS folder with 04_summary/facets_summary.tsv and 02_segments/<SampleID>.facets_segments.tsv. Empty: calls without purity and ploidy correction |
| Input | Optional | File | genes | | 관심 유전자 목록(한 줄에 하나, 또는 TSV 첫 열). 그림에 이름과 확대 패널을 넣음. 비우면 변화가 큰 유전자를 표시 | Genes of interest (one per line, or the first column of a TSV), labelled and zoomed in the plots. Empty: the most strongly altered genes |
| Option | Optional | List | segment_method | cbs | CNVkit 분절 방법(cbs, hmm, haar) | CNVkit segmentation method (cbs, hmm, haar) |
| Option | Optional | Float | amp_ratio | 2 | 복제수가 기준 복제수의 이 배수 이상이면 AMP | AMP when the copy number is at least this times the baseline |
| Option | Optional | String | bam_suffix | | 이름이 이 글자로 끝나는 BAM만 사용(예: _marked.bam). 비우면 폴더의 모든 BAM | Only BAM files whose name ends with this text (for example _marked.bam). Empty: every BAM in the folder |

### 샘플시트
| 칸 | 국문 | 영문 |
|---|---|---|
| 샘플시트 제목 | 종양-정상 쌍 샘플 정보 | Tumor-normal sample sheet |
| 샘플시트 예시 제목 | sample_data.csv | |

샘플시트 본문(국문):
한 행에 종양 시료 하나를 적은 CSV 표이며, 첫 행은 열 이름입니다. ID에는 영문, 숫자, 점(.), 밑줄(_), 하이픈(-)만 씁니다.
- SampleID (필수): 종양 시료 ID입니다. BAM 파일 이름이 이 ID로 시작해야 하며, 모든 행을 분석합니다.
- NormalID (필수 열): 짝 정상 시료 ID입니다. 기준은 reference_dir에서 읽으므로 이 모듈에서는 참고용이며, 종양 단독 분석이면 비워 둡니다.
- Sex (선택): female 또는 male(f, m도 가능)입니다. male이면 chrX·chrY의 기준 복제수를 절반으로 봅니다. 비우면 커버리지로 추정합니다.

cnvkit_reference, cnv_facets, cnvkit_call에 같은 파일을 씁니다.

샘플시트 본문(영문):
A CSV table with one tumor sample per row and column names in the first row. IDs use letters, digits, dot (.), underscore (_) and hyphen (-) only.
- SampleID (required): tumor sample ID; the BAM file name must start with it. Every row is analysed.
- NormalID (required column): ID of the matched normal. The reference is read from reference_dir, so here it is for reference only; it stays empty in a tumor-only analysis.
- Sex (optional): female or male (f or m also accepted). For male samples the baseline copy number of chrX and chrY is halved. Empty: inferred from coverage.

The same file is used by cnvkit_reference, cnv_facets and cnvkit_call.

샘플시트 예시 본문:
```
SampleID,NormalID,Sex
P01_T,P01_N,female
P02_T,P02_N,female
P03_T,P03_N,female
P04_T,P04_N,female
P05_T,P05_N,female
P06_T,P06_N,female
P07_T,P07_N,female
P08_T,P08_N,female
P09_T,P09_N,female
P10_T,P10_N,female
```

### 주요 사항
| 국문 | 영문 |
|---|---|
| reference_dir는 같은 캡처 키트·참조 유전체로 만든 기준이어야 합니다. 다른 키트의 기준을 쓰면 타깃이 맞지 않아 결과가 틀어집니다. | reference_dir must come from the same capture kit and reference genome; a reference from another kit misaligns the targets. |
| FACETS 결과가 없으면 CNVkit 기본 판정(중앙값을 2배체로 가정)을 씁니다. 배수성이 높은 종양에서는 복제수가 실제보다 낮게, 넓은 범위가 결실처럼 보일 수 있습니다. 종양-정상 쌍이면 facets_dir를 함께 주는 것을 권장합니다. | Without FACETS, the default CNVkit call (median assumed diploid) is used; in high-ploidy tumors copy numbers come out too low and wide regions can look deleted. For tumor-normal pairs, giving facets_dir is recommended. |
| 판정은 배수성 대비 상대 판정입니다. 배수성이 2.7 이상이면 기준이 4라서 복제수 3도 LOSS로 판정됩니다. 그림에 기준선(baseline CN)이 함께 그려집니다. | Calls are relative to ploidy: with a ploidy of 2.7 or more the baseline is 4, so a copy number of 3 is a LOSS. The plots show the baseline copy number. |
| FACETS가 "Low purity" 경고를 단 샘플(대개 순도 0.3 미만)은 순도 보정 없이 CNVkit 기본 판정을 씁니다. 순도가 낮을 때 보정하면 작은 편향이 염색체 전체의 DEEPDEL·AMP처럼 부풀려지기 때문이며, cnvkit_summary.tsv의 Note에 남습니다. | Samples whose FACETS fit is flagged "Low purity" (usually purity below 0.3) are called with the CNVkit default, without purity correction, because rescaling at low purity inflates small biases into whole-chromosome DEEPDEL or AMP calls; the Note column of cnvkit_summary.tsv says so. |
| 여성 샘플(Sex가 female이거나 커버리지로 female로 추정)은 chrY를 빼고 판정합니다. | Female samples (Sex female, or inferred female from coverage) are called without chrY. |
| 관심 유전자 중 자료에 없는 유전자(예: 타깃에 없는 유전자)는 경고로 알리고 계속합니다(종료 코드 0). | Genes of interest missing from the data (for example outside the targets) are reported as warnings and the run continues (exit code 0). |
| 일부 샘플이 실패해도 나머지를 계속 처리하며, 실패한 샘플은 cnvkit_summary.tsv에 상태로 남습니다. 모든 샘플이 실패할 때만 종료 코드 1입니다. | Failed samples do not stop the others and are listed with their status in cnvkit_summary.tsv; the exit code is 1 only when every sample fails. |

### 분석 개념 이미지
그림: `docs/CNV/modules/figures/module_concepts/cnvkit_call_concept.png`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_concept.png`**

- 레전드(국문): **그림. CNVkit 복제수 판정과 FACETS 보정.** ① 종양 BAM의 read 수를 cnvkit_reference가 만든 target·off-target bin마다 셉니다. ② 정상 기준(reference.cnn)으로 나누고 GC, 타깃 크기, 반복 서열 편향을 보정해 bin별 복제수 비(log2, .cnr)를 구합니다. ③ CBS로 같은 수준의 구간으로 나눕니다(.cns). ④ facets_dir가 있고 FACETS 적합이 ok이면 FACETS가 2/1로 본 구간을 0으로 다시 맞추고, 순도로 정수 복제수를 계산합니다(점선, 선택). 구간과 유전자마다 기준 복제수 대비 DEEPDEL, LOSS, NEUTRAL, GAIN, AMP로 판정하며, 아래 색은 결과 그림의 색과 같습니다. 색 테두리는 파일의 역할(입력, 중간, 출력)입니다. Talevich E. et al., PLoS Comput Biol 12, e1004873 (2016), Fig. 1을 수정(CC BY 4.0).
- 레전드(영문): **Figure. CNVkit copy-number calls with the FACETS correction.** (1) Reads of the tumor BAM are counted in the target and off-target bins made by cnvkit_reference. (2) Dividing by the normal reference (reference.cnn) and correcting GC, target-size and repeat biases gives the copy ratio (log2) per bin (.cnr). (3) CBS splits it into segments of equal level (.cns). (4) With facets_dir and a FACETS fit with status ok, the regions FACETS calls 2/1 are recentred to 0 and purity converts the values to integer copy numbers (dashed, optional). Every segment and gene is called DEEPDEL, LOSS, NEUTRAL, GAIN or AMP relative to the baseline copy number; the colours below match the result plots. Outline colours show the role of each file (input, intermediate, output). Adapted from Talevich E. et al., PLoS Comput Biol 12, e1004873 (2016), Fig. 1 (CC BY 4.0).
- 출처: Talevich E, Shain AH, Botton T, Bastian BC. CNVkit: Genome-Wide Copy Number Detection and Visualization from Targeted DNA Sequencing. *PLoS Comput Biol* 12, e1004873 (2016). https://doi.org/10.1371/journal.pcbi.1004873, Fig. 1(왼쪽, Typical workflow)을 수정. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

### 스크립트 사용 예제
```
python cnvkit_call.1.1.py \
  input_dir=/data/bam \
  sample_data=/data/sample_data.csv \
  reference_dir=/data/cnvkit_reference \
  output_dir=/data/cnvkit_call \
  facets_dir=/data/cnv_facets \
  genes=/data/genes.txt \
  segment_method=cbs \
  amp_ratio=2 \
  bam_suffix=_marked.bam
```

### 주요 결과 이미지
예시 데이터는 PRJNA1087680의 조기 발병 HR+ 유방암 환자 10명(23~49세)의 종양(FFPE)-혈액 WES 쌍입니다(IDT xGen Exome Research Panel v1.0, 각 FASTQ의 앞 2천만 read 쌍). CLOSHA에서 fastp, bwa_mem(Broad GRCh38), SAMtools_sort, GATK_MarkDuplicates로 만든 BAM을 썼고, 타깃은 xGen v1.0 BED를 hg38로 옮긴 것, SNP 위치는 dbSNP b151 common입니다.

The example data are tumor (FFPE) and blood WES pairs of 10 patients with early-onset HR+ breast cancer (age 23-49) from PRJNA1087680 (IDT xGen Exome Research Panel v1.0, first 20 million read pairs of each FASTQ). BAMs were made on CLOSHA with fastp, bwa_mem (Broad GRCh38), SAMtools_sort and GATK_MarkDuplicates; targets are the xGen v1.0 BED lifted to hg38, SNP sites dbSNP b151 common.

샘플별 그림은 순도가 가장 높은 P08_T(순도 0.61, 배수성 3.25, WGD)입니다.

Per-sample figures show P08_T, the sample with the highest purity (0.61; ploidy 3.25, WGD).

**결과 1. 유전체 전체 복제수(대표 그림)**
- 결과 파일: `04_plots/<SampleID>.genome_profile.png` (PDF도 있음)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_1.png`** (원본: `cnvkit_call/output/04_plots/P08_T.genome_profile.png`)

그림: `docs/CNV/modules/figures/results/cnvkit_call_result_1.png`

- 레전드(국문): **FACETS로 보정한 CNVkit 유전체 전체 복제수.** 회색 점은 bin별 복제수 비(Copy ratio (log2, centred)), 굵은 선은 구간 값이며 색은 판정(AMP 진빨강, GAIN 주황, NEUTRAL 회색, LOSS 하늘색, DEEPDEL 파랑)입니다. 오른쪽 축은 순도로 환산한 정수 복제수, 점선은 기준 복제수(baseline CN, 배수성 2.7 이상이면 4)이고, 관심 유전자 이름은 위쪽 줄에 놓고 가는 선으로 위치를 잇습니다. 축을 넘는 점은 위아래 끝에 삼각형으로 그립니다. P08_T는 FACETS의 2/1 구간으로 재중심화하고(기준점 -0.20) 순도 0.61로 환산해, 배수성 3.25에 맞춰 기준 복제수 4로 판정했습니다. 그래서 복제수 2~3인 넓은 구간이 LOSS(하늘색)이고, 1q(MCL1)는 GAIN, 11q13의 CCND1은 복제수 10의 AMP, 10번의 PTEN은 좁은 동형 결실(DEEPDEL)입니다.
- 레전드(영문): **Genome-wide CNVkit copy number corrected with FACETS.** Gray points are bin copy ratios (Copy ratio (log2, centred)); thick lines are segments coloured by call (AMP dark red, GAIN orange, NEUTRAL gray, LOSS light blue, DEEPDEL blue). The right axis gives the integer copy number from purity, the dashed line the baseline copy number (4 at a ploidy of 2.7 or more), and genes of interest are labelled in a row at the top, joined to their positions by thin lines. Points beyond the axis are drawn as triangles at the edges. P08_T was recentred on the FACETS 2/1 regions (centre -0.20), converted with purity 0.61, and called against a baseline of 4 for its ploidy of 3.25. Wide regions of copy number 2-3 are therefore LOSS (light blue), 1q (MCL1) is GAIN, CCND1 on 11q13 is AMP at copy number 10, and PTEN on chromosome 10 is a narrow homozygous deletion (DEEPDEL).

**결과 2. 관심 유전자 확대 그림**
- 결과 파일: `04_plots/<SampleID>.focal_genes.png` (PDF도 있음, genes를 줄 때 그 유전자, 최대 12개)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_2.png`** (원본: `cnvkit_call/output/04_plots/P08_T.focal_genes.png`)

그림: `docs/CNV/modules/figures/results/cnvkit_call_result_2.png`

- 레전드(국문): **관심 유전자 주변 ±2Mb 확대.** 패널마다 유전자 이름, 염색체, 복제수(CN), 판정과 LOH 여부를 제목에 적고, 유전자 위치를 노란 음영으로 표시합니다. x축은 Mb, y축은 log2 복제수 비이고, 점선은 기준 복제수입니다. 관심 유전자가 12개보다 많으면 앞의 12개를 그립니다(예시 데이터는 22개 중 유전체 순서로 12개). P08_T에서는 CCND1이 복제수 10의 AMP로 주변 bin이 log2 2 이상으로 솟고, PTEN은 유전자 위에서만 떨어지는 좁은 DEEPDEL(복제수 0), MCL1은 1q 전체와 함께 복제수 6의 GAIN, CDKN2A는 복제수 2의 LOSS와 LOH였습니다.
- 레전드(영문): **Zoom of ±2 Mb around genes of interest.** Each panel title gives the gene, chromosome, copy number (CN), call and LOH; the gene is shaded yellow. The x axis is Mb, the y axis the log2 copy ratio, and the dashed line the baseline copy number. With more than 12 genes of interest the first 12 are drawn (example data: 12 of 22, in genome order). In P08_T the bins around CCND1 rise above log2 2 (AMP at copy number 10), PTEN drops only over the gene (narrow DEEPDEL, copy number 0), MCL1 is GAIN at copy number 6 together with all of 1q, and CDKN2A is LOSS at copy number 2 with LOH.

**결과 3. 염색체별 복제수**
- 결과 파일: `04_plots/<SampleID>.chromosomes.png` (PDF는 염색체마다 한 쪽)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_3.png`** (원본: `cnvkit_call/output/04_plots/P08_T.chromosomes.png`)

그림: `docs/CNV/modules/figures/results/cnvkit_call_result_3.png`

- 레전드(국문): **염색체마다 확대한 복제수 비.** 염색체별 패널의 x축은 Mb, y축은 log2 복제수 비이며, 점과 구간 색은 유전체 전체 그림과 같습니다. PNG는 한 장에 모든 염색체를 모은 것이고, PDF는 염색체마다 한 쪽이며 관심 유전자 이름이 함께 적힙니다. P08_T에서는 1q의 GAIN, 11번의 여러 단계 증폭(CCND1 부근), 10번 끝의 짧은 증폭, 16q와 17p의 낮은 구간이 염색체 단위로 뚜렷합니다.
- 레전드(영문): **Copy ratio zoomed per chromosome.** Each panel has Mb on the x axis and the log2 copy ratio on the y axis, with the colours of the genome-wide plot. The PNG collects all chromosomes on one page; the PDF has one page per chromosome with the genes of interest labelled. In P08_T the 1q gain, the stepwise amplification on chromosome 11 (around CCND1), a short amplification at the end of chromosome 10, and the low segments of 16q and 17p stand out chromosome by chromosome.

**결과 4. 염색체 모식도**
- 결과 파일: `04_plots/<SampleID>.chromosome_diagram.png` (PDF도 있음)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_4.png`** (원본: `cnvkit_call/output/04_plots/P08_T.chromosome_diagram.png`)

그림: `docs/CNV/modules/figures/results/cnvkit_call_result_4.png`

- 레전드(국문): **염색체마다 판정을 색 막대로 나타낸 모식도.** 막대 길이는 염색체 길이(Mb)이고, 판정이 NEUTRAL이 아닌 구간만 색으로 칠합니다(AMP 진빨강, GAIN 주황, LOSS 하늘색, DEEPDEL 파랑, NEUTRAL 연회색). P08_T는 기준 복제수가 4라서 대부분의 염색체가 LOSS로 칠해지고, 1q가 GAIN, 10번 끝과 11q13, 20번 앞쪽이 AMP, 1p와 10번(PTEN)에 짧은 DEEPDEL이 있습니다.
- 레전드(영문): **Diagram of the calls along each chromosome.** Bar length is the chromosome length (Mb), and only segments whose call is not NEUTRAL are coloured (AMP dark red, GAIN orange, LOSS light blue, DEEPDEL blue, NEUTRAL light gray). With a baseline of 4, most chromosomes of P08_T are LOSS; 1q is GAIN, the end of chromosome 10, 11q13 and the start of chromosome 20 are AMP, and 1p and chromosome 10 (PTEN) carry short DEEPDEL segments.

**결과 5. 구간 복제수 분포(적합 확인)**
- 결과 파일: `04_plots/<SampleID>.cn_state_hist.png` (PDF도 있음, FACETS 보정을 한 샘플)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_5.png`** (원본: `cnvkit_call/output/04_plots/P08_T.cn_state_hist.png`)

그림: `docs/CNV/modules/figures/results/cnvkit_call_result_5.png`

- 레전드(국문): **구간 log2 값의 분포와 기대 정수 복제수.** 막대는 구간 log2 값을 유전체 길이(Mb)로 센 것이고, 주황 점선은 순도로 계산한 정수 복제수 0~8의 기대 위치입니다. 막대가 점선에 모이면 순도·배수성 적합이 잘 맞은 것입니다. P08_T에서는 막대가 복제수 2와 3 사이, 3 근처에 몰리고 1q가 6에 따로 모입니다. 막대가 점선 사이에 걸치는 것은 CNVkit이 정수로 바꿀 때 배수성 2를 가정하기 때문으로, WGD 종양에서는 FACETS 정수 복제수(결과 1의 오른쪽 축이 아니라 cnv_facets 결과)를 함께 보는 것이 좋습니다.
- 레전드(영문): **Distribution of segment log2 values and the expected integer copy numbers.** Bars count segment log2 values by genome length (Mb); orange dashed lines are the positions expected from purity for copy numbers 0-8. Bars on the lines mean a good purity and ploidy fit. In P08_T the bars gather between copy numbers 2 and 3 and near 3, with 1q apart at 6. Bars between the lines arise because CNVkit assumes a ploidy of 2 when converting to integers; for WGD tumors read the FACETS integer copy numbers (cnv_facets results) as well.

**결과 6. 품질 확인(QC)**
- 결과 파일: `04_plots/<SampleID>.qc.png` (PDF도 있음), 수치는 `05_summary/cnvkit_summary.tsv`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnvkit_call\cnvkit_call_result_6.png`** (원본: `cnvkit_call/output/04_plots/P08_T.qc.png`)

그림: `docs/CNV/modules/figures/results/cnvkit_call_result_6.png`

- 레전드(국문): **샘플 품질 확인.** 왼쪽은 target bin(회색)과 off-target bin(하늘색)의 read 깊이 분포(log10), 가운데는 GC 보정 뒤 bin GC 비율에 따른 log2 값(주황 선은 중앙값), 오른쪽은 bin log2와 구간 값의 차이 분포와 그 MAD(노이즈)입니다. P08_T는 target bin이 off-target bin보다 약 1,000배 깊고, GC 보정 뒤 중앙값 선이 거의 평평하며, MAD는 0.359입니다. 예시 데이터는 FFPE 종양이라 MAD가 0.36~0.40으로 세포주보다 높습니다.
- 레전드(영문): **Sample quality control.** Left: read depth (log10) of target (gray) and off-target (light blue) bins; middle: log2 values by bin GC fraction after GC correction (orange line: median); right: distribution of bin log2 minus segment log2 and its MAD (noise). In P08_T target bins are about 1,000 times deeper than off-target bins, the median line is nearly flat after GC correction, and the MAD is 0.359. The example tumors are FFPE, so the MAD (0.36-0.40) is higher than in cell lines.

---

## 4. cnv_summary

### 기본 정보
| 항목 | 국문 | 영문 |
|---|---|---|
| 모듈명 | cnv_summary | cnv_summary |
| 서브 타이틀 | 코호트 복제수 요약과 리포트 | Cohort copy-number summary and report |
| 버전 | 1.0 | |
| 카테고리 대분류 | Statistics_and_Visualization | Statistics_and_Visualization |
| 카테고리 중분류 | Genomic_Visualization | Genomic_Visualization |
| 태그 | CNV, cohort, oncoprint, GISTIC2, FGA, LOH, WGD, report | |
| 레퍼런스 URL | https://cnvkit.readthedocs.io/ | |
| 컨테이너 이미지 | bx_cnvkit.1.0 | |
| 실행 스크립트 파일 | cnv_summary.1.0.py | |
| Processor Core | 싱글 코어, 메모리 8GB | Single core, 8 GB of memory |

### 실행 이미지
이미지: bx_cnvkit 1.0

| 항목 / Item | 값 / Value |
|---|---|
| DEF 파일 | `defs/CNV/bx_cnvkit.1.0.def` |
| DEF Bootstrap | `docker` |
| DEF From | Rocky Linux 9.8 (`rockylinux/rockylinux:9.8.20260525.0`) |
| conda 설치 도구 / installer | Miniforge3 26.7.2-0 (conda-forge, bioconda) |

| 분석도구 | 버전 | 홈페이지 |
|---|---|---|
| CNVkit | 0.9.14 | https://cnvkit.readthedocs.io/ |
| Python | 3.12.15 | https://www.python.org/ |
| R | 4.5.3 | https://www.r-project.org/ |
| DNAcopy | 1.86.0 | https://bioconductor.org/packages/DNAcopy/ |
| SAMtools | 1.22.1 | https://www.htslib.org/ |
| pandas | 3.0.6 | https://pandas.pydata.org/ |
| NumPy | 2.5.4 | https://numpy.org/ |
| SciPy | 1.18.1 | https://scipy.org/ |
| Matplotlib | 3.11.2 | https://matplotlib.org/ |
| UCSC cytoBand (hg38, hg19) | - | https://hgdownload.soe.ucsc.edu/ |

- **태그(키워드):** copy number variation, somatic CNV, CNVkit, cohort summary
- **내용(국문):** 종양 시료의 체세포 복제수 변이(CNV)를 CNVkit으로 분석하는 실행 환경입니다. 정상 시료로 기준을 만들고, 종양의 커버리지를 보정·분절·판정하며, 샘플별 그림과 코호트 그림, HTML 리포트를 만듭니다. 염색체 팔 경계를 위한 UCSC cytoband 표(hg38, hg19)가 들어 있어 실행 중 인터넷을 쓰지 않습니다.
- **내용(영문):** Runtime environment for somatic copy-number variation (CNV) analysis of tumor samples with CNVkit. It builds a reference from normal samples, corrects, segments and calls tumor coverage, and draws per-sample and cohort figures with an HTML report. UCSC cytoband tables (hg38, hg19) for chromosome arms are bundled, so no internet access is needed at run time.

### 내용(국문)
샘플별 복제수 판정 결과를 모아 코호트 수준의 표와 그림, 하나의 HTML 리포트를 만듭니다. 여러 종양에서 반복되는 증폭·결실과 유전체 불안정성을 한눈에 보고, 결과를 IGV와 GISTIC2에 바로 넘길 수 있게 합니다.
- 유전자 × 샘플 판정 행렬(AMP, GAIN, NEUTRAL, LOSS, DEEPDEL)과 관심 유전자 표, 염색체 팔 단위 판정을 만듭니다.
- 샘플마다 변이 유전체 비율(FGA)을 계산하고, FACETS가 있으면 순도, 배수성, LOH 비율, 전체 유전체 배가(WGD)를 더합니다.
- 코호트 heatmap, 위치별 gain·loss 빈도, 팔 단위 heatmap, oncoprint, 불안정성 막대그래프를 그리고, FACETS가 있으면 순도-배수성 산점도와 CNVkit-FACETS 일치 그림을 더합니다.
- 합친 SEG(IGV용)와 GISTIC2 입력 형식 SEG, 모든 그림과 표를 모은 cnv_report.html을 만듭니다.

### 내용(영문)
Collects the per-sample copy-number calls into cohort tables, cohort figures and a single HTML report. Recurrent amplifications and deletions and genome instability across tumors can be seen at a glance, and the results go straight to IGV and GISTIC2.
- Builds a gene × sample call matrix (AMP, GAIN, NEUTRAL, LOSS, DEEPDEL), a gene-of-interest table, and chromosome-arm calls.
- Computes the fraction of the genome altered (FGA) per sample and, with FACETS, adds purity, ploidy, LOH fraction and whole-genome doubling (WGD).
- Draws a cohort heatmap, gain and loss frequency along the genome, an arm-level heatmap, an oncoprint and instability bars, and with FACETS a purity-ploidy scatter and a CNVkit-FACETS concordance plot.
- Writes a merged SEG for IGV, a SEG in GISTIC2 input format, and cnv_report.html with all figures and tables.

### 입출력 / 파라미터
| 탭 | 필수 | 형식 | Name | Value | Description | English Description |
|---|---|---|---|---|---|---|
| Input | Required | Directory | input_dir | /data/cnvkit_call | CNVkit 판정 결과 폴더. 안에 02_calls/<SampleID>.segments.tsv와 .seg, 03_genes/, 04_plots/, 05_summary/cnvkit_summary.tsv가 있어야 함 | CNVkit call folder holding 02_calls/<SampleID>.segments.tsv and .seg, 03_genes/, 04_plots/, and 05_summary/cnvkit_summary.tsv |
| Output | Required | Directory | output_dir | /data/cnv_summary | 결과 폴더(01_tables/, 02_seg/cohort.seg·gistic_segments.txt, 03_plots/, 04_report/cnv_report.html) | Output folder (01_tables/, 02_seg/cohort.seg and gistic_segments.txt, 03_plots/, 04_report/cnv_report.html) |
| Input | Optional | Directory | facets_dir | | FACETS 결과 폴더. 안에 04_summary/facets_summary.tsv, 02_segments/, 03_plots/가 있어야 함. 비우면 CNVkit 결과만 요약(순도, LOH, WGD, 일치 그림 없음) | FACETS folder with 04_summary/facets_summary.tsv, 02_segments/, and 03_plots/. Empty: CNVkit only (no purity, LOH, WGD, or concordance) |
| Input | Optional | File | genes | | 관심 유전자 목록(한 줄에 하나, 또는 TSV 첫 열). 비우면 자주 변한 유전자 top_genes개를 oncoprint에 넣음 | Genes of interest (one per line, or the first column of a TSV). Empty: the top_genes most frequently altered genes go into the oncoprint |
| Input | Optional | File | sample_data | | 샘플 정보(CSV 또는 TSV). SampleID 열 필수, 나머지 열(최대 8개: 조직형, 병기, 치료 반응 등)을 oncoprint 아래 주석 줄로 그림 | Sample annotations (CSV or TSV) with a SampleID column; the other columns (up to 8: histology, stage, response and so on) are drawn as tracks under the oncoprint |
| Input | Optional | File | maf | | 같은 샘플의 체세포 돌연변이(MAF, Tumor_Sample_Barcode = SampleID). 단백질을 바꾸는 돌연변이를 oncoprint 칸 안 막대로 함께 그림. 비우면 복제수만 | Somatic mutations of the same samples (MAF, Tumor_Sample_Barcode = SampleID). Protein-changing mutations are drawn as bars inside the oncoprint cells. Empty: copy number only |
| Option | Optional | List | genome | hg38 | 내장 UCSC cytoband 표 선택(hg38, hg19). 염색체 팔 경계에 사용 | Bundled UCSC cytoband table (hg38, hg19) for chromosome arms |
| Input | Optional | File | cytoband | | 내장 표 대신 쓸 UCSC cytoBand 파일(일반 또는 .gz). 비우면 genome의 내장 표 사용 | UCSC cytoBand file (plain or .gz) used instead of the bundled one. Empty: the bundled table of genome |
| Option | Optional | Integer | bin_size | 1000000 | 코호트 heatmap, 빈도 그림, 샘플 유사도의 bin 크기(bp) | Bin size (bp) of the cohort heatmap, frequency plot and sample similarity |
| Option | Optional | Integer | top_genes | 30 | genes가 비었을 때 oncoprint에 넣는 유전자 수 | Number of genes in the oncoprint when genes is empty |

### 샘플시트
| 칸 | 국문 | 영문 |
|---|---|---|
| 샘플시트 제목 | 샘플 주석 표(선택) | Sample annotation table (optional) |
| 샘플시트 예시 제목 | sample_info.csv | |

샘플시트 본문(국문):
sample_data를 줄 때의 형식입니다. 한 행에 종양 시료 하나를 적은 CSV 또는 TSV 표이며, 첫 행은 열 이름입니다.
- SampleID (필수): cnvkit_call의 SampleID와 같은 값입니다. 표에 없는 시료는 주석 줄에서 빈칸이 됩니다.
- 나머지 열 (선택, 최대 8개): 조직형, 병기, 성별, 치료 반응 같은 시료 정보입니다. 열마다 oncoprint 아래에 주석 줄 하나로 그리며, 글자 열은 범주 색으로, 숫자 열은 색 농도로 그립니다.

비워 두면 FACETS 주석 줄(순도, 배수성, WGD)만 그립니다. 앞 모듈의 종양-정상 샘플 정보 파일과는 다른 파일입니다.

샘플시트 본문(영문):
Format of sample_data. A CSV or TSV table with one tumor sample per row and column names in the first row.
- SampleID (required): the same value as the SampleID of cnvkit_call; samples missing from the table are blank in the annotation tracks.
- Other columns (optional, up to 8): sample information such as histology, stage, sex or treatment response, each drawn as one track under the oncoprint; text columns as category colours, numeric columns as a colour scale.

Empty: only the FACETS tracks (purity, ploidy, WGD). This is not the tumor-normal sample sheet of the earlier modules.

샘플시트 예시 본문:
```
SampleID,Age,Subtype
P01_T,40,HR+
P02_T,49,HR+
P03_T,37,HR+
P04_T,42,HR+
P05_T,39,HR+
P06_T,46,HR+
P07_T,33,HR+
P08_T,45,HR+
P09_T,48,HR+
P10_T,23,HR+
```

### 주요 사항
| 국문 | 영문 |
|---|---|
| 코호트 빈도와 샘플 유사도 그림은 샘플이 많을수록 의미가 있습니다. 샘플 유사도 그림은 샘플이 2개 이상일 때만 만들어집니다. | Cohort frequency and sample similarity are meaningful with many samples; the sample similarity plot is drawn only with two or more samples. |
| 순도-배수성, CNVkit-FACETS 일치 그림과 LOH·WGD 값은 facets_dir를 줄 때만 나옵니다. | The purity-ploidy and CNVkit-FACETS concordance plots and the LOH and WGD values appear only with facets_dir. |
| genome은 BAM의 참조 버전과 맞춰 주세요. 팔 경계가 다른 버전이면 팔 단위 판정이 틀어집니다. 사람이 아닌 종이나 다른 버전은 cytoband에 맞는 파일을 주세요. | Set genome to the build of the BAM files; arm boundaries of another build give wrong arm calls. For other builds give a matching cytoband file. |
| GISTIC2 입력(gistic_segments.txt)은 재중심화한 log2 값입니다. GISTIC2는 이 모듈에서 실행하지 않습니다. | The GISTIC2 input (gistic_segments.txt) holds recentred log2 values; GISTIC2 itself is not run by this module. |

### 분석 개념 이미지
그림: `docs/CNV/modules/figures/module_concepts/cnv_summary_concept.png`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_concept.png`**

- 레전드(국문): **그림. 코호트 요약의 흐름.** 모든 샘플의 cnvkit_call 판정을 입력으로, FACETS 결과, 샘플 정보(sample_data), 돌연변이(maf)를 선택 입력으로 받습니다. ① 샘플마다 변이 유전체 비율(FGA), LOH 비율·순도·배수성·WGD, CNVkit와 FACETS의 일치도, 염색체 팔 단위 판정을 구합니다. ② 샘플을 모아 유전자 × 샘플 판정 행렬(oncoprint), 유전체 위치별 gain·loss 빈도, 유전체 bin 단위 코호트 heatmap, 샘플 유사도(군집, 샘플 2개 이상)를 그립니다. ③ 모든 그림과 표를 HTML 보고서로 묶고, IGV용 SEG와 GISTIC2 입력 파일을 씁니다. Franch-Expósito S. et al., eLife 9, e50267 (2020), Fig. 1을 수정(CC BY 4.0).
- 레전드(영문): **Figure. Flow of the cohort summary.** The calls of every sample from cnvkit_call are the input; FACETS results, sample annotations (sample_data) and mutations (maf) are optional. (1) Per sample: fraction of the genome altered (FGA), LOH fraction, purity, ploidy and WGD, agreement between CNVkit and FACETS, and chromosome-arm calls. (2) Across samples: the gene × sample call matrix (oncoprint), gain and loss frequency along the genome, a cohort heatmap of genome bins and sample similarity (clustering, two or more samples). (3) All figures and tables are collected in an HTML report, and SEG files for IGV and GISTIC2 input are written. Adapted from Franch-Expósito S. et al., eLife 9, e50267 (2020), Fig. 1 (CC BY 4.0).
- 출처: Franch-Expósito S, Bassaganyas L, Vila-Casadesús M, Hernández-Illán E, Esteban-Fabró R, Díaz-Gay M, Lozano JJ, Castells A, Llovet JM, Castellví-Bel S, Camps J. CNApp, a tool for the quantification of copy number alterations and integrative analysis revealing clinical implications. *eLife* 9, e50267 (2020). https://doi.org/10.7554/eLife.50267, Fig. 1을 수정. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). maftools 논문(*Genome Res* 2018)은 CC BY-NC라 쓰지 않음.

### 스크립트 사용 예제
```
python cnv_summary.1.0.py \
  input_dir=/data/cnvkit_call \
  output_dir=/data/cnv_summary \
  facets_dir=/data/cnv_facets \
  genes=/data/genes.txt \
  sample_data=/data/sample_info.csv \
  maf=/data/mutations.maf \
  genome=hg38 \
  cytoband=/ref/cytoBand.hg38.txt.gz \
  bin_size=1000000 \
  top_genes=30
```

### 주요 결과 이미지
예시 데이터는 PRJNA1087680의 조기 발병 HR+ 유방암 환자 10명(23~49세)의 종양(FFPE)-혈액 WES 쌍입니다(IDT xGen Exome Research Panel v1.0, 각 FASTQ의 앞 2천만 read 쌍). CLOSHA에서 fastp, bwa_mem(Broad GRCh38), SAMtools_sort, GATK_MarkDuplicates로 만든 BAM을 썼고, 타깃은 xGen v1.0 BED를 hg38로 옮긴 것, SNP 위치는 dbSNP b151 common입니다.

The example data are tumor (FFPE) and blood WES pairs of 10 patients with early-onset HR+ breast cancer (age 23-49) from PRJNA1087680 (IDT xGen Exome Research Panel v1.0, first 20 million read pairs of each FASTQ). BAMs were made on CLOSHA with fastp, bwa_mem (Broad GRCh38), SAMtools_sort and GATK_MarkDuplicates; targets are the xGen v1.0 BED lifted to hg38, SNP sites dbSNP b151 common.

**결과 1. 관심 유전자 판정(oncoprint)**
- 결과 파일: `03_plots/gene_oncoprint.png` (PDF도 있음), 표 `01_tables/interest_genes.tsv`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_1.png`** (원본: `cnv_summary/output/03_plots/gene_oncoprint.png`)

그림: `docs/CNV/modules/figures/results/cnv_summary_result_1.png`

- 레전드(국문): **관심 유전자 × 샘플 판정 행렬(oncoprint).** 칸 색은 판정(AMP, GAIN, LOSS, DEEPDEL, 회색 변화 없음)이고, 분홍 점은 FACETS LOH입니다. 유전자는 변화가 있는 샘플 수 순서로 놓고 왼쪽에 비율, 오른쪽에 판정별 개수, 위에 샘플별 변화 유전자 수를 그립니다. 샘플은 변화 양상으로 정렬하고, 아래 주석 줄에 FACETS 순도·배수성·WGD와 sample_data의 열(예시: 나이 Age, 아형 Subtype)을 그립니다. 예시 데이터(관심 유전자 22개)에서는 MAP2K4와 CDH1이 50%로 가장 많이 변했고(16q·17p 소실, 대부분 LOH), ERBB2·GRB7, MYC, FGFR1, ZNF703, TP53이 40%였습니다. P08_T의 CCND1, P04_T의 MYC·FGFR1, P10_T의 MCL1, P03_T의 ERBB2·GRB7이 AMP입니다. 순도를 추정하지 못한 P02_T, P06_T, P09_T는 변화가 거의 잡히지 않았습니다. P08_T는 기준 복제수가 4라서 대부분 유전자가 LOSS입니다.
- 레전드(영문): **Gene-of-interest × sample call matrix (oncoprint).** Cell colours are calls (AMP, GAIN, LOSS, DEEPDEL; gray no change), and pink dots mark FACETS LOH. Genes are ordered by the number of altered samples, with the percentage on the left, counts per call on the right and altered genes per sample on top; samples are sorted by their alteration pattern, and the tracks below show FACETS purity, ploidy and WGD and the sample_data columns (example: Age and Subtype). In the example data (22 genes of interest) MAP2K4 and CDH1 were altered most often (50%; 16q and 17p loss, mostly with LOH), followed by ERBB2/GRB7, MYC, FGFR1, ZNF703 and TP53 (40%). CCND1 in P08_T, MYC and FGFR1 in P04_T, MCL1 in P10_T and ERBB2/GRB7 in P03_T are AMP. P02_T, P06_T and P09_T, whose purity could not be estimated, show almost no changes. With a baseline of 4, most genes of P08_T are LOSS.

**결과 2. 코호트 복제수 heatmap**
- 결과 파일: `03_plots/cohort_heatmap.png` (PDF도 있음)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_2.png`** (원본: `cnv_summary/output/03_plots/cohort_heatmap.png`)

그림: `docs/CNV/modules/figures/results/cnv_summary_result_2.png`

- 레전드(국문): **코호트 전체 복제수 heatmap.** 행은 샘플, 열은 유전체 위치(bin_size, 기본 1Mb)이고, 색은 재중심화한 log2 복제수 비(빨강 증가, 파랑 감소)입니다. 샘플은 복제수 양상이 비슷한 것끼리 묶어 정렬합니다(샘플 2개 이상). 예시 데이터에서는 P08_T의 1q와 11q13이 가장 진하고, P04_T와 P10_T의 8q 증가, 여러 샘플의 16q 감소가 세로 줄로 보입니다. 순도가 낮은 샘플은 색이 옅습니다.
- 레전드(영문): **Copy number across the cohort.** Rows are samples, columns genome bins (bin_size, 1 Mb by default), and colour the recentred log2 copy ratio (red gain, blue loss). Samples are clustered by similar profiles (two or more samples). In the example data 1q and 11q13 of P08_T are the darkest, and the 8q gain of P04_T and P10_T and the 16q loss of several samples appear as vertical stripes. Samples of low purity are pale.

**결과 3. 위치별 gain·loss 빈도**
- 결과 파일: `03_plots/frequency.png` (PDF도 있음)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_3.png`** (원본: `cnv_summary/output/03_plots/frequency.png`)

그림: `docs/CNV/modules/figures/results/cnv_summary_result_3.png`

- 레전드(국문): **유전체 위치별로 gain(위)·loss(아래)인 샘플 비율(Samples (%)).** 연한 색은 GAIN과 LOSS를 포함한 전체, 진한 색은 그중 AMP와 DEEPDEL입니다. 예시 데이터에서는 1q gain(20~30%, 일부 AMP), 8q gain(20~40%), 16q·17p loss(최대 70%)가 두드러져 HR+ 유방암의 전형적인 양상을 보입니다. 여성 샘플의 chrY는 판정하지 않으므로 그리지 않습니다. 몇 bin짜리 좁은 막대가 여러 샘플에서 함께 높게 솟는 곳(예: 2번, 9번)은 정상 기준의 잡음이나 공통 변이일 수 있어 해석에 주의합니다.
- 레전드(영문): **Fraction of samples with gain (above) or loss (below) along the genome (Samples (%)).** Light colours include GAIN and LOSS, dark colours the AMP and DEEPDEL part. In the example data 1q gain (20-30%, partly AMP), 8q gain (20-40%), 16q and 17p loss (up to 70%) stand out, the typical pattern of HR+ breast cancer. chrY of female samples is not called and not drawn. Narrow bars of a few bins that rise in many samples at once (for example on chromosomes 2 and 9) may be noise of the normal reference or common variants and need care.

**결과 4. 염색체 팔 단위 판정**
- 결과 파일: `03_plots/arm_heatmap.png` (PDF도 있음), 표 `01_tables/arm_calls.tsv`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_4.png`** (원본: `cnv_summary/output/03_plots/arm_heatmap.png`)

그림: `docs/CNV/modules/figures/results/cnv_summary_result_4.png`

- 레전드(국문): **염색체 팔 단위 판정과 aneuploidy score.** 팔 길이의 대부분을 덮는 판정을 그 팔의 판정으로 칠하고(파랑 loss, 빨강 gain, 흰색 자료 없음), 오른쪽 막대는 변화가 있는 팔의 수(aneuploidy score)입니다. 13p, 14p, 15p, 22p처럼 짧은 팔에 타깃이 없으면 흰색입니다. 예시 데이터에서는 P08_T가 1q gain 외 거의 모든 팔이 loss(기준 복제수 4)로 점수가 가장 높고, P10_T는 1q·8q gain과 16q·17p loss, P04_T와 P05_T는 16q·17p loss가 보입니다.
- 레전드(영문): **Chromosome-arm calls and aneuploidy score.** Each arm is coloured by the call covering most of its length (blue loss, red gain, white no data), and the bar on the right counts altered arms (aneuploidy score). Short arms without targets (13p, 14p, 15p, 22p) are white. In the example data P08_T has the highest score, with loss of nearly every arm except a 1q gain (baseline 4); P10_T shows 1q and 8q gain with 16q and 17p loss, and P04_T and P05_T 16q and 17p loss.

**결과 5. 순도와 배수성**
- 결과 파일: `03_plots/purity_ploidy.png` (PDF도 있음, facets_dir를 줄 때)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_5.png`** (원본: `cnv_summary/output/03_plots/purity_ploidy.png`)

그림: `docs/CNV/modules/figures/results/cnv_summary_result_5.png`

- 레전드(국문): **샘플별 FACETS 순도와 배수성.** 점은 샘플이고, WGD가 있는 샘플은 주황 마름모로 표시합니다. 순도를 추정하지 못한 샘플은 그리지 않습니다. 예시 데이터에서는 대부분 순도 0.19~0.32, 배수성 1.7~2.2에 모였고, P08_T만 순도 0.61, 배수성 3.25의 WGD 종양으로 떨어져 있습니다. P02_T와 P09_T는 순도를 추정하지 못해 빠졌습니다.
- 레전드(영문): **FACETS purity and ploidy per sample.** Points are samples, and samples with WGD are orange diamonds; samples without a purity estimate are not drawn. In the example data most samples gather at purity 0.19-0.32 and ploidy 1.7-2.2, with P08_T apart as a WGD tumor (purity 0.61, ploidy 3.25). P02_T and P09_T are missing because their purity could not be estimated.

**결과 6. 유전체 불안정성**
- 결과 파일: `03_plots/instability.png` (PDF도 있음), 표 `01_tables/instability.tsv`
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_6.png`** (원본: `cnv_summary/output/03_plots/instability.png`)

그림: `docs/CNV/modules/figures/results/cnv_summary_result_6.png`

- 레전드(국문): **샘플별 변이 유전체 비율(FGA)과 LOH 비율.** 위는 판정이 중립이 아닌 상염색체 유전체 비율(Fraction genome altered (FGA)), 아래는 FACETS LOH 비율이며, FGA 순으로 정렬합니다. 두 값이 높을수록 유전체가 불안정한 종양입니다. 예시 데이터에서는 P08_T의 FGA가 0.99로 가장 높고(기준 복제수 4 대비 판정), P10_T 0.37, P04_T 0.24 순이었습니다. P03_T는 순도 보정을 하지 않아 FGA는 0.08이지만, FACETS LOH 비율은 0.45로 가장 높았습니다.
- 레전드(영문): **Fraction of the genome altered (FGA) and LOH fraction per sample.** Top: fraction of the autosomes whose call is not neutral (Fraction genome altered (FGA)); bottom: FACETS LOH fraction; samples are sorted by FGA. Higher values mean a more unstable genome. In the example data P08_T has the highest FGA (0.99, called against a baseline of 4), followed by P10_T (0.37) and P04_T (0.24). P03_T, called without purity correction, has an FGA of 0.08 but the highest FACETS LOH fraction (0.45).

**결과 7. CNVkit과 FACETS 일치율**
- 결과 파일: `03_plots/concordance.png` (PDF도 있음, facets_dir를 줄 때)
- **포탈에 올릴 그림: `D:\CNV_release_2026-11-23\portal_images\cnv_summary\cnv_summary_result_7.png`** (원본: `cnv_summary/output/03_plots/concordance.png`)

그림: `docs/CNV/modules/figures/results/cnv_summary_result_7.png`

- 레전드(국문): **두 방법의 정수 복제수 일치율.** 샘플마다 CNVkit과 FACETS의 총 복제수가 같은 유전체 길이의 비율입니다. 순도·배수성 적합이나 어느 한 방법의 분절을 점검하는 데 씁니다. FACETS 보정을 하지 않은 샘플은 비어 있습니다. 예시 데이터에서는 보정한 2배체 샘플(P04_T, P05_T, P07_T, P10_T)이 0.89~0.95로 잘 맞았고, WGD인 P08_T는 0.41로 낮았습니다. CNVkit이 정수로 바꿀 때 배수성 2를 가정하기 때문으로, WGD 종양에서는 FACETS의 정수 복제수를 기준으로 보는 것이 좋습니다.
- 레전드(영문): **Agreement of integer copy numbers between the two methods.** For each sample, the fraction of the genome length where CNVkit and FACETS give the same total copy number; useful for checking the purity and ploidy fit or the segmentation of either method. Samples without FACETS correction are empty. In the example data the corrected diploid samples (P04_T, P05_T, P07_T, P10_T) agreed at 0.89-0.95, while the WGD tumor P08_T agreed at only 0.41, because CNVkit assumes a ploidy of 2 when converting to integers; for WGD tumors use the FACETS integer copy numbers as the reference.
