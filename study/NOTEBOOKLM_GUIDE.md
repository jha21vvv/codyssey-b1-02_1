# 🎧 Google NotebookLM 학습 & 오디오 팟캐스트 기획 가이드

> [!IMPORTANT]
> ## ✅ NotebookLM에 업로드할 추천 소스 파일 목록 (체크리스트)
> Google NotebookLM 새 노트북을 만들고 아래 **4개 파일**을 그대로 드래그 앤 드롭하여 업로드하세요! (`.ts`/`.tsx` 파일은 NotebookLM이 직접 받지 못하므로, 아래 1번 통합 `.txt` 파일을 사용합니다.)
>
> - [ ] **`study/NOTEBOOKLM_FULL_SOURCE.txt`** — 실제 프로덕션 핵심 소스 코드 21개 파일 통합본 (소스 수정 시 `python scripts/build_notebooklm_source.py`로 즉시 갱신)
> - [ ] **`study/스터디.md`** — 프로젝트 요구사항 1:1 매핑표, 모듈별 일상 비유, 5대 아키텍처 다이어그램 해설
> - [ ] **`study/3개월차_주니어_완전정복_가이드.md`** — 전문용어 선(先)정의, 혼동 주의 포인트, 단계별 원리 및 초보자 Q&A
> - [ ] **`study/핵심_코드_스터디.md`** — 실무·면접 핵심 코드 8선 및 한 줄별 단어분해·비유 2단 주석

---

## 1. 팟캐스트 기획 의도 및 호스트 2인 페르소나

이동 중이나 복습할 때 귀로 들으면서 **DevTester (`codyssey-b1-02_1`)** 프로젝트의 설계 이유와 React 핵심 원리를 자연스럽게 내재화하기 위한 딥다이브 오디오 기획안입니다.

- **호스트 A (시니어 프론트엔드 아키텍트)**: "왜 이 기술을 골랐고, 실무에서 어떤 문제를 막아주는가?"를 명쾌하게 짚어주는 역할
- **호스트 B (코딩 3개월 차 주니어 멘토 / 질문자)**: 초보자가 실제로 헷갈리는 지점("검색어를 그냥 `useState`에 두면 안 되나요?", "`useEffect`에서 `[]` 빼먹으면 어떻게 되나요?")을 대신 질문하고 일상 비유로 정리해 주는 역할

---

## 2. 호스트 대화 유도용 핵심 질문 리스트 (Discussion Agenda)

1. **컴포넌트 분리 기준**: "왜 화면을 쪼갤 때 `components/`, `pages/`, `hooks/` 세 폴더로 나눴나요? 그냥 한 파일에 다 쓰면 안 되나요?"
2. **상태 배치와 Context API**: "목록에서 상세 페이지로 갔다가 뒤로가기 눌렀을 때 검색어가 안 날아가게 하려고 `FilterContext`를 썼다던데, `useMemo`는 왜 또 감쌌나요?"
3. **비동기 4대 UI 상태**: "`useRecruits` 커스텀 훅이 `loading`, `data`, `error`, `refetch` 4가지를 돌려주는 이유와, 와이파이가 끊겨도 앱이 안 깨지는 비결이 궁금해요."
4. **하나의 폼으로 등록·수정 겸용하기**: "`RecruitFormPage.tsx` 하나가 신규 등록과 수정을 둘 다 처리한다는데, `isEdit = Boolean(id)` 한 줄이 어떤 마법을 부리나요?"
5. **성능 최적화와 자동 배포**: "`React.lazy` 코드 스플리팅과 GitHub Actions에서 `npm ci` + GitHub Secrets를 쓰는 이유를 쉽게 설명해 주세요!"

---

## 3. 핵심 기술적 결정 3가지 & 일상 비유 모음

| 핵심 기술적 결정 | 구현 위치 | 팟캐스트에서 강조할 일상 비유 |
| :--- | :--- | :--- |
| **1. 커스텀 훅(`useRecruits`)으로 데이터 로직 분리** | `src/hooks/useRecruits.ts` | **식당 요리사와 장보기 전담 직원** — 요리사(화면)가 마트(Supabase)에 직접 가지 않고, 전담 직원이 장을 봐서 `가는 중(loading)`, `재료(data)`, `휴무(error)` 3가지만 보고합니다. |
| **2. `FilterProvider` 최상위 전역 상태 배치** | `src/context/FilterContext.tsx` | **매장 천장의 안내 방송국** — 목록 페이지가 잠시 사라져도(상세 페이지 이동) 천장 방송국이 "iOS + 금융 검색 중!"을 기억해 뒤로가기 시 그대로 복원합니다. |
| **3. `React.lazy` + `Suspense` 코드 스플리팅** | `src/App.tsx` | **필요할 때만 불 켜는 절전 센서** — 홈 화면만 보려는 손님에게 모든 페이지 코드를 한꺼번에 떠넘기지 않고, 누른 메뉴의 코드 조각만 가볍게 받아옵니다. |

---

## 4. 3개월 차 주니어가 반드시 깨달아야 할 청취 포인트 3가지

1. **React는 "단방향 데이터 흐름"이다**: 데이터는 부모에서 자식으로(`Props`), 변경 요청은 자식에서 부모로(`Event` 콜백) 흐른다.
2. **비동기 통신의 기본은 "실패와 대기를 정상 흐름으로 대우하는 것"이다**: `Loading` → `Error(다시 시도)` → `Empty(행동 유도)` → `Success` 4단계를 빠뜨리지 않아야 진짜 완성된 웹 앱이다.
3. **코드를 잘 짜는 것만큼 "안전하게 배포하는 것"도 중요하다**: `.env` 비밀키는 GitHub에 올리지 않고 GitHub Secrets로 주입하며, `base`와 `basename` 경로를 일치시켜야 배포 후 404를 피할 수 있다.

---

## 5. NotebookLM `Customize Audio Overview` 복사용 전용 프롬프트

### 🇰🇷 한국어 팟캐스트용 프롬프트 (복사해서 붙여넣기)
```text
두 호스트가 코딩 3개월 차 주니어 프론트엔드 개발자를 위해 DevTester(React + TypeScript + Supabase) 프로젝트의 핵심 원리를 재미있게 풀어주는 팟캐스트를 진행해 주세요.

반드시 다음 5가지 주제를 순서대로 다루고, 어려운 전문용어는 일상 비유(식당 장보기 직원, 백화점 안내 데스크, 매장 천장 방송국 등)로 먼저 쉽게 풀어 설명해 주세요:
1. 왜 컴포넌트를 components / pages / hooks로 쪼갰는가 (단일 책임 원칙)
2. Props 하향, Event 상향, 그리고 뒤로가기 시 검색어를 유지하는 FilterContext와 useMemo의 역할
3. useRecruits 커스텀 훅의 useEffect([]) + try-catch-finally와 4가지 UI 상태(로딩/에러/빈 상태/성공)
4. RecruitFormPage 하나가 isEdit = Boolean(id)로 신규 등록과 수정을 모두 처리하고 validate()로 검증하는 과정
5. React.lazy 코드 스플리팅과 GitHub Actions(npm ci, Secrets, base/basename) 자동 배포 원리

딱딱한 코드 낭독은 피하고, "왜 이렇게 설계했을까?"와 "실무 면접에서 이걸 어떻게 설명하면 좋을까?"에 초점을 맞춰 활기차게 대화해 주세요.
```

### 🇺🇸 영문 프롬프트 (영어 청취 / 정확도 극대화용)
```text
Host a lively, mentor-style technical deep dive podcast for a 3-month junior frontend developer studying the DevTester (React + TypeScript + Supabase + GitHub Pages) project.

Cover these 5 pillars in order, always defining jargon with everyday analogies before diving into details:
1. Component architecture & Separation of Concerns (common UI vs. route pages vs. custom hooks).
2. Unidirectional data flow (Props down, Events up) and why FilterContext + useMemo keep search filters alive across page navigation.
3. Asynchronous data fetching with useRecruits (useEffect dependency array, try-catch-finally, refetch) and the 4-state UI pattern (Loading, Error, Empty, Success).
4. Reusing RecruitFormPage for both Create and Update via isEdit = Boolean(id), client-side validation, and immutable state updates.
5. Performance optimization with React.lazy + Suspense and automated CI/CD deployment via GitHub Actions (npm ci, GitHub Secrets, and matching base/basename).

Focus on the "why" behind each engineering decision and highlight practical takeaways the listener can explain in a junior React interview.
```
