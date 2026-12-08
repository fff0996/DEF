# FluoCLIP 모듈 포탈 등록 콘텐츠

KOBIC 포탈의 "파이프라인 모듈" 등록 화면에 들어갈 모듈별 원고입니다. 이화여대 CVLab의 등록자료(1.0 초점등급, 2026-12-08)와 실행 코드를 기준으로 썼습니다. 작성 방법은 `docs/CLOSHA_Portal_Guide_v1.md`를 따릅니다.

등록 화면 공통 안내:
- 세 모듈 모두 Python 모듈이며 실행 이미지는 fluoclip 1.0입니다. CLOSHA는 인자를 `--key value`로 넘깁니다.
- 필수 입력·출력의 Value는 예시 경로이며, 실행할 때 캔버스에서 실제 경로로 바꿉니다.
- 포탈 등록 화면의 기반 이미지 출처(Bootstrap) 칸은 `Apptainer`, 기반 이미지(From)는 Ubuntu 22.04입니다.
- 이용 조건: 코드와 가중치는 비상업적 연구·교육·공공 목적의 CLOSHA 공개 서비스에 쓸 수 있습니다(이화여대 회신, 2026-12-08). 예제 영상의 공개 여부는 확인 중입니다.
- FluoCLIP은 공식 버전 번호가 없어 이화여대가 정한 등록 버전 1.0으로 적었습니다(소스 커밋 b1793a4, 2026-04-10). CLIP 1.0은 소스의 setup.py 값입니다.
- 그림 파일은 저장소에 올리지 않고 `D:\FluoCLIP_KOBIC\portal\images`에 둡니다.

---

## 1. fluoclip_prepare

### 기본 정보
| 항목 | 국문 | 영문 |
|---|---|---|
| 모듈명 | fluoclip_prepare | fluoclip_prepare |
| 서브 타이틀 | 형광 영상과 염색 정보 준비 | Image and stain preparation |
| 버전 | 1.0 | |
| 카테고리 대분류 | Preprocessing | Preprocessing |
| 카테고리 중분류 | Image_Preparation (신규) | Image_Preparation (new) |
| 태그 | fluorescence microscopy, image preparation, stain, channel extraction, OME-TIFF | |
| 레퍼런스 URL | https://github.com/FluoCLIP/FluoCLIP | |
| 컨테이너 이미지 | fluoclip 1.0 | |
| 실행 스크립트 파일 | fluoclip_prepare.py | |
| Processor Core (제안) | HPC, 1코어, 메모리 8GB | HPC, 1 core, 8 GB of memory |

### 실행 이미지
이미지: fluoclip 1.0

| 항목 / Item | 값 / Value |
|---|---|
| DEF 파일 | `fluoclip_rank_ubuntu2204.def` (이화여대 CVLab 제공) |
| DEF Bootstrap | `docker` |
| DEF From | Ubuntu 22.04 (`ubuntu:22.04`) |
| conda 설치 도구 / installer | 사용 안 함 (Python 3.8.20 소스 설치, venv) / Not used (Python 3.8.20 built from source, venv) |

| 분석도구 | 버전 | 홈페이지 |
|---|---|---|
| FluoCLIP | 1.0 | https://github.com/FluoCLIP/FluoCLIP |
| CLIP (RN50) | 1.0 | https://github.com/openai/CLIP |
| Python | 3.8.20 | https://www.python.org/ |
| PyTorch (CUDA 11.3) | 1.10.1 | https://pytorch.org/ |
| torchvision | 0.11.2 | https://pytorch.org/vision/ |
| PyTorch Lightning | 1.6.3 | https://lightning.ai/ |
| NumPy | 1.21.5 | https://numpy.org/ |
| SciPy | 1.10.1 | https://scipy.org/ |
| Pillow | 9.5.0 | https://python-pillow.org/ |
| tifffile | 2023.4.12 | https://github.com/cgohlke/tifffile |

- **태그(키워드):** fluorescence microscopy, focus quality, FluoCLIP, PyTorch
- **내용(국문):** 형광현미경 영상의 초점 등급을 예측하는 FluoCLIP 실행 환경입니다. 영상 준비, GPU 추론, 결과 정리에 필요한 도구가 모두 들어 있습니다. 학습된 FluoCLIP 가중치(fluoclip_best.ckpt)는 이미지에 들어 있지 않으며 실행할 때 파일로 지정합니다.
- **내용(영문):** Runtime for FluoCLIP, which predicts focus ranks of fluorescence microscopy images. It holds everything needed for image preparation, GPU inference and the result table. The trained FluoCLIP weights (fluoclip_best.ckpt) are not in the image and are given as a file at run time.

### 내용(국문)
형광현미경 영상을 FluoCLIP이 읽을 수 있는 PNG로 바꾸고, 영상이나 채널마다 염색 정보를 연결합니다. 초점이 흐려지는 양상은 염색마다 다르므로, 등급을 예측하려면 염색 이름이 필요합니다.
- TIFF, PNG, JPEG 영상을 읽어 전체 시야를 RGB PNG로 저장합니다.
- 염색은 폴더 전체에 하나(stain), 채널별(channel_map), 영상별(sample_sheet.csv) 중 한 가지 방법으로 지정합니다.
- RGB 영상의 R, G, B 채널이나 OME-TIFF의 C축 채널을 분리해 채널마다 따로 평가할 수 있습니다.
- 영상 목록, 원본 이름, 염색 이름을 manifest.csv에 기록합니다.

### 내용(영문)
Converts fluorescence microscopy images into PNG files that FluoCLIP reads and links a stain to each image or channel. Focus degrades differently for each stain, so the stain name is needed to predict the rank.
- TIFF, PNG and JPEG images are read and the whole field of view is saved as an RGB PNG.
- Stains are given in one of three ways: one stain for the folder (stain), per channel (channel_map), or per image (sample_sheet.csv).
- The R, G and B channels of RGB images or the C-axis channels of OME-TIFF files can be split and assessed one by one.
- The image list, original names and stains are written to manifest.csv.

### 입출력 / 파라미터
| 탭 | 필수 | 형식 | Name | Value | Description | English Description |
|---|---|---|---|---|---|---|
| Input | Required | Directory | input_dir | ${INPUT_DIR} | 원본 영상(TIFF, PNG, JPEG) 폴더. 영상이나 채널마다 염색이 다르면 같은 폴더에 sample_sheet.csv를 함께 둠 | Folder of original images (TIFF, PNG, JPEG); put sample_sheet.csv in the same folder when stains differ between images or channels |
| Output | Required | Directory | output_dir | ${OUTPUT_DIR}/fluoclip_prepare | 결과 폴더(images/*.png, manifest.csv) | Output folder (images/*.png, manifest.csv) |
| Option | Optional | List | stain | | 샘플시트가 없을 때 폴더 전체에 적용할 염색 하나(Alexa-488, Hoechst-34580, Alexa-647, Cy3) | One stain for the whole folder when there is no sample sheet (Alexa-488, Hoechst-34580, Alexa-647, Cy3) |
| Option | Optional | String | channel_map | | 샘플시트가 없을 때 채널과 염색의 대응. 예: R=Alexa-647,G=Alexa-488,B=Hoechst-34580 또는 C0=Alexa-488,C1=Cy3 | Channel-to-stain map when there is no sample sheet, e.g. R=Alexa-647,G=Alexa-488,B=Hoechst-34580 or C0=Alexa-488,C1=Cy3 |

등록 메모: stain과 channel_map의 Default Value는 반드시 비웁니다. 값이 넘어가면 샘플시트가 있는 폴더에서 "use --stain or --channel-map with an input folder without a sample sheet" 오류로 멈춥니다(2026-12-08 확인). List에서 기본값을 비울 수 없으면 stain을 String으로 등록합니다.

### 샘플시트
| 항목 | 국문 | 영문 |
|---|---|---|
| 제목 | 영상별 염색 정보 (sample_sheet.csv) | Stains per image (sample_sheet.csv) |
| 예시 제목 | sample_sheet.csv | sample_sheet.csv |

샘플시트 본문(국문):

한 행이 영상 또는 채널 하나인 CSV 파일(UTF-8)이며, 첫 행은 열 이름입니다. 원본 영상 폴더 안에 sample_sheet.csv라는 이름으로 둡니다.
- sample_id (필수): 영상 또는 채널의 고유 이름. 같은 이름을 두 번 쓸 수 없음
- image_path (필수): 원본 영상 폴더 기준의 파일 경로
- stain (필수): Alexa-488, Hoechst-34580, Alexa-647, Cy3 중 하나
- channel (선택): 채널을 나눠 평가할 때 쓰는 채널 이름. RGB 영상은 R, G, B, OME-TIFF는 C0, C1처럼 0부터 시작하는 번호이며 채널마다 한 행을 작성

샘플시트 본문(영문):

A CSV file (UTF-8) with one row per image or channel and column names in the first row. Save it as sample_sheet.csv in the folder of original images.
- sample_id (required): unique name of the image or channel
- image_path (required): file path relative to the folder of original images
- stain (required): one of Alexa-488, Hoechst-34580, Alexa-647 and Cy3
- channel (optional): channel to assess separately; R, G or B for RGB images, or C0, C1 and so on (counted from 0) for OME-TIFF files, with one row per channel

예시 본문:
```
sample_id,image_path,stain
sample_01,sample_01.tif,Hoechst-34580
sample_02,sample_02.tif,Hoechst-34580
sample_03,sample_03.tif,Alexa-647
sample_04,sample_04.tif,Alexa-488
sample_05,sample_05.tif,Alexa-647
sample_06,sample_06.tif,Alexa-647
sample_07,sample_07.tif,Alexa-488
sample_08,sample_08.tif,Cy3
sample_09,sample_09.tif,Alexa-488
sample_10,sample_10.tif,Cy3
sample_11,sample_11.tif,Hoechst-34580
sample_12,sample_12.tif,Cy3
```

### 주요 사항
| 국문 | 영문 |
|---|---|
| 지원하는 염색은 Alexa-488, Hoechst-34580, Alexa-647, Cy3 네 가지입니다. 다른 이름을 쓰면 실행이 멈춥니다. | Four stains are supported: Alexa-488, Hoechst-34580, Alexa-647 and Cy3. Any other name stops the run. |
| sample_sheet.csv를 쓰면 stain과 channel_map은 비워 주세요. 샘플시트가 없으면 stain과 channel_map 중 하나를 입력합니다. | Leave stain and channel_map empty when you use sample_sheet.csv; without it, fill in one of the two. |
| 샘플시트 없이 실행하면 폴더 바로 아래의 영상만 읽고 하위 폴더는 읽지 않습니다. 확장자만 다른 같은 이름의 영상이 있으면 멈춥니다. | Without a sample sheet only images directly in the folder are read, not those in subfolders, and images that differ only in extension stop the run. |
| 일반 TIFF는 첫 페이지만 읽습니다. 채널을 지정하는 OME-TIFF는 Z축과 시간축이 하나여야 하므로, 여러 장이면 분석할 단면과 시점을 따로 저장해 주세요. | Only the first page of an ordinary TIFF is read. An OME-TIFF with selected channels must have a single Z plane and time point, so save the plane and time point to analyze as a separate file. |
| 여러 신호를 합쳐 만든 표시용 영상에서는 채널별 신호를 되돌릴 수 없습니다. 채널이 분리된 원본을 넣어 주세요. | Separate signals cannot be recovered from a merged display image; use originals that keep the channels apart. |

### 분석 개념 이미지
그림: `docs/FluoCLIP/portal_images/fluoclip_prepare_concept.png`

- 레전드(국문): **그림. 영상과 염색 정보를 FluoCLIP 입력으로 준비합니다.** TIFF, PNG, JPEG 영상과 염색·채널 정보를 받아 지정한 채널을 분리하고 전체 시야를 RGB PNG로 바꿉니다. 영상 또는 채널마다 염색 이름과 파일 경로를 manifest.csv에 기록합니다. 이화여대 CVLab 제공.
- 레전드(영문): **Figure. Images and stain information are prepared as FluoCLIP input.** TIFF, PNG or JPEG images come in with stain and channel information; selected channels are split and the whole field of view is converted to RGB PNG. The stain and file path of each image or channel are recorded in manifest.csv. Courtesy of Ewha CVLab.

### 스크립트 사용 예제
```
python3 fluoclip_prepare.py \
  --input_dir ${INPUT_DIR} \
  --output_dir ${OUTPUT_DIR}/fluoclip_prepare
```

### 주요 결과 이미지
예시 데이터는 마우스 뇌 조직 형광 영상 12장(염색 4종, 염색마다 3장)입니다.

**결과 1. 변환된 영상**
- 결과 파일: `images/sample_10.png`

그림: `docs/FluoCLIP/portal_images/fluoclip_prepare_result_1.png`

- 레전드(국문): **PNG로 변환된 형광 영상.** Cy3로 염색한 마우스 뇌 조직 영상(sample_10)입니다. 원본 TIFF의 전체 시야를 자르지 않고 PNG로 바꾸며, 이 영상으로 초점 등급을 예측합니다. 예시 데이터에서는 영상 12장이 모두 변환되었습니다. 영상: 이화여대 CVLab 제공.
- 레전드(영문): **A fluorescence image converted to PNG.** Mouse brain tissue stained with Cy3 (sample_10). The whole field of the original TIFF is converted without cropping, and the focus rank is predicted from this image. In the example data all 12 images were converted. Image courtesy of Ewha CVLab.

**결과 2. 영상 목록**
- 결과 파일: `manifest.csv`

그림: `docs/FluoCLIP/portal_images/fluoclip_prepare_result_2.png`

- 레전드(국문): **영상마다 원본 파일과 염색을 기록한 목록.** 한 행이 영상 하나입니다. sample_id는 영상 이름, original_image는 원본 파일, prepared_image는 변환된 PNG, stain은 염색입니다. 염색이 잘못 적히면 등급도 달라질 수 있으므로 stain 열을 확인합니다. 예시 데이터에서는 12행이며 염색 4종이 3장씩 있습니다.
- 레전드(영문): **List of the original file and stain of each image.** Each row is one image: sample_id is its name, original_image the source file, prepared_image the converted PNG and stain the stain. Check the stain column, because a wrong stain can change the rank. The example data have 12 rows, three images for each of four stains.

---

## 2. fluoclip_inference

### 기본 정보
| 항목 | 국문 | 영문 |
|---|---|---|
| 모듈명 | fluoclip_inference | fluoclip_inference |
| 서브 타이틀 | AI 기반 초점 등급 예측 | AI-based focus rank prediction |
| 버전 | 1.0 | |
| 카테고리 대분류 | Quality_Control | Quality_Control |
| 카테고리 중분류 | Image_QC (신규) | Image_QC (new) |
| 태그 | fluorescence microscopy, focus quality assessment, vision-language model, deep learning, GPU | |
| 레퍼런스 URL | https://github.com/FluoCLIP/FluoCLIP | |
| 컨테이너 이미지 | fluoclip 1.0 | |
| 실행 스크립트 파일 | fluoclip_inference.py | |
| Processor Core (제안) | GPU, 4코어, 메모리 16GB | GPU, 4 cores, 16 GB of memory |

### 실행 이미지
이미지: fluoclip 1.0

| 항목 / Item | 값 / Value |
|---|---|
| DEF 파일 | `fluoclip_rank_ubuntu2204.def` (이화여대 CVLab 제공) |
| DEF Bootstrap | `docker` |
| DEF From | Ubuntu 22.04 (`ubuntu:22.04`) |
| conda 설치 도구 / installer | 사용 안 함 (Python 3.8.20 소스 설치, venv) / Not used (Python 3.8.20 built from source, venv) |

| 분석도구 | 버전 | 홈페이지 |
|---|---|---|
| FluoCLIP | 1.0 | https://github.com/FluoCLIP/FluoCLIP |
| CLIP (RN50) | 1.0 | https://github.com/openai/CLIP |
| Python | 3.8.20 | https://www.python.org/ |
| PyTorch (CUDA 11.3) | 1.10.1 | https://pytorch.org/ |
| torchvision | 0.11.2 | https://pytorch.org/vision/ |
| PyTorch Lightning | 1.6.3 | https://lightning.ai/ |
| NumPy | 1.21.5 | https://numpy.org/ |
| SciPy | 1.10.1 | https://scipy.org/ |
| Pillow | 9.5.0 | https://python-pillow.org/ |
| tifffile | 2023.4.12 | https://github.com/cgohlke/tifffile |

- **태그(키워드):** fluorescence microscopy, focus quality, FluoCLIP, PyTorch
- **내용(국문):** 형광현미경 영상의 초점 등급을 예측하는 FluoCLIP 실행 환경입니다. 영상 준비, GPU 추론, 결과 정리에 필요한 도구가 모두 들어 있습니다. 학습된 FluoCLIP 가중치(fluoclip_best.ckpt)는 이미지에 들어 있지 않으며 실행할 때 파일로 지정합니다.
- **내용(영문):** Runtime for FluoCLIP, which predicts focus ranks of fluorescence microscopy images. It holds everything needed for image preparation, GPU inference and the result table. The trained FluoCLIP weights (fluoclip_best.ckpt) are not in the image and are given as a file at run time.

### 내용(국문)
학습된 FluoCLIP 모델로 형광 영상이나 채널마다 초점 등급(0~9)을 예측합니다. 0이 가장 선명하고 9가 가장 흐립니다.
- 영상 특징을 그 염색의 등급별 텍스트 특징과 비교해 가장 비슷한 등급 하나를 고릅니다.
- 모델은 이미지와 텍스트의 관계를 학습한 CLIP을 바탕으로 하며, FluoMix의 마우스 뇌 조직 영상 25,967장으로 학습했습니다.
- 전체 시야를 256 × 256 픽셀로 줄인 뒤 가운데 224 × 224 영역으로 판정합니다.
- 예측 등급을 scores.json에 기록합니다.

### 내용(영문)
Predicts a focus rank (0 to 9) for each fluorescence image or channel with the trained FluoCLIP model. Rank 0 is the sharpest and 9 the most blurred.
- Image features are compared with the text features of every rank for that stain, and the most similar rank is chosen.
- The model builds on CLIP, which learned the relation between images and text, and was trained on 25,967 mouse brain tissue images of FluoMix.
- The whole field of view is resized to 256 × 256 pixels and the central 224 × 224 area is assessed.
- Predicted ranks are written to scores.json.

### 입출력 / 파라미터
| 탭 | 필수 | 형식 | Name | Value | Description | English Description |
|---|---|---|---|---|---|---|
| Input | Required | Directory | input_dir | ${OUTPUT_DIR}/fluoclip_prepare | 준비된 영상 폴더. 안에 manifest.csv(열: sample_id, prepared_image, stain)와 그 목록의 PNG(images/)가 있어야 함 | Folder of prepared images with manifest.csv (columns sample_id, prepared_image, stain) and the listed PNG files (images/) |
| Output | Required | Directory | output_dir | ${OUTPUT_DIR}/fluoclip_inference | 결과 폴더(scores.json, manifest.csv) | Output folder (scores.json, manifest.csv) |
| Input | Required | File | checkpoint | ${MODEL_DIR}/fluoclip_best.ckpt | 학습된 FluoCLIP 가중치(fluoclip_best.ckpt) | Trained FluoCLIP weights (fluoclip_best.ckpt) |
| Option | Optional | Integer | batch_size | 16 | 한 번에 추론할 영상 수 | Images per inference batch |

### 주요 사항
| 국문 | 영문 |
|---|---|
| 공식 가중치 fluoclip_best.ckpt만 쓸 수 있습니다. 파일이 다르거나 손상되면 "checkpoint SHA-256 mismatch" 오류로 멈춥니다. | Only the official weights fluoclip_best.ckpt are accepted; a different or damaged file stops the run with "checkpoint SHA-256 mismatch". |
| GPU에서만 실행됩니다. GPU 메모리가 부족하면 batch_size를 낮춰 주세요. | The module runs only on a GPU; lower batch_size if GPU memory runs out. |
| 모델은 마우스 뇌 조직 영상으로 학습했습니다. 다른 조직이나 촬영 조건에서는 등급이 덜 정확할 수 있으므로 원본 영상과 함께 확인해 주세요. | The model was trained on mouse brain tissue; ranks may be less accurate for other tissues or imaging conditions, so check them against the original images. |
| 영상의 가장자리는 판정에 쓰지 않습니다. 시야 일부만 흐린 영상은 등급에 드러나지 않을 수 있습니다. | The edges of the image are not assessed, and blur in only part of the field may not show in the rank. |
| 코드와 가중치는 비상업적 연구·교육·공공 목적으로 이용할 수 있습니다. 상업적 이용은 이화여대 CVLab과 별도 협의가 필요합니다. | The code and weights may be used for non-commercial research, education and public purposes; commercial use needs a separate agreement with Ewha CVLab. |

### 분석 개념 이미지
그림: `docs/FluoCLIP/portal_images/fluoclip_inference_concept.png`

- 레전드(국문): **그림. FluoCLIP은 염색을 먼저 배우고, 염색에 맞춘 초점 등급을 배웁니다.** 1단계(Stain-Grounding)에서는 염색 토큰을 영상 특징과 맞춰 염색별 텍스트 특징을 학습합니다. 2단계(Stain-Guided Ranking)에서는 1단계의 염색 정보로 등급 토큰을 조정해 염색마다 다른 초점 변화를 반영하고, 등급별 텍스트 특징과 영상 특징을 비교합니다. 자물쇠는 그 단계에서 학습하지 않고 고정한 부분입니다. 이 모듈은 학습이 끝난 2단계 모델로 예측만 합니다. Park H. et al., arXiv:2602.23791 (2026), Fig. 2 (CC BY-NC-SA 4.0).
- 레전드(영문): **Figure. FluoCLIP first learns the stains and then stain-specific focus ranks.** In Stage 1 (Stain-Grounding) stain tokens are aligned with image features to learn text features for each stain. In Stage 2 (Stain-Guided Ranking) the stain information adjusts the rank tokens so that they follow the focus behavior of each stain, and the text features of every rank are compared with the image features. Locks mark the parts kept fixed in that stage. This module only predicts, with the trained Stage 2 model. Park H. et al., arXiv:2602.23791 (2026), Fig. 2 (CC BY-NC-SA 4.0).
등록 메모: 출처 전체. Park H, Yoon J, Park S, Kim S, Jang S, Lee E, Kang D, Min D. FluoCLIP: Stain-Aware Focus Quality Assessment in Fluorescence Microscopy. arXiv:2602.23791 (2026), CVPR 2026. https://arxiv.org/abs/2602.23791, Fig. 2(그림 아래 설명 글만 잘라 냄). CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/), arXiv에서 확인(2026-12-08). 비상업 조건이라 유료 자료에는 쓰지 않습니다.

### 스크립트 사용 예제
```
python3 fluoclip_inference.py \
  --input_dir ${OUTPUT_DIR}/fluoclip_prepare \
  --output_dir ${OUTPUT_DIR}/fluoclip_inference \
  --checkpoint ${MODEL_DIR}/fluoclip_best.ckpt \
  --batch_size 16
```

### 주요 결과 이미지
예시 데이터는 마우스 뇌 조직 형광 영상 12장(염색 4종, 염색마다 3장)입니다.

**결과 1. 초점 등급 예측 예시**
- 결과 파일: `scores.json` (그림은 원본 영상에 등급을 붙여 만듦)

그림: `docs/FluoCLIP/portal_images/fluoclip_inference_result_1.png`

- 레전드(국문): **Cy3 영상 세 장의 예측 초점 등급.** 영상 아래 FocusRank가 예측 등급이며 숫자가 클수록 흐립니다. 세 장은 서로 다른 시야이므로 밝기나 구조가 아니라 선명한 정도를 봅니다. 예시 데이터에서는 sample_12가 1, sample_10이 5, sample_08이 9로 예측되었습니다. 이화여대 CVLab 제공.
- 레전드(영문): **Predicted focus ranks of three Cy3 images.** FocusRank below each image is the predicted rank; a larger number means more blur. The three images show different fields, so compare sharpness rather than brightness or structure. In the example data sample_12 was ranked 1, sample_10 ranked 5 and sample_08 ranked 9. Courtesy of Ewha CVLab.

---

## 3. fluoclip_report

### 기본 정보
| 항목 | 국문 | 영문 |
|---|---|---|
| 모듈명 | fluoclip_report | fluoclip_report |
| 서브 타이틀 | 초점 등급 결과표 정리 | Focus rank result table |
| 버전 | 1.0 | |
| 카테고리 대분류 | Quality_Control | Quality_Control |
| 카테고리 중분류 | Image_QC (신규) | Image_QC (new) |
| 태그 | fluorescence microscopy, focus quality assessment, focus rank, image quality control, result table | |
| 레퍼런스 URL | https://github.com/FluoCLIP/FluoCLIP | |
| 컨테이너 이미지 | fluoclip 1.0 | |
| 실행 스크립트 파일 | fluoclip_report.py | |
| Processor Core (제안) | HPC, 1코어, 메모리 8GB | HPC, 1 core, 8 GB of memory |

### 실행 이미지
이미지: fluoclip 1.0

| 항목 / Item | 값 / Value |
|---|---|
| DEF 파일 | `fluoclip_rank_ubuntu2204.def` (이화여대 CVLab 제공) |
| DEF Bootstrap | `docker` |
| DEF From | Ubuntu 22.04 (`ubuntu:22.04`) |
| conda 설치 도구 / installer | 사용 안 함 (Python 3.8.20 소스 설치, venv) / Not used (Python 3.8.20 built from source, venv) |

| 분석도구 | 버전 | 홈페이지 |
|---|---|---|
| FluoCLIP | 1.0 | https://github.com/FluoCLIP/FluoCLIP |
| CLIP (RN50) | 1.0 | https://github.com/openai/CLIP |
| Python | 3.8.20 | https://www.python.org/ |
| PyTorch (CUDA 11.3) | 1.10.1 | https://pytorch.org/ |
| torchvision | 0.11.2 | https://pytorch.org/vision/ |
| PyTorch Lightning | 1.6.3 | https://lightning.ai/ |
| NumPy | 1.21.5 | https://numpy.org/ |
| SciPy | 1.10.1 | https://scipy.org/ |
| Pillow | 9.5.0 | https://python-pillow.org/ |
| tifffile | 2023.4.12 | https://github.com/cgohlke/tifffile |

- **태그(키워드):** fluorescence microscopy, focus quality, FluoCLIP, PyTorch
- **내용(국문):** 형광현미경 영상의 초점 등급을 예측하는 FluoCLIP 실행 환경입니다. 영상 준비, GPU 추론, 결과 정리에 필요한 도구가 모두 들어 있습니다. 학습된 FluoCLIP 가중치(fluoclip_best.ckpt)는 이미지에 들어 있지 않으며 실행할 때 파일로 지정합니다.
- **내용(영문):** Runtime for FluoCLIP, which predicts focus ranks of fluorescence microscopy images. It holds everything needed for image preparation, GPU inference and the result table. The trained FluoCLIP weights (fluoclip_best.ckpt) are not in the image and are given as a file at run time.

### 내용(국문)
예측한 초점 등급을 원본 영상 이름, 염색 이름과 이어 하나의 표(results.csv)로 정리합니다. 후속 분석에 쓸 영상과 다시 촬영할 영상을 고를 때 씁니다.
- 영상 또는 채널마다 한 행이며, 열은 Image, Stain, FocusRank입니다.
- FocusRank는 0(가장 선명함)부터 9(가장 흐림)까지의 정수입니다.
- 영상 목록과 예측 결과가 하나라도 맞지 않으면 표를 만들지 않고 멈춥니다.

### 내용(영문)
Joins the predicted focus ranks with the original image names and stains into one table (results.csv), used to choose images for later analysis and images to take again.
- Each image or channel has one row with the columns Image, Stain and FocusRank.
- FocusRank is an integer from 0 (sharpest) to 9 (most blurred).
- If the image list and the predictions do not match exactly, the run stops without making a table.

### 입출력 / 파라미터
| 탭 | 필수 | 형식 | Name | Value | Description | English Description |
|---|---|---|---|---|---|---|
| Input | Required | Directory | input_dir | ${OUTPUT_DIR}/fluoclip_inference | 예측 결과 폴더. 안에 manifest.csv(영상 목록과 염색)와 scores.json(예측 등급)이 있어야 함 | Prediction folder with manifest.csv (image list and stains) and scores.json (predicted ranks) |
| Output | Required | Directory | output_dir | ${OUTPUT_DIR}/fluoclip_report | 결과 폴더(results.csv) | Output folder (results.csv) |

### 주요 사항
| 국문 | 영문 |
|---|---|
| 등급은 같은 염색과 같은 촬영 조건의 영상끼리 비교해 주세요. | Compare ranks between images with the same stain and imaging conditions. |
| 등급을 Good, Moderate, Bad처럼 나누는 기준은 정해져 있지 않습니다. 원본 영상을 보면서 실험 목적과 후속 분석에 맞게 정해 주세요. | There is no fixed cut-off for classes such as Good, Moderate and Bad; set it from the original images to suit your experiment and later analysis. |
| 채널을 나눠 평가한 경우 Image 열에 merged.tif [R]처럼 채널 이름이 붙습니다. | When channels are assessed separately, the Image column carries the channel name, as in merged.tif [R]. |

### 분석 개념 이미지
그림: `docs/FluoCLIP/portal_images/fluoclip_report_concept.png`

- 레전드(국문): **그림. 영상 목록과 예측 등급을 이어 최종 표를 만듭니다.** manifest.csv의 영상과 scores.json의 예측 등급을 준비된 영상 경로(prepared_image)로 맞춘 뒤, 원본 이름, 염색 이름, 초점 등급을 results.csv에 기록합니다. 이화여대 CVLab 제공.
- 레전드(영문): **Figure. The image list and the predicted ranks are joined into the final table.** Images in manifest.csv are matched to the ranks in scores.json by the path of the prepared image (prepared_image), and the original name, stain and focus rank are written to results.csv. Courtesy of Ewha CVLab.

### 스크립트 사용 예제
```
python3 fluoclip_report.py \
  --input_dir ${OUTPUT_DIR}/fluoclip_inference \
  --output_dir ${OUTPUT_DIR}/fluoclip_report
```

### 주요 결과 이미지
예시 데이터는 마우스 뇌 조직 형광 영상 12장(염색 4종, 염색마다 3장)입니다.

**결과 1. 영상별 초점 등급표**
- 결과 파일: `results.csv`

그림: `docs/FluoCLIP/portal_images/fluoclip_report_result_1.png`

- 레전드(국문): **영상 12장의 초점 등급.** Image는 원본 파일 이름, Stain은 염색, FocusRank는 예측 등급(0 가장 선명함, 9 가장 흐림)입니다. 같은 염색 안에서 등급이 높은 영상은 원본을 확인해 다시 촬영할지 정합니다. 예시 데이터에서는 등급 0~1이 4장, 5가 4장, 8~9가 4장이었습니다.
- 레전드(영문): **Focus ranks of the 12 images.** Image is the original file name, Stain the stain and FocusRank the predicted rank (0 sharpest, 9 most blurred). Within a stain, check the originals of high-ranked images and decide whether to take them again. In the example data four images were ranked 0 to 1, four ranked 5 and four ranked 8 to 9.
