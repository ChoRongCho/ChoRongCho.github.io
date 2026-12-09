# Changmin Planning Notes

AI Planning과 Robotics를 공부하며 정리한 개인 홈페이지입니다. 연구 소개, 프로젝트, 논문 목록과 함께 AI 계획과 불확실성에 관한 학습 노트, 개인 글을 모은 ‘잡동사니’를 제공합니다.

- Website: [ChoRongCho.github.io](https://chorongcho.github.io/)
- Author: Changmin Park
- Affiliation: AIROBOTICS Lab, Sogang University
- Research interests: AI Planning, Robotics, TAMP, long-horizon robotic tasks

## Study 구성

| Chapter | 주제 | 현재 구성 |
| --- | --- | --- |
| 1 | Introduction to AI | Agent, Propositional Logic, First-Order Logic, Logical Inference |
| 2 | Classical AI Planning | Overview, Formalisms, PDDL, State/Plan Space, Relaxation, Planning Graph, Causal Graph, DTG, Landmarks, Complexity, Abstraction Heuristics, Potential Heuristics |
| 3 | [Numeric Planning](study/3-numeric-planning/index.html) | 개요 및 5개 절 구성 · PDDL 2.1 수치 모델, 평가 기준과 언어 제약, 전방 탐색, 구간 완화, 하위 목표와 회귀 |
| 4 | [Temporal Planning](study/4-temporal-planning/index.html) | 개요 및 6개 절 구성 · 지속 행동과 동시성, 시간 제약 네트워크, 상태 기반 탐색, 타임라인과 크로니클, 자원 제약 스케줄링, 시간 휴리스틱 |
| 5 | [Domain-Independent Planner](study/5-planner/index.html) | Planner Overview, FF, Fast Downward, OPTIC |
| 6 | [Uncertainty](study/6-uncertainty/index.html) | 확률·기댓값 → 베이지안 추론 → 마르코프 연쇄·MDP → HMM·베이즈 필터·POMDP → 몬테카를로 추정·MCTS·POMCP |
| 7 | [잡동사니](study/7-blog/index.html) | 개인 글을 최신순으로 모은 목록 |

전체 목차는 [`study/index.html`](study/index.html)에서 확인할 수 있습니다.

## Classical AI Planning

이 프로젝트에서 우선적으로 정리하는 영역입니다. 유한하고 완전 관측 가능하며 결정론적인 환경에서, 초기 상태로부터 목표 상태에 도달하는 액션 시퀀스를 찾는 문제를 다룹니다.

### 학습 흐름

1. **Planning Overview** — Planning의 필요성, PlanEx와 PlanOpt, domain-independent planning
2. **Problem Formalisms** — Transition System, STRIPS, FDR(Finite Domain Representation)
3. **PDDL** — Domain/Problem 파일, predicate, action, precondition, effect
4. **Causal Graph** — FDR 변수 사이의 의존성과 문제 구조 분석
5. **Domain Transition Graph** — 개별 변수의 값과 가능한 전이 분석
6. **Heuristics** — 삭제 완화, 추상 그래프의 목표 거리, 사실별 잠재값으로 남은 계획 비용 추정

### 페이지별 현황

| 페이지 | 상태 | 보완할 내용 |
| --- | --- | --- |
| [`2-0. Planning Overview`](study/2-classical-ai/2-0-classical-planning-overview.html) | 초안 작성 | 오탈자 교정, 고전적 계획의 가정과 PlanEx/PlanOpt 설명 보강 |
| [`2-1. Problem Formalisms`](study/2-classical-ai/2-1-planning-formalisms.html) | 작성 중 | FDR complete assignment 예시와 상태 전이 정의 완성, 기호 통일 |
| [`2-2. PDDL`](study/2-classical-ai/2-2-pddl.html) | 초안 작성 | PDDL 버전별 기능 검증, requirements와 실행 가능한 예제 추가 |
| [`2-7. Causal Graph`](study/2-classical-ai/2-7-causal-graph.html) | 작성 중 | 수학적 edge 정의, arc 유형, 구체적인 FDR 예시와 그래프 추가 |
| [`2-8. Domain Transition Graph`](study/2-classical-ai/2-8-domain-transition-graph.html) | 골격 작성 | 정식 정의, transition label, 예시 그래프, 활용 방법 추가 |

### Classical AI 우선 작업 목록

- [ ] 모든 장에서 planning task 표기를 `\(\Pi\)`, transition system 표기를 `\(\Theta\)`로 통일하기
- [ ] STRIPS와 FDR의 cost, initial state, goal 정의에서 잘못 사용된 기호 수정하기
- [ ] FDR의 complete variable assignment 예시와 상태 전이식을 완성하기
- [ ] 하나의 공통 예제(예: Logistics 또는 Blocks World)를 다섯 페이지에 걸쳐 일관되게 사용하기
- [ ] Causal Graph의 두 edge 조건(precondition–effect, effect–effect)을 수식으로 정의하기
- [ ] Causal Graph 예제 그림과 해석 추가하기
- [ ] Domain Transition Graph의 node, edge, condition label을 정의하기
- [ ] 같은 planning task로 Causal Graph와 Domain Transition Graph의 차이를 비교하기
- [ ] 각 장에 참고 문헌과 출처 추가하기
- [ ] 이전/다음 페이지 링크의 순서와 대상을 점검하기

## 프로젝트 구조

```text
.
├── _config.yml              # Jekyll 설정
├── _layouts/default.html    # 공통 HTML 레이아웃과 MathJax 설정
├── _includes/sidebar.html   # 페이지별 사이드바 내비게이션
├── _data/navigation.yml     # 두 언어의 메뉴와 강의 목차
├── en/                      # 한국어 페이지와 같은 경로를 쓰는 영어판
├── assets/css/site.css      # 사이트 스타일
├── index.html               # 홈
├── about.html               # 소개
├── publication.html         # 논문 목록
├── projects/                # 프로젝트 페이지
└── study/                   # AI Planning 학습 노트
    ├── 1-introduction-to-ai/
    ├── 2-classical-ai/
    ├── 3-numeric-planning/
    ├── 4-temporal-planning/
    ├── 5-planner/
    ├── 6-uncertainty/
    └── 7-blog/
```

## 로컬 실행

이 사이트는 GitHub Pages에서 제공하는 Jekyll 구조를 사용합니다. Ruby와 Bundler가 설치되어 있다면 다음 명령으로 로컬 서버를 실행할 수 있습니다.

```bash
bundle exec jekyll serve
```

현재 저장소에 `Gemfile`이 없다면 먼저 GitHub Pages용 개발 환경을 준비하거나 Jekyll과 `jekyll-redirect-from`을 설치해야 합니다. 이 플러그인은 이전 장 주소를 새 주소로 연결합니다. 서버 실행 후 `http://localhost:4000`에서 페이지를 확인합니다.

## 한국어판과 영어판

기존 주소는 한국어판이고, 같은 경로 앞에 `/en`을 붙이면 영어판이 열립니다. 새 페이지는 두 경로에 같은 파일명으로 만들고, 각 본문의 내부 링크는 해당 언어의 페이지로 연결합니다. 공통 헤더가 두 페이지를 자동으로 짝지어 상단의 ENG/KOR 토글을 표시합니다. 상단 메뉴와 사이드바는 두 언어에서 같은 이름을 쓰며, 각 링크는 현재 언어의 페이지로 이어집니다. 메뉴 이름과 경로는 `_data/navigation.yml`, 갤러리 사진과 두 언어의 설명은 `_data/gallery.yml`에서 관리합니다.

## Study 페이지 작성 규칙

각 학습 페이지는 YAML front matter와 공통 레이아웃을 사용합니다.

```html
---
layout: default
title: "2-x. Topic"
references:
  - key: ghallab
    text: "M. Ghallab, D. Nau, P. Traverso. Automated Planning and Acting (2016), 제2장."
    url: "https://doi.org/10.1017/CBO9781139583923"
---

<div class="breadcrumb">...</div>
<h1>2-x. Topic</h1>
<p class="meta">마지막 업데이트: YYYY-MM-DD</p>
```

- 강의 파일명은 `장-절-영문-주제.html` 형식으로 씁니다. 예를 들어 6-3은 `6-3-bayesian-inference.html`입니다. 파일명을 바꿀 때는 원래 주소를 해당 페이지의 `redirect_from`에 추가합니다.
- 수식은 MathJax의 `\(...\)` 또는 `\[...\]` 문법을 사용합니다.
- 새 페이지를 만들면 두 언어의 해당 장 목차와 전체 Study 목차, `_data/navigation.yml`을 함께 갱신합니다.
- 본문 끝에는 이전/다음 페이지 링크를 추가합니다.
- 정의, 예시, 해석, 참고 자료의 순서로 작성해 개념과 활용을 함께 설명합니다.
- Study의 모든 페이지에서 참고문헌을 처음 인용하는 순서대로 `references`에 적습니다. 인용할 문장이나 소목차 항목 끝에 `{% include study-cite.html key="ghallab" %}`처럼 해당 문헌의 키를 넣습니다. 본문 번호와 페이지 하단의 참고문헌 번호는 [1]부터 함께 매겨집니다.
- 같은 문헌을 다시 인용할 때는 같은 키를 사용합니다. 한 문헌에서 여러 절을 인용하면 `sections`에 절별 제목과 링크를 적습니다. 실제 예시는 [수치 계획 개요](study/3-numeric-planning/3-0-numeric-planning-overview.html)에 있습니다. 자료를 정하기 전에는 `references`를 생략하면 하단에 미등록 상태가 표시됩니다.

## 잡동사니에 글 쓰기

한국어 글은 `study/7-blog/`, 영어 글은 `en/study/7-blog/`에 마크다운 파일로 추가합니다. 예를 들어 `first-note.md` 파일에 다음과 같이 제목과 작성일을 적고 그 아래에 본문을 쓰면, 해당 언어의 잡동사니 글 목록에 최신순으로 표시됩니다.

```markdown
---
layout: blog-post
title: "첫 번째 기록"
date: 2026-12-08
---

여기에 본문을 씁니다.
```

번역은 다른 언어의 폴더에 같은 파일명으로 추가합니다. ENG/KOR 토글은 번역이 있으면 같은 글을, 한 언어로만 작성한 글에서는 상대 언어의 잡동사니 글 목록을 엽니다.

## 배포

`main` 브랜치에 반영된 정적 페이지는 GitHub Pages를 통해 배포됩니다. 배포 전에는 내부 링크, 수식 렌더링, 모바일 레이아웃을 확인합니다.
