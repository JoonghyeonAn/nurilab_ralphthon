# nurilab_ralphthon

ICML ralphthon — **오토 리서치 루프**: 에이전트들이 하네스 구조 + 루프 엔지니어링으로
최근 연구를 파악해 워크숍 주제를 선정하고, 가설을 세우고, 서로의 md 파일을 교차 검증하며
**본문 4페이지 논문**(references·appendix 제외)을 작성한다.

주제 도메인: **강화학습 기반 자율주행 — 안전성(Safety) 최대 가중** (연구 방향 시드: `안중현.md`)

## 실행

```powershell
# Windows
powershell -ExecutionPolicy Bypass -File loop.ps1
```

```bash
# macOS / Linux / Git Bash
bash loop.sh
```

중단하려면: 리포 루트에 `STOP` 파일 생성 (`New-Item STOP` / `touch STOP`) 또는 Ctrl+C.
재시작하면 `research/STATE.md`에서 그대로 이어간다 (상태는 전부 파일 + git에 있음).

## 아키텍처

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

### 상태 머신 (한 회차 = 최소 작업 단위 1개)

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
| `writer.md` | 간결함에 집착하는 저자 | 영어 논문 4p 작성·리뷰 반영 | paper/DRAFT.md |
| `reviewer.md` | 깐깐한 심사위원 | 루브릭 채점 + 실행 가능 피드백 | paper/reviews/review-r*.md |

## 안전 가드레일 (루프 엔지니어링)

| 계층 | 장치 |
|---|---|
| 루프 스크립트 | 총 회차 상한(60) / 회차당 턴 상한(60) / STOP 파일 스위치 / 완료(PHASE: DONE) 감지 / 연속 무진행 3회 시 자동 중단 / 회차마다 git 자동 체크포인트 / 도구 허용 목록(파일·웹·git만) |
| 프롬프트 규칙 | 한 회차 = 작업 1개 / append-only / 출처 없는 주장 금지(`[미검증]` 태깅) / 날조 금지 / 역할 분리(검증자·리뷰어는 수정 불가) |
| 수렴 보장 | 교차 검증 최대 2라운드, 리뷰 최대 3라운드 후 강제 종결 / 주제 재선정 1회 한정 / 동일 작업 3회 실패 시 `[차단됨]` 처리 |

## 산출물 확인

- 진행 상황: `research/STATE.md` (현재 페이즈·다음 작업)
- 최종 논문: `paper/DRAFT.md` (영어, 본문 ≤ 4페이지, 섹션별 단어 예산은 `harness/rules/WRITING_RULES.md`)
- 회차 로그: `logs/` (gitignore됨) / 회차별 diff: `git log --oneline`
