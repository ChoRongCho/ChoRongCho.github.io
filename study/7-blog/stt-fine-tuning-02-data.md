---
layout: blog-post
title: "STT 파인튜닝 2. 전처리와 발화 종료점"
date: 2026-12-10
references:
  - key: diarization
    text: "H. Bredin. pyannote.audio 2.1 Speaker Diarization Pipeline. Interspeech (2023)."
    url: "https://www.isca-archive.org/interspeech_2023/bredin23_interspeech.html"
  - key: alignment
    text: "M. Bain 외. WhisperX: Time-Accurate Speech Transcription of Long-Form Audio. Interspeech (2023)."
    url: "https://www.isca-archive.org/interspeech_2023/bain23_interspeech.html"
  - key: endpointing
    text: "A. Raux, M. Eskenazi. Optimizing Endpointing Thresholds using Dialogue Features in a Spoken Dialogue System. SIGdial (2008)."
    url: "https://aclanthology.org/W08-0101/"
  - key: augment
    text: "D. S. Park 외. SpecAugment: A Simple Data Augmentation Method for Automatic Speech Recognition. Interspeech (2019)."
    url: "https://www.isca-archive.org/interspeech_2019/park19e_interspeech.html"
---

사람과 로봇의 대화를 하나의 파일로 받았다면, 학습 자료의 기본 단위는 **전사할 구간과 그 구간에서 실제로 들리는 말**의 쌍이다. 사람이 “네 … 물 마셨어요”라고 답한 예에서 시작점을 늦게 잡아 “네”가 빠졌다면, 그 조각에 온전한 답변을 라벨로 달 수 없다. 학습 전에 화자, 경계, 전사를 함께 확인한다.

## 한 대화에서 학습 쌍 만들기

1. **전사할 화자를 정한다.** 음성 활동 검출(VAD)은 말소리가 있는 구간을 찾는다. 화자 분할(speaker diarization)은 누가 언제 말했는지 구간에 화자 표지를 붙인다. 두 사람이 동시에 말하면 단순한 시간 절단으로 한 사람의 음성만 얻기 어렵다. 겹침으로 표시하고, 포함할지 별도 정책으로 정한다. {% include study-cite.html key="diarization" %}
2. **전사 정책을 고정한다.** 사람의 말을 받아쓰는 것이 목적이라면 문장을 자연스럽게 고치는 작업과 들린 말을 기록하는 작업을 구분한다. 머뭇거림, 반복, 잘린 단어 등을 남길지 명시한다. 로봇의 말, 기침, 생활 소음도 작업에 맞춰 정해 둔 기준으로 일관되게 처리한다.
3. **음성 조각과 전사를 함께 자른다.** 긴 답변을 모델의 입력 범위에 맞춰 나눌 때는 단어 중간보다 검수한 단어 경계나 문장 사이 쉼을 고른다. 겹치는 입력을 사용하면 경계 부근의 말을 살릴 수 있다. 추론 결과를 이을 때는 시간 위치나 일치하는 단어를 이용해 겹친 부분을 한 번만 남긴다. 절단 시각·기준 전사·검수 상태는 표로 남겨 같은 입력을 재현할 수 있게 한다. {% include study-cite.html key="alignment" %}

## 세 가지 종료 시각을 구분한다

| 시각 | 의미 |
| --- | --- |
| 실제 말끝 | 마지막 말소리가 끝나는 시각이다. 사람의 청취로 표본을 검수하고, 나머지는 추정할 수 있다. |
| 대화 종료 | 시스템이 답변을 다 들었다고 판단해 기다리기를 멈추는 시각이다. |
| STT 입력 끝 | 음성인식 모델에 건네는 조각의 마지막 시각이다. |
{: .truth-table }

사람이 생각하느라 잠깐 쉬었을 때 대화 시스템이 바로 끼어들면 뒷말을 놓친다. 여유 있게 기다리는 정책을 두면서도, 턴이 끝난 뒤 STT에는 필요한 부분만 넘길 수 있다. 대화 종료 규칙 자체를 평가할 때는 추가 대기 시간과 발화가 잘리는 빈도를 같이 본다. 턴이 끝난 뒤의 절단을 평가할 때는 마지막 말이 보존되는지와 뒤 소리에서 불필요한 문자가 생기는지를 본다. {% include study-cite.html key="endpointing" %}

## 실제 말끝을 추정하는 방법

| 단서 | 쓰는 정보와 놓치기 쉬운 경우 |
| --- | --- |
| STT 타임스탬프 | 기준 전사 마지막 부분에 대응하는 인식 단어의 끝을 찾는다. 모델이 끝 단어를 누락하거나 반복하면 대응이 틀릴 수 있다. |
| 강제 정렬 | 이미 아는 기준 전사를 음성에 맞춰 마지막 기호의 끝을 찾는다. 전사가 실제 말과 다르거나 정렬 신뢰도가 낮으면 경계가 어긋날 수 있다. |
| VAD | 마지막으로 감지한 말소리 구간의 끝을 사용한다. 작은 끝말을 놓치거나 뒤의 소음을 말로 볼 수 있다. |
{: .truth-table }

후보가 비슷한 구간과 크게 다른 구간을 각각 표본으로 뽑아 원본을 듣는다. 서로 다른 방법이 같은 경계를 내도, 입력 문제나 공통된 오류로 함께 틀릴 수 있다. 따라서 자동으로 선택한 경계와 사람이 확인한 경계는 구분해 기록한다. {% include study-cite.html key="alignment" %}

## 말끝 뒤 소리를 비교하는 입력 만들기

한 답변에서 시작점과 정답 전사를 고정하고 끝만 바꾼다. 예를 들어 말끝이 4.2초이고 파일이 5.7초에 끝나면, 말끝 뒤 최대 2초를 남기는 입력은 5.7초에서 끝난다. 실제로 추가된 길이는 1.5초이다. **말끝 뒤 0초** 조건은 4.2초에서 자른 입력이다. 양쪽에 같은 말을 넣어 두면 전사 차이를 뒤 소리 유무와 연결해 해석할 수 있다. 실제 녹음의 공백에는 생활 소음이나 잔향이 섞이므로 인위적으로 채운 무음과는 조건을 구분한다.

학습용 증강도 목표에 맞춘다. SpecAugment는 스펙트로그램의 일부 시간이나 주파수 대역을 가리면서 같은 전사를 사용한다. 말끝 뒤의 생활 소음을 남겨 두는 학습은 음성 자체가 없는 부분에서 글자를 늘리지 않도록 다루는 문제다. 두 조건을 한꺼번에 바꾸면 어느 쪽이 영향을 주었는지 알기 어렵다. {% include study-cite.html key="augment" %}

<div class="prevnext">
  <span>← <a href="{{ '/study/7-blog/stt-fine-tuning-01-models.html' | relative_url }}">1. 모델 구조와 학습 방법</a></span>
  <span><a href="{{ '/study/7-blog/stt-fine-tuning-03-evaluation.html' | relative_url }}">3. 오류 분석과 실험 설계</a> →</span>
</div>
