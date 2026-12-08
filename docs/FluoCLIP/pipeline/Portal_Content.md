# FluoCLIP 파이프라인 포탈 등록 콘텐츠

KOBIC 포탈의 FluoCLIP 파이프라인 상세 페이지에 들어갈 국문/영문 원고입니다. 이화여대 CVLab의 등록자료(1.0 초점등급, 2026-12-08)를 기준으로 썼습니다.

---

## 0. 파이프라인 등록 항목 / Registration

| 항목 | 값 |
|---|---|
| Pipeline Name | `FluoCLIP_Focus_QC` |
| 서브 타이틀(국문) | 형광현미경 초점 품질 평가 |
| 서브 타이틀(영문) | Fluorescence focus quality assessment |
| 구성 모듈 | fluoclip_prepare → fluoclip_inference (GPU) → fluoclip_report |
| Version | 1.0 |
| Reference | https://arxiv.org/abs/2602.23791 |
| Keyword(태그) | fluorescence microscopy, focus quality assessment, image quality control, bioimaging, stain-aware analysis, vision-language model, deep learning |
| 대분류 / 중분류 | Bioimaging / Microscopy_Image_QC (이화여대 제안, 신규) |
| 대표 이미지 | `docs/FluoCLIP/portal_images/fluoclip_inference_result_1.png` (Cy3 영상 세 장과 초점 등급) |

등록 메모: 파이프라인 이름은 이화여대가 정한 이름을 그대로 씁니다. 대표 이미지는 예제 영상의 공개 허락을 받은 뒤 올립니다.

---

## 1. 파이프라인 소개 / Introduction

### 국문
FluoCLIP_Focus_QC는 형광현미경 영상의 초점이 얼마나 선명한지 AI로 평가하는 파이프라인입니다. 형광 영상(TIFF, PNG, JPEG)과 염색 정보를 받아 영상이나 채널을 분석용 PNG로 준비하고(fluoclip_prepare), GPU에서 FluoCLIP 모델로 초점 등급을 예측한 뒤(fluoclip_inference), 영상별 등급을 하나의 표로 정리합니다(fluoclip_report). FluoCLIP은 이미지와 텍스트의 관계를 학습한 CLIP을 바탕으로 이화여대 연구팀이 개발한 모델로, 염색마다 다른 초점 변화를 반영합니다. 결과로 영상마다 0(가장 선명함)부터 9(가장 흐림)까지의 등급을 얻어, 후속 분석에 쓸 영상과 다시 촬영할 영상을 고르는 데 활용할 수 있습니다.

### English
FluoCLIP_Focus_QC uses AI to assess how sharply fluorescence microscopy images are in focus. From fluorescence images (TIFF, PNG or JPEG) and their stains, it prepares each image or channel as a PNG (fluoclip_prepare), predicts focus ranks with the FluoCLIP model on a GPU (fluoclip_inference), and collects the ranks in one table (fluoclip_report). FluoCLIP was developed by a research team at Ewha Womans University on top of CLIP, which learned the relation between images and text, and it accounts for the way focus changes with each stain. Every image gets a rank from 0 (sharpest) to 9 (most blurred), which helps choose images for later analysis and images to take again.

---

## 2. 분석 목표 / Analysis goals

### 국문
**형광현미경 영상의 초점을 평가할 때 확인할 수 있는 세 가지 분석 목표**

**01 어떤 영상이 선명하고 어떤 영상이 흐린가**
영상마다 0부터 9까지 초점 등급을 매깁니다. 많은 영상을 눈으로 하나씩 보지 않고도 흐린 영상을 먼저 찾을 수 있습니다.

**02 염색에 따라 초점은 어떻게 다른가**
초점이 흐려지는 양상은 염색마다 다릅니다. Hoechst-34580, Alexa-488, Cy3, Alexa-647의 특성을 반영해 등급을 예측합니다.

**03 다채널 영상에서 어느 채널의 초점이 나쁜가**
RGB 영상이나 OME-TIFF의 채널을 나눠 채널마다 따로 평가합니다. 같은 시야에서 초점이 맞지 않은 채널을 찾을 수 있습니다.

### English
**Three questions focus assessment of fluorescence images can answer**

**01 Which images are sharp and which are blurred?**
Each image gets a focus rank from 0 to 9, so blurred images can be found first without checking every image by eye.

**02 How does focus differ between stains?**
Focus degrades differently for each stain. Ranks are predicted with the characteristics of Hoechst-34580, Alexa-488, Cy3 and Alexa-647 taken into account.

**03 Which channel of a multichannel image is out of focus?**
Channels of RGB images and OME-TIFF files are split and assessed one by one, which shows the channels that are out of focus in the same field.

---

## 3. 분석 흐름 / Analysis workflow

그림: `docs/FluoCLIP/portal_images/pipeline_focus_rank.png`

### 대체 텍스트 (alt)
- 국문: FluoCLIP_Focus_QC 흐름도. fluoclip_prepare가 영상과 염색 정보를 준비하고, fluoclip_inference가 GPU에서 초점 등급을 예측하며, fluoclip_report가 results.csv로 정리함.
- English: FluoCLIP_Focus_QC workflow. fluoclip_prepare prepares images and stains, fluoclip_inference predicts focus ranks on a GPU, and fluoclip_report writes results.csv.

---

## 4. 분석 개념 / Analysis concept

그림: `docs/FluoCLIP/portal_images/fluoclip_inference_concept.png`

### 국문 (그림 설명)
**그림. FluoCLIP은 염색을 먼저 배우고, 염색에 맞춘 초점 등급을 배웁니다.** 1단계(Stain-Grounding)에서는 염색 토큰을 영상 특징과 맞춰 염색별 텍스트 특징을 학습합니다. 2단계(Stain-Guided Ranking)에서는 이 염색 정보로 등급 토큰을 조정하고, 등급별 텍스트 특징과 영상 특징을 비교해 초점 등급을 정합니다. 자물쇠는 그 단계에서 고정한 부분입니다. Park H. et al., arXiv:2602.23791 (2026), Fig. 2 (CC BY-NC-SA 4.0).

### English (figure legend)
**Figure. FluoCLIP first learns the stains and then stain-specific focus ranks.** In Stage 1 (Stain-Grounding) stain tokens are aligned with image features to learn text features for each stain. In Stage 2 (Stain-Guided Ranking) this stain information adjusts the rank tokens, and the text features of every rank are compared with the image features to decide the focus rank. Locks mark the parts kept fixed in that stage. Park H. et al., arXiv:2602.23791 (2026), Fig. 2 (CC BY-NC-SA 4.0).

### 대체 텍스트 (alt)
- 국문: FluoCLIP 개념도. 위: 염색 토큰과 영상 특징을 맞추는 1단계. 아래: 염색 정보로 등급을 조정해 영상과 비교하는 2단계.
- English: FluoCLIP concept. Top: Stage 1 aligns stain tokens with image features. Bottom: Stage 2 adjusts ranks by stain and compares them with the image.

---

## 5. 주요 사항 (파이프라인) / Key notes (pipeline)

### 국문
1. **입력은 형광현미경 영상과 염색 정보입니다.** TIFF, PNG, JPEG를 지원하며, 염색은 Alexa-488, Hoechst-34580, Alexa-647, Cy3 네 가지입니다.
2. **염색 정보는 한 가지 방법으로만 지정합니다.** 폴더 전체가 같은 염색이면 stain, 채널마다 다르면 channel_map, 영상마다 다르면 sample_sheet.csv를 씁니다.
3. **초점 등급은 0이 가장 선명하고 9가 가장 흐립니다.** 같은 염색과 촬영 조건의 영상끼리 비교하고, 사용할 영상의 기준은 원본을 보면서 실험 목적에 맞게 정해 주세요.
4. **모델은 마우스 뇌 조직 영상으로 학습했습니다.** 다른 조직이나 촬영 조건에서는 등급이 덜 정확할 수 있습니다.
5. **fluoclip_inference는 GPU 환경에서 실행하며 학습된 가중치 fluoclip_best.ckpt가 필요합니다.** 나머지 두 모듈은 CPU로 실행합니다.
6. **비상업적 연구·교육·공공 목적으로 이용할 수 있습니다.** 상업적 이용은 이화여대 CVLab과 별도 협의가 필요합니다.

### English
1. **The inputs are fluorescence microscopy images and their stains.** TIFF, PNG and JPEG are supported, with four stains: Alexa-488, Hoechst-34580, Alexa-647 and Cy3.
2. **Give the stains in one way only.** Use stain when the whole folder has one stain, channel_map when stains differ by channel, and sample_sheet.csv when they differ by image.
3. **Focus rank 0 is the sharpest and 9 the most blurred.** Compare images with the same stain and imaging conditions, and set the cut-off for usable images from the originals to suit your experiment.
4. **The model was trained on mouse brain tissue images.** Ranks may be less accurate for other tissues or imaging conditions.
5. **fluoclip_inference runs on a GPU environment and needs the trained weights fluoclip_best.ckpt;** the other two modules run on CPUs.
6. **The pipeline may be used for non-commercial research, education and public purposes.** Commercial use needs a separate agreement with Ewha CVLab.
