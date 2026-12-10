# STT model 비교 + fine tuning

`main.tex`는 [2026-12-03 STT 전사 오류 분석 보고서](../03_stt_error_report_261203/main.pdf)와 같은 A4 단일 열 서식이다. 본문은
`section/`에 있다. `section/overview/`에는 Motivation, Related Work, Research Questions가 있다.
`section/study1/`에는 연구 개요·질문·설계·실험 로그·결과를,
`section/study3/`에는 배경·맥락 비교·삽입 오류 원인·발화 뒤 묵음·STT 개발을 담았다.
원본 그림은 `figure/`, 선행연구 메모는 `appendix/`에 있다. 본문 인용과 PDF의
참고문헌은 `ref.bib`의 BibTeX 항목을 사용한다.
[Notion 원본 PDF](../../stt-model-comparison-notion-original.pdf)와
[서식 변경 전 PDF](main-before-preprocess-format.pdf)를 보관한다.

## 빌드

XeLaTeX, BibTeX, ko.TeX, 나눔 글꼴이 설치된 환경에서 저장소 루트에서 실행한다.

```bash
latexmk -cd -xelatex latex/04_stt_model_comparison/main.tex
```

결과는 [main.pdf](main.pdf)에 저장된다.
