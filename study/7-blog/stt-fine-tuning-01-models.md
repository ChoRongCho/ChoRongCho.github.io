---
layout: blog-post
title: "STT 파인튜닝 1. 모델 구조와 학습 방법"
date: 2026-12-10
references:
  - key: whisper
    text: "A. Radford 외. Robust Speech Recognition via Large-Scale Weak Supervision. ICML (2023), §2–3."
    url: "https://proceedings.mlr.press/v202/radford23a.html"
  - key: ctc
    text: "A. Graves 외. Connectionist Temporal Classification. ICML (2006), §2–3."
    url: "https://archive.air.cit.tum.de/2018/Main/Publications/Graves2006a.pdf"
  - key: lora
    text: "E. J. Hu 외. LoRA: Low-Rank Adaptation of Large Language Models. ICLR (2022), §4."
    url: "https://arxiv.org/abs/2106.09685"
  - key: adaptation
    text: "Y. Park, B. Lee. Fine-tuning Strategies for Automatic Speech Recognition of Low-Resource Speech with Autism Spectrum Disorder. Interspeech (2025)."
    url: "https://www.isca-archive.org/interspeech_2025/park25g_interspeech.html"
---

로봇에게 답하는 짧은 말에는 생각하느라 생긴 쉼이나 작게 말한 끝부분이 있을 수 있다. 녹음에는 로봇 목소리와 주변 소음도 섞인다. **STT(Speech-to-Text) 파인튜닝**은 사전학습된 음성인식 모델에 대상 환경의 음성·전사 쌍을 추가로 학습시키는 일이다. 먼저 모델의 어느 부분을 갱신할지, 학습의 효과를 누구의 음성에서 확인할지 정한다.

## 음성에서 문자까지

Whisper는 음성을 **로그 멜 스펙트로그램**으로 바꾼다. 이 표현은 주파수 대역마다 에너지가 시간에 따라 어떻게 달라지는지를 보여준다. 인코더가 그 특징을 변환하면 디코더는 음성 표현과 앞선 토큰을 참고해 다음 토큰을 예측한다. 학습 중에는 기준 전사의 앞 토큰을 주고 다음 정답 토큰의 확률을 높인다. 추론 중에는 모델이 방금 만든 토큰이 다음 예측의 입력이 된다. 그래서 초반에 잘못 생성한 단어나 반복이 뒤쪽 출력에 영향을 줄 수 있다. {% include study-cite.html key="whisper" %}

CTC(Connectionist Temporal Classification)를 쓰는 모델은 입력 프레임마다 문자 등의 기호와 **blank**에 확률을 배정한다. 학습에서는 기준 전사로 접히는 여러 정렬 경로의 확률을 합산하므로, 각 글자가 어느 프레임에 있는지 표시할 필요가 없다. 예를 들어 <code>가 가 blank 나</code>와 <code>가 blank 나 나</code>는 둘 다 <code>가나</code>로 접히고, <code>가 blank 가</code>는 <code>가가</code>가 된다. CTC의 blank는 프레임과 출력 기호의 정렬에 쓰인다. 시스템이 얼마나 더 기다릴지 정하는 발화 종료 판정은 다음 편에서 다룬다. {% include study-cite.html key="ctc" %}

## 어떤 가중치를 갱신하는가

| 방법 | 학습 중 바뀌는 것 |
| --- | --- |
| 전체 파인튜닝 | 인코더와 디코더의 사전학습 가중치 전체를 갱신한다. |
| 선택적 파인튜닝 | 인코더나 디코더처럼 선택한 부분의 기존 가중치만 갱신한다. |
| LoRA | 기존 가중치를 고정하고 지정한 층에 붙인 작은 행렬 쌍을 학습한다. |
{: .truth-table }

LoRA는 기존 변환 행렬에 더할 변화량을 두 작은 행렬의 곱으로 나타낸다. 두 행렬을 잇는 내부 차원이 **랭크**이며, 같은 층에서는 랭크가 커질수록 학습할 파라미터 수와 허용되는 변화의 범위가 커진다. 어텐션의 Q·V 변환에 붙일지, 인코더와 디코더 중 어디에 붙일지도 따로 결정한다. 같은 랭크라도 적용 범위가 다르면 서로 다른 학습 조건이다. {% include study-cite.html key="lora" %}

<p>원래 LoRA의 표기로 쓰면 유효 가중치는 \(W_0+(\alpha/r)BA\)이다. \(W_0\)는 고정하고, 두 행렬 \(B,A\)만 학습한다. \(r\)은 랭크이고, \(\alpha/r\)은 변화량에 곱하는 스케일이다. 예를 들어 \(768\times768\) 변환 하나에 랭크 8을 쓰면 학습하는 가중치는 \(768\times8+8\times768=12{,}288\)개이다. 원래 행렬의 가중치 수인 589,824개의 약 2.1%에 해당한다.</p>

학습 가능한 파라미터가 적으면 일반적으로 옵티마이저 상태와 저장할 가중치의 크기를 줄일 수 있다. 실제 메모리에는 활성값과 입력 길이, 배치 크기도 영향을 준다. 음향 조건 적응이 문제라면 인코더만 갱신하는 실험을 해볼 수 있다. 말끝 반복이 문제라면 디코더와 추론 설정도 살펴본다. 한국어 저자원 음성 연구에서도 전체 학습, 선택적 학습, LoRA 적용 위치를 비교했다. 효과는 적용할 환경의 음성에서 확인한다. {% include study-cite.html key="adaptation" %}

## 공통 모델과 개인 모델

여러 화자로 학습한 **공통 모델**을 새 사용자에게 쓰려면 동일인의 모든 녹음 회차를 학습·검증·시험 중 한 집합에만 두는 **화자 단위 분할**을 사용한다. 특정 사용자의 음성으로 추가 학습하는 **개인 모델**은 그 사용자의 별도 녹음 회차를 시험에 남긴다. 공통 모델과 개인 모델을 해당 사용자의 같은 시험 음성에서 비교하면 개인화가 더한 효과를 볼 수 있다.

읽기 음성으로 학습하더라도 사용 환경이 대화라면 시험 자료에 자발화를 포함한다. 같은 문장이나 같은 녹음을 변형한 예시가 여러 집합에 들어가면 성능 추정이 부풀 수 있다. 원본을 먼저 나누고 학습 집합에만 증강을 적용한다. 학습률·학습할 층·체크포인트는 검증 집합으로 고르고, 그 선택을 마친 뒤 시험 집합을 사용한다.

<div class="prevnext">
  <span>← <a href="{{ '/study/7-blog/' | relative_url }}">잡동사니</a></span>
  <span><a href="{{ '/study/7-blog/stt-fine-tuning-02-data.html' | relative_url }}">2. 전처리와 발화 종료점</a> →</span>
</div>
