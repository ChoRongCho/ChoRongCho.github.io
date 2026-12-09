# 홈페이지 작업 기록

홈페이지를 다듬으면서 발견한 수정 사항을 아래에 한 줄씩 적고, 반영한 항목은 `[x]`로 표시합니다. 긴 초안이나 비교용 이미지는 이 폴더에 함께 보관합니다. `_worklog/`는 Git으로 관리하며 Jekyll이 홈페이지를 빌드할 때 제외합니다.

- [x] 프로젝트 목록과 사이드바의 네 링크를 새 폴더 이름에 맞춰 수정
- [x] CV를 바탕으로 About의 학력과 연구 관심사, Publications의 논문과 특허 출원, Projects의 과제별 역할과 기여를 정리
- [x] AI 입문 1-1·1-2를 보강하고 1-3 논리적 추론을 추가. 1-0부터 1-3까지 각 강의 마지막에 물류 예제 배치
- [x] 4장 Numeric Planning과 5장 Temporal Planning을 추가하고, 기존 TAMP와 Uncertainty 강의 주소를 6·7장으로 연결
- [x] 2-5 삭제 완화 강의를 보강하고 2-11 추상화 휴리스틱과 2-12 잠재 함수 휴리스틱을 추가. 세 강의에 2-3의 물류 문제를 공통 예제로 수록
- [x] Numeric Planning, Temporal Planning, Domain Independent Planner 순서로 3~5장을 재배치하고 이전 강의 주소를 새 주소로 연결
- [x] `assets/lecture/`의 강의·교재 다섯 종을 바탕으로 3장과 4장에 각각 다섯 절의 소목차, 참고 범위, 물류 예제 주제를 구성
- [x] Study 전체에 페이지별 [1] 인용과 하단 참고문헌 목록을 적용하고 새 강의의 인용 작성법을 README에 기록
- [x] 공통 헤더에 사이드바 접기·펼치기 버튼을 추가하고 상단 메뉴 글씨를 16px에서 18px로 조정
- [x] 사이드바가 데스크톱에서는 좌우로, 모바일에서는 위아래로 열리고 닫히도록 조정하고 시스템의 모션 줄이기 설정을 반영
- [x] 갤러리에 9월부터 12월까지의 사진 아홉 장을 추가하고, 각 미리보기에서 원본 사진을 열 수 있도록 연결
- [x] 59개 페이지의 한국어판과 영어판을 연결하고 공통 상단 헤더 오른쪽에 ENG/KOR 전환을 추가
- [x] 한국어판과 영어판의 사이드바 제목과 메뉴 항목을 영문으로 통일
- [x] Study의 TAMP 장을 삭제하고 Uncertainty를 6장으로 이동. 이전 불확실성 강의 주소를 새 주소로 연결하고 7장에 개인 블로그를 추가
- [x] 갤러리에 Isaac Sim 양팔 조작 영상과 미리보기 이미지를 추가하고 한국어·영어 페이지에서 WebM 재생을 확인
- [x] 양팔 조작 영상을 2배속으로 편집하고 우측 상단에 흰색 x2를 표시한 영상과 미리보기로 교체
- [x] 상단 메뉴 여섯 항목을 두 언어 모두 영문으로 표시하고 현재 언어의 페이지로 연결
- [x] Projects 목록과 사이드바에 IITP-LLM과 AGI를 추가하고 각 과제의 한국어·영어 상세 페이지를 연결
- [x] Study 7장의 이름을 한국어판과 영어판 모두 ‘잡동사니’로 통일
- [x] 불확실성 6-3~6-6에 MDP, POMDP, MCTS, POMCP 강의 목차를 추가하고 각 절을 원본 PDF의 해당 범위에 연결
- [x] 6장 전체를 6-0~6-10으로 재구성하고 베이지안 추론, 마르코프 연쇄, HMM·베이즈 필터, 몬테카를로 추정의 강의자료를 추가
- [x] 6-0~6-10의 한국어·영어 강의 본문을 작성하고 각 절 마지막에 통로 혼잡 관측과 배송 경로 선택 예제를 수록
- [x] Study 강의 23개의 한국어·영어 파일명을 강의 주제에 맞추고 이전 주소를 새 페이지로 연결
- [x] 갤러리 사진 원본 9장의 GPS 정보를 제거하고 Home에 대표 연구·양팔 조작 영상·Study 링크를 추가
- [x] 3-1과 4-2에 같은 배송 사례를 배터리 잔량 그래프와 출발 시간표로 설명하고 IITP-LLM·AGI 소개를 추가
- [x] 한국어판과 영어판 공통 헤더에 다크 모드 전환을 추가하고 브라우저에 설정을 저장
- [ ] Study 강의에 핵심 개념과 물류 예제를 설명하는 그림을 넣고 참고 자료 보강

다운로드한 강의자료는 `lecture-notes/`에 보관합니다. 홈페이지의 참고문헌은 대학에서 제공하는 원본으로 연결합니다.

- [Note 8 명제 논리와 추론](lecture-notes/cs188-sp24-note08.pdf) · [원본 PDF](https://inst.eecs.berkeley.edu/~cs188/archive/sp24/assets/notes/cs188-sp24-note08.pdf)
- [Note 9 일차 논리와 추론](lecture-notes/cs188-sp24-note09.pdf) · [원본 PDF](https://inst.eecs.berkeley.edu/~cs188/archive/sp24/assets/notes/cs188-sp24-note09.pdf)

### 6장 불확실성

| 강의 | 내려받은 자료 | 읽을 범위 |
| --- | --- | --- |
| 6-3 베이지안 추론 | [MIT 18.05 · Reading 11](lecture-notes/mit18-05-s22-reading11.pdf) | [1–8쪽 · 이산 가설의 사후분포와 순차 갱신](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class11-prep.pdf) |
| 6-4 마르코프 연쇄 | [Berkeley CS 188 · Note 14](lecture-notes/cs188-sp24-note14.pdf) | [1–4쪽 · 상태 전이와 정상분포](https://inst.eecs.berkeley.edu/~cs188/archive/sp24/assets/notes/cs188-sp24-note14.pdf) |
| 6-5 MDP | [Berkeley CS 188 · Note 17](lecture-notes/cs188-sp24-note17.pdf) | [1–6쪽 · MDP, 정책과 벨만 방정식](https://inst.eecs.berkeley.edu/~cs188/archive/sp24/assets/notes/cs188-sp24-note17.pdf) |
| 6-5 MDP | [Berkeley CS 188 · Note 18](lecture-notes/cs188-sp24-note18.pdf) | [1–6쪽 · 가치 반복과 정책 반복](https://inst.eecs.berkeley.edu/~cs188/archive/sp24/assets/notes/cs188-sp24-note18.pdf) |
| 6-6 HMM·베이즈 필터 | [Berkeley CS 188 · Note 15](lecture-notes/cs188-sp24-note15.pdf) | [1–6쪽 · 관측 모형, 전방 알고리즘과 상태 경로](https://inst.eecs.berkeley.edu/~cs188/archive/sp24/assets/notes/cs188-sp24-note15.pdf) |
| 6-8 몬테카를로 추정 | [Stanford CS234 · Lecture 3](lecture-notes/cs234-sp24-lecture03.pdf) | [7–16쪽 · 누적 보상과 몬테카를로 정책 평가](https://web.stanford.edu/class/cs234/CS234Spr2024/slides/lecture3post.pdf#page=7) |
| 6-8, 6-9 | [Berkeley CS 188 · Note 6](lecture-notes/cs188-sp24-note06.pdf) | [4–6쪽 · 롤아웃과 UCT](https://inst.eecs.berkeley.edu/~cs188/archive/sp24/assets/notes/cs188-sp24-note06.pdf#page=4) |
| 6-7, 6-9, 6-10 | [Fei Fang · Partially Observable Markov Decision Processes](lecture-notes/cmu-fang-sp18-pomdps.pdf) | [7–13쪽 · 신념 상태](https://www.andrew.cmu.edu/user/feif/08737S18/M4-3.pdf#page=7), [14–17쪽 · MCTS](https://www.andrew.cmu.edu/user/feif/08737S18/M4-3.pdf#page=14), [20–23쪽 · POMCP](https://www.andrew.cmu.edu/user/feif/08737S18/M4-3.pdf#page=20) |
