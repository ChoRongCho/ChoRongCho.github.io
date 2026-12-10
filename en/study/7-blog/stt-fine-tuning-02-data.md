---
layout: blog-post
title: "STT Fine-Tuning 2. Preprocessing and Speech Endpoints"
date: 2026-12-10
references:
  - key: diarization
    text: "H. Bredin. pyannote.audio 2.1 Speaker Diarization Pipeline. Interspeech (2023)."
    url: "https://www.isca-archive.org/interspeech_2023/bredin23_interspeech.html"
  - key: alignment
    text: "M. Bain et al. WhisperX: Time-Accurate Speech Transcription of Long-Form Audio. Interspeech (2023)."
    url: "https://www.isca-archive.org/interspeech_2023/bain23_interspeech.html"
  - key: endpointing
    text: "A. Raux, M. Eskenazi. Optimizing Endpointing Thresholds using Dialogue Features in a Spoken Dialogue System. SIGdial (2008)."
    url: "https://aclanthology.org/W08-0101/"
  - key: augment
    text: "D. S. Park et al. SpecAugment: A Simple Data Augmentation Method for Automatic Speech Recognition. Interspeech (2019)."
    url: "https://www.isca-archive.org/interspeech_2019/park19e_interspeech.html"
---

When a recording contains both a person and a robot, a training example is **an audio segment paired with the words that are audible in that segment**. Suppose a person answers “Yes … I drank water.” A late cut might remove “Yes,” making the full answer an incorrect label for the clip. Check the speaker, boundaries and transcript together before training.

## From a dialogue recording to training examples

1. **Identify the target speaker.** Voice activity detection (VAD) identifies intervals containing speech. Speaker diarization assigns speaker labels to intervals to answer who spoke when. When voices overlap, a time cut alone rarely isolates one of them. Flag overlap and decide how to handle it under the transcription policy. {% include study-cite.html key="diarization" %}
2. **Set a transcription policy.** Editing an answer for readability and recording the words as spoken serve different purposes. Specify whether to keep filled pauses, repetitions and partial words. Apply consistent rules to the robot's speech, coughs and background noise.
3. **Split the audio and transcript together.** For a long answer, use checked word boundaries or pauses between sentences to fit the model's input range. Overlapping clips can preserve speech near a cut. When joining the recognizer's output, use timing or matching words to retain the overlap only once. Record cut points, the corresponding transcript and its review status so the same input can be reproduced. {% include study-cite.html key="alignment" %}

## Three times at the end of a turn

| Time | Meaning |
| --- | --- |
| End of speech | The last spoken sound ends. A human can check a sample, while the remaining boundaries can be estimated. |
| End of turn | The dialogue system decides to stop waiting for the answer. |
| End of the STT input | The last timestamp in the clip sent to the recognizer. |
{: .truth-table }

Cutting in as soon as a person pauses can lose the rest of their answer. The dialogue system can wait for a continuation and crop the recognition input when the turn ends. When evaluating the waiting policy, measure both extra latency and how often speech gets cut off. When evaluating the subsequent crop, check whether it preserves the final word and whether the remaining audio causes spurious text. {% include study-cite.html key="endpointing" %}

## Estimating the end of speech

| Signal | What it uses and where it can fail |
| --- | --- |
| STT timestamps | Find the recognized word corresponding to the reference ending. A missing or repeated word can break the match. |
| Forced alignment | Align a known transcript to the audio and locate the last label. Mismatches or low-confidence alignments can shift the boundary. |
| VAD | Use the end of the last detected speech interval. It may miss a quiet ending or mistake a later noise for speech. |
{: .truth-table }

Listen to a sample of clips where the methods agree as well as cases where they disagree. The methods may share an input problem and converge on the wrong endpoint. Keep automatically selected boundaries distinct from human-verified boundaries in the annotations. {% include study-cite.html key="alignment" %}

## Building paired inputs with different tails

Keep the start and reference transcript fixed for an answer and vary its end. If speech ends at 4.2 seconds and the file ends at 5.7 seconds, keeping up to two seconds after speech gives an actual tail of 1.5 seconds. The zero-tail input ends at 4.2 seconds. Both inputs should contain the same spoken answer so any output change can be related to the extra audio. A recorded tail may contain ambient sounds or reverberation. Treat it separately from artificial zeros.

Choose training augmentation to match the question. SpecAugment masks time intervals or frequency bands in the spectrogram while keeping the transcript. Training with recorded tails instead exposes the model to intervals after the last target word. Changing both at once makes their effects difficult to distinguish. {% include study-cite.html key="augment" %}

<div class="prevnext">
  <span>← <a href="{{ '/en/study/7-blog/stt-fine-tuning-01-models.html' | relative_url }}">1. Model Architectures and Adaptation</a></span>
  <span><a href="{{ '/en/study/7-blog/stt-fine-tuning-03-evaluation.html' | relative_url }}">3. Error Analysis and Experiment Design</a> →</span>
</div>
