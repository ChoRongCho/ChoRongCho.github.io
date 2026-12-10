# 2026-12-03 STT 전사 오류 분석 보고서

`main.tex`는 A4 단일 열 서식과 클릭 가능한 목차를 설정한다. 본문은 `section/`, 편집 오류 집계와 전처리 음성 구간 정의는 `appendix/`, 그래프와 절단 기준 도식은 `figure/`에 있다. `data/`는 보고서에 사용한 집계 CSV를 보관한다. [전사 실험과 분석 코드](../../code/02_fine_tuning/stt_evaluation/README.md)

XeLaTeX와 ko.TeX가 설치된 환경에서 저장소 루트에서 실행한다.

```bash
latexmk -cd -xelatex latex/03_stt_error_report_261203/main.tex
```

Whisper·Cohere 2B·Nano 비교는 `section/cohere_comparison.tex`에 있다. `data/cohere_comparison.csv`는 전체 Cohere 실행의 `code/02_fine_tuning/outputs/cohere_transcribe_full/summary.csv`에서 공백 조건을 행, 모델별 지표를 열로 정리한 집계표이다. 본문의 조건별 표와 그래프가 이 집계표를 읽는다.

동일한 형식의 모델별 누적 막대그래프와 `data/cer_breakdown_by_model.csv`를 다시 만들려면 저장된 전체 비교 및 TeamUNIVA 예비 비교 결과를 사용한다.

```bash
./run/run_docker.sh --cpu python3 latex/03_stt_error_report_261203/figure/plot_model_error_profiles.py
```

보고서의 집계는 응답별 전사와 전처리 시작점·종료점을 사용한다. 저장소 루트에서 아래 첫 명령으로 집계 CSV를 다시 계산하고, 두 번째 명령으로 `data/`의 집계표에서 PDF 그래프를 생성한다.

```bash
./run/run_docker.sh --cpu python -m stt_evaluation.speech_duration \
  --results-dir code/02_fine_tuning/outputs/tail_experiment
./run/run_docker.sh --cpu python latex/03_stt_error_report_261203/figure/plot_results.py
```

본문 그림과 부록의 문자 오류 유형 표는 같은 응답의 삽입·대치·삭제를 집계하였다. 집계 CSV에는 전체 문자 기준 비율과 화자별 평균·표준편차·중앙값·사분위수를 담았다. 참가자별 데이터셋 표는 같은 명령으로 생성한 `data/speaker_stats_0s.csv`를 읽는다.

```bash
./run/run_docker.sh --cpu python -m stt_evaluation.cer_breakdown \
  --results-dir code/02_fine_tuning/outputs/tail_experiment
```

원본 STT 로그와 0초·6초 재전사의 문자 오류를 같은 응답에서 비교하려면 아래 명령을 사용한다. 원본 로그에서 참가자 발화가 확인된 응답을 기준으로 표와 그림을 생성한다.

```bash
./run/run_docker.sh --cpu python -m stt_evaluation.original_transcripts \
  --results-dir code/02_fine_tuning/outputs/tail_experiment \
  --paired-csv code/02_fine_tuning/outputs/original_transcript_pairwise_local.csv
```
