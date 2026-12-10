---
layout: blog-post
title: "STT Fine-Tuning 3. Error Analysis and Experiment Design"
date: 2026-12-10
references:
  - key: sctk
    text: "NIST. Speech Recognition Scoring Toolkit (SCTK), sclite."
    url: "https://github.com/usnistgov/SCTK/blob/master/doc/sclite.htm"
  - key: nonspeech
    text: "M. Barański et al. Investigation of Whisper ASR Hallucinations Induced by Non-Speech Audio. ICASSP (2025)."
    url: "https://arxiv.org/abs/2501.11378"
  - key: calm
    text: "Y. Wang et al. Calm-Whisper: Reduce Whisper Hallucination on Non-Speech by Calming Crazy Heads Down. Interspeech (2025)."
    url: "https://www.isca-archive.org/interspeech_2025/wang25b_interspeech.html"
---

If a recognizer adds “yes” after the spoken answer “I drank water,” the edit is an insertion. Listening to the audio helps explain why. The model might have produced a word from noise after speech. It might also have transcribed something a robot or a bystander actually said. The cause determines whether to examine model adaptation or the audio passed to the recognizer.

## What CER and WER count

Align the reference and hypothesis, then count **substitutions** for changed units, **deletions** for missing reference units and **insertions** for extra units. Keep the direction from reference to hypothesis consistent. Character error rate (CER) and word error rate (WER) use the same formula with different units. For Korean WER, a common choice is the space-delimited unit called an <em>eojeol</em>. {% include study-cite.html key="sctk" %}

<p>\[
  \text{Error rate} = 100 \frac{S + D + I}{N}\%
\]</p>

<p>\(S,D,I\) count substitutions, deletions and insertions. \(N\) is the number of reference units. Suppose the reference is <strong>물 마셨어요</strong> (“I drank water”) and the model adds <strong>네</strong> (“yes”). Ignoring spaces and punctuation, the five-character reference has one insertion, so CER is 20%. At the word level it is one insertion over two units, so WER is 50%. Apply the same normalization and tokenization to every condition.</p>

<p><strong>Corpus-level scoring</strong> divides total errors by total reference units, giving more influence to speakers with longer or more numerous recordings. <strong>Averaging by speaker</strong> computes each speaker's rate first and gives each speaker equal weight. An empty reference has \(N=0\), so for non-speech clips use a separate measure such as the fraction of clips with any text output.</p>

## From edit counts to causes

| Observation | What to check |
| --- | --- |
| Post-speech hallucination | Compare the recording and output to identify new text generated from non-speech after the last spoken word. |
| Another speaker's words appear | Check whether the robot or another person actually uttered the added text. |
| The final word or speech after a pause is missing | Compare the source recording with the clip the model received. Determine whether the crop removed speech or the model missed speech it received. |
{: .truth-table }

Two models can have the same insertion rate with different shares of repeated text and other-speaker words. Report both the **fraction of responses with a post-speech hallucination** and the **fraction with missing final speech**. Define the sample and labeling rules before checking the results. Whenever possible, pair the same responses across conditions. The position and duration of non-speech can affect the output and deserve separate reporting. {% include study-cite.html key="nonspeech" %}

## Separating cropping from fine-tuning

First run the same pretrained model on clips with the recorded tail, clips cropped at a human-verified endpoint and clips cropped automatically. The human-verified cut isolates what good boundaries can achieve. Its gap from the automatic cut can include cases where the detector missed a quiet last word or speech after a long pause.

Then pick one training method and train two models. One sees clips cropped at the end of speech and the other sees the same answers with their recorded tails. Hold the reference transcript, utterance start, cuts within long utterances, speaker split and initial checkpoint fixed. Evaluate each model on both forms of the same test clip.

| Model | Recorded tail | Automatic cut |
| --- | --- | --- |
| Pretrained baseline | Evaluate | Evaluate |
| Fine-tuned on speech-only clips | Evaluate | Evaluate |
| Fine-tuned with recorded tails | Evaluate | Evaluate |
{: .truth-table }

Compare cells in a row to estimate the effect of cropping at inference. Compare the two fine-tuned models within a column to estimate the effect of including tails in training. Keep decoding settings fixed and use the same test recordings and references across conditions. For uncertainty intervals, resample by speaker so that correlated recordings from one person stay together.

Clips containing no speech can be studied separately with empty transcripts. For a generative recognizer, check how the data loader and training loss represent the empty transcript and its end token. A clip containing speech followed by noise keeps the correct transcript of that speech. When adding non-speech clips, measure whether unwanted outputs fall and whether the model starts dropping quiet speech more often. Calm-Whisper illustrates adaptation of selected Whisper decoder attention heads with empty-labeled non-speech audio. Verify the effect on the intended conversation data. {% include study-cite.html key="calm" %}

<div class="prevnext">
  <span>← <a href="{{ '/en/study/7-blog/stt-fine-tuning-02-data.html' | relative_url }}">2. Preprocessing and Speech Endpoints</a></span>
  <span><a lang="ko" href="{{ '/en/study/7-blog/' | relative_url }}">잡동사니</a> →</span>
</div>
