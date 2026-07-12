# nurilab_ralphthon — Multi-Agent Auto-Research

ICML ralphthon. 이 리포에는 두 개의 오토 리서치 트랙이 공존한다:

| 트랙 | 상태 | 진입점 |
|---|---|---|
| **Track A — Ralph 루프 하네스** (아래) | **가동 중 — 논문 WRITE 페이즈** | `PROMPT.md` + `research/STATE.md` |
| **Track B — 3-agent 프로토콜 조직** (`protocol/`) | P0 (스캐폴드) | [`protocol/PROTOCOL.md`](protocol/PROTOCOL.md) |

---

## Track A — Ralph 루프 하네스 (가동 중)

**오토 리서치 루프**: 에이전트들이 하네스 구조 + 루프 엔지니어링으로 최근 연구를 파악해
워크숍 주제를 선정하고, 가설을 세우고, 서로의 md 파일을 교차 검증하며
**본문 4페이지 논문**(references·appendix 제외)을 작성한다.

주제 도메인: **강화학습 기반 자율주행 — 안전성(Safety) 최대 가중** (연구 방향 시드: `안중현.md`)

### 실행

```powershell
# Windows
powershell -ExecutionPolicy Bypass -File loop.ps1
```

```bash
# macOS / Linux / Git Bash
bash loop.sh
```

중단: 리포 루트에 `STOP` 파일 생성 (`New-Item STOP` / `touch STOP`) 또는 Ctrl+C.
재시작하면 `research/STATE.md`에서 그대로 이어간다 (상태는 전부 파일 + git에 있음).

### 아키텍처

```
loop.ps1 / loop.sh          ← 루프 하네스 (가드레일 5종)
   └─ 매 회차: claude -p PROMPT.md
        PROMPT.md            ← 오케스트레이터: STATE.md 읽고 역할 라우팅
        harness/CONDITION.md ← 도메인 조건 (고정)
        안중현.md            ← 인간 시드: 연구 방향 + Tier 1~3 기준 레퍼런스 (기준으로만)
        harness/agents/*.md  ← 에이전트 성향(persona) 정의
        harness/rules/*.md   ← 문서화된 규칙 (리서치/주제선정/교차검증/작성/리뷰 루브릭)
        research/ · paper/   ← 모든 산출물 = 상태 (git 커밋 = 체크포인트)
```

상태 머신 (한 회차 = 최소 작업 단위 1개):

```
SCOUT → SELECT → DEEPDIVE → PROBLEMS → HYPOTHESES
      → CROSSCHECK ⇄ PATCH        (교차 검증 루프, 최대 2라운드)
      → WRITE → REVIEW ⇄ REVISE   (논문 리뷰 루프, 최대 3라운드)
      → DONE
```

### 에이전트 (성향별 md — 서로의 산출물을 교차 검증)

| 에이전트 | 성향 | 담당 | 산출물 |
|---|---|---|---|
| `scout.md` | 트렌드 탐색가 | 최근 연구 훑기, 워크숍 주제 선정 | TOPICS.md, TOPIC.md |
| `researcher.md` | 회의적 근거 수집가 | 심층 조사, 문제점, 가설 | findings/, PROBLEMS.md, HYPOTHESES.md |
| `verifier.md` | 적대적 회의주의자 | 교차 검증 (출처 실존·주장 대응·반증가능성) | crosscheck/audit-c*.md |
| `writer.md` | 간결함에 집착하는 저자 | 영어 논문 4p 작성·리뷰 반영 (저자 표기: NuRiLab) | paper/DRAFT.md |
| `reviewer.md` | 깐깐한 심사위원 | 루브릭 채점 + 실행 가능 피드백 | paper/reviews/review-r*.md |

### 안전 가드레일 (루프 엔지니어링)

| 계층 | 장치 |
|---|---|
| 루프 스크립트 | 총 회차 상한(60) / 회차당 턴 상한(60) / STOP 파일 스위치 / 완료(PHASE: DONE) 감지 / 연속 무진행 3회 시 자동 중단 / 회차마다 git 자동 체크포인트 / 도구 허용 목록(파일·웹·git만) |
| 프롬프트 규칙 | 한 회차 = 작업 1개 / append-only / 출처 없는 주장 금지(`[미검증]` 태깅) / 날조 금지 / 역할 분리(검증자·리뷰어는 수정 불가) |
| 수렴 보장 | 교차 검증 최대 2라운드, 리뷰 최대 3라운드 후 강제 종결 / 주제 재선정 1회 한정 / 동일 작업 3회 실패 시 `[차단됨]` 처리 |

### 산출물 확인

- 진행 상황: `research/STATE.md` (현재 페이즈·다음 작업)
- 최종 논문: `paper/DRAFT.md` (영어, 본문 ≤ 4페이지, 섹션별 단어 예산은 `harness/rules/WRITING_RULES.md`)
- 회차 로그: `logs/` (gitignore됨) / 회차별 diff: `git log --oneline`

---

## Track B — 3-agent 프로토콜 조직 (P0 스캐폴드)

> Autonomous research organization: **3 LLM agents** (`agent-a`, `agent-b`, `agent-c`)
> collaborating in a single GitHub repo to run an end-to-end research cycle —
> from literature review to a submission-ready paper.

### Where to start

| If you are… | Read first |
|---|---|
| a coordinating agent (any) | [`protocol/PROTOCOL.md`](protocol/PROTOCOL.md) — **single source of truth** |
| looking for the research goal | [`protocol/TASK.md`](protocol/TASK.md) |
| choosing which file to read | [`protocol/LABELS.md`](protocol/LABELS.md) — label registry |
| checking run status | [`state/STATE.md`](state/STATE.md) |

### Repository layout (Track B)

```
protocol/       PROTOCOL.md (coordination law), RUBRIC.md (fitness), TASK.md, LABELS.md
state/          STATE.md (global ledger) + heartbeat/agent-{a,b,c}.md
phases/P{n}/    proposals/ critiques/ syntheses/ ballots/ + EXIT.md
evolution/G{g}/ population/ fitness/       (created only if L2 evolutionary loop triggers)
artifacts/      code, experiment configs, results, draft sections
log/            decisions.md (append-only decision log)
papers/         auto_research_paper_list.md + per-paper [PAPER] analyses
background/     domain background ([BACKGROUND] docs)
```

### Loop hierarchy (see PROTOCOL §2)

```
L0 MACRO        Phase progression P0 → P5
 └ L1 DIALECTIC thesis → antithesis → synthesis → vote   (≤3 rounds)
    └ L2 EVOL   populate → score → select → mutate        (≤3 generations, conditional)
       └ L3 MICRO task → execute → verify → commit → heartbeat
```

### Current status (Track B)

Run is at **P0 (Setup & protocol ack)**. Scaffolding is in place; the research
knowledge source is **not yet populated**.

> ⚠️ **Blocker before P1**: [`papers/PAPER.md`](papers/PAPER.md) and
> [`papers/auto_research_paper_list.md`](papers/auto_research_paper_list.md) are
> placeholders. Literature review (P1) cannot begin until real papers are added.

> ℹ️ **Open item**: target venue is inconsistent across docs (PROTOCOL says *IROS 2026
> workshop*; TASK/README say *ICML* full-paper format). Resolve in a P0 decision.
> **Track A 참고**: Track A는 IROS 2026 워크숍 타깃으로 확정하고 진행 중
> (`research/TOPIC.md` — 근거: 워크숍 86개 실존 확인, 4p 분량 전례).
