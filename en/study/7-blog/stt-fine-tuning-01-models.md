---
layout: blog-post
title: "STT Fine-Tuning 1. Model Architectures and Adaptation"
date: 2026-12-10
references:
  - key: whisper
    text: "A. Radford et al. Robust Speech Recognition via Large-Scale Weak Supervision. ICML (2023), §§2–3."
    url: "https://proceedings.mlr.press/v202/radford23a.html"
  - key: ctc
    text: "A. Graves et al. Connectionist Temporal Classification. ICML (2006), §§2–3."
    url: "https://archive.air.cit.tum.de/2018/Main/Publications/Graves2006a.pdf"
  - key: lora
    text: "E. J. Hu et al. LoRA: Low-Rank Adaptation of Large Language Models. ICLR (2022), §4."
    url: "https://arxiv.org/abs/2106.09685"
  - key: adaptation
    text: "Y. Park, B. Lee. Fine-tuning Strategies for Automatic Speech Recognition of Low-Resource Speech with Autism Spectrum Disorder. Interspeech (2025)."
    url: "https://www.isca-archive.org/interspeech_2025/park25g_interspeech.html"
---

A short answer to a robot can include a hesitation or a quiet final word. The recording can also pick up the robot's voice and background noise. **Speech-to-text fine-tuning** adapts a pretrained recognizer using audio paired with transcripts from the target setting. Start by deciding which parts of the model to update and whose speech should demonstrate the benefit.

## From audio to text

Whisper converts audio to a **log-Mel spectrogram**, which describes how energy in different frequency bands changes over time. An encoder transforms those features. A decoder uses the encoded audio and preceding tokens to predict the next token. During training, it receives the preceding reference tokens and learns to assign greater probability to the correct continuation. During inference, its own output becomes part of the context. An early mistake or repetition can therefore affect the rest of the transcript. {% include study-cite.html key="whisper" %}

Models trained with connectionist temporal classification (**CTC**) assign a probability distribution over labels and a **blank** symbol to each input frame. Training sums the probabilities of alignment paths that collapse to the reference transcript, so it needs no timestamp for each label. For example, <code>A A blank B</code> and <code>A blank B B</code> both collapse to <code>AB</code>. The path <code>A blank A</code> becomes <code>AA</code>. The CTC blank is an alignment symbol. The next post covers the system decision about how long to wait for a speaker. {% include study-cite.html key="ctc" %}

## Which weights change?

| Method | What training changes |
| --- | --- |
| Full fine-tuning | All pretrained encoder and decoder weights |
| Selective fine-tuning | Existing weights in selected parts, such as the encoder |
| LoRA | Small matrix pairs attached to selected layers while the pretrained weights stay frozen |
{: .truth-table }

LoRA represents a weight update as the product of two small matrices. Their shared inner dimension is the **rank**. In the same layer, a higher rank means more trainable parameters and a broader set of possible updates. Choosing the query and value projections in attention is a separate decision from choosing which encoder or decoder layers to adapt. The same rank applied to different layers defines a different training condition. {% include study-cite.html key="lora" %}

<p>In the original LoRA formulation, the effective weights are \(W_0+(\alpha/r)BA\). Training updates \(B\) and \(A\) while keeping \(W_0\) fixed. Here \(r\) is the rank and \(\alpha/r\) scales the update. For one \(768\times768\) projection with rank 8, the number of trainable weights is \(768\times8+8\times768=12{,}288\). That is about 2.1% of the 589,824 weights in the original matrix.</p>

Fewer trainable parameters generally reduce optimizer state and the size of the saved update. Activations, input length and batch size also affect peak memory. If the main difficulty is adapting to the acoustic setting, an encoder-only run is one option. If the main problem is repeated text at the end of an answer, examine the decoder and inference settings too. One Korean low-resource speech study compared full and selective fine-tuning alongside several choices of LoRA layers. Evaluate the choices on audio from the intended setting. {% include study-cite.html key="adaptation" %}

## Shared versus personalized models

A **shared model** trained on a group of speakers should be tested on speakers it has never seen if it is meant for new users. A speaker-disjoint split assigns all sessions from a person to one of training, validation or test. A **personalized model** receives additional training on the target user's speech. Reserve separate sessions from that user for testing. Comparing the shared and personalized models on the same held-out recordings isolates the benefit of personalization.

If the deployment setting is conversation, include spontaneous speech in the test set even when training includes read sentences. Repeated prompts and augmented copies of one recording can inflate performance if they cross split boundaries. Split before augmentation and augment the training set only. Use validation to choose the learning rate, layers and checkpoint, then use the test set for final evaluation.

<div class="prevnext">
  <span>← <a lang="ko" href="{{ '/en/study/7-blog/' | relative_url }}">잡동사니</a></span>
  <span><a href="{{ '/en/study/7-blog/stt-fine-tuning-02-data.html' | relative_url }}">2. Preprocessing and Speech Endpoints</a> →</span>
</div>
