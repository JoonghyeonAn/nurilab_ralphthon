# 교차 검증 감사 리포트 — audit-c1 (CROSSCHECK 라운드 1)

- 검증자: VERIFIER / 일자: 2026-07-12
- 검증 대상: research/TOPIC.md, SOURCES.md, findings/q1·q2·q3, PROBLEMS.md, HYPOTHESES.md
- 방법: CROSSCHECK_RULES.md 체크리스트 5항목 순차 수행. 표본 출처는 전부 WebFetch/WebSearch로
  실제 열람 (arXiv 초록·전문(HTML/ar5iv)·공식 페이지·학회 사이트). 확인 못한 것은 "확인 실패"로 기록.

---

## 1. 체크리스트 수행 결과 요약 표

| # | 항목 | 표본 | 결과 | 비고 |
|---|---|---|---|---|
| 1 | 출처 실존 표본 검증 | S42, S37, S38 (지정) + 시드 출신 S04, S06 | **5/5 실존 확인, 날조 없음** | S06은 v2(2026-07-03)에서 제목 변경 발견 (C4). S42·S37·S38 저자 확인 완료 — "(확인 예정)" 해소 가능 (C5) |
| 2 | 주장-출처 대응 스팟체크 | ① CARLA 계수 [검증됨-S20,S31] ② curse of rarity [단일출처-S18] ③ Bench2Drive 44×5 [S31] ④ SafeBench 8유형+4 RL [S32] ⑤ MetaDrive cost 체계 [S30] (+보너스: ROAD -20 [S10], q1 [미검증] 사례) | **불일치(주장을 지지하지 않는 출처) 0건.** ①~⑤ 핵심 내용 전부 원문 지지 확인 | 부분 이슈: ①의 "정지표지 0.80"은 S20 단독 확인 (C7), ⑤의 "50/50 분리" 수치는 접근본에서 확인 실패 (C8). P4의 S06 귀속은 과대 (C2) |
| 3 | 가설 반증가능성 (선정 가설 H1) | H1 반증 조건 | **통과** — 지표(하위 2개 빈도 클래스 실패율 상대 감소), 임계값(p≥0.05 또는 <10%, success rate 5%p 하락), 시드 5·Welch t-test까지 구체적. "어떤 결과가 나오면 기각되는가"에 답이 됨 | 보조 가설 H2·H3의 반증 조건은 임계값 없음 (C11, 사소) |
| 4 | 신규성 대조 | S42 초록 실독 + S09·S10·S40 초록/전문 + 시드 Tier1~3 | **H1은 S42의 재진술 아님** (아래 상세). S09·S10·S40 구분 서술 사실관계 정확 | 단 템플릿 의무 대상 ReCoVLA·SARM(·LRM) 구분 서술이 H1·TOPIC 어디에도 없음 (C3, 중요) |
| 5 | 태그 무결성 | [검증됨-S20,S31], [검증됨-S11,S30], [검증됨-S06] 3건 표본 + 전수 훑기 | 표본 2건은 독립 출처 2개 충족. **[검증됨-S06]은 출처 1개 — 위반.** 전수 훑기 결과 단일 ID [검증됨] 태그 총 11곳 + SOURCES 검증 메모의 권고 1곳 (C1, 중요) | [미검증] 주장이 PROBLEMS/HYPOTHESES 핵심 논거로 쓰인 사례 **없음** ✓ (q1 보조 사례 1건뿐이고, 해당 사례는 본 감사에서 원문 확인됨 — C9) |

### 체크리스트 1 상세 (출처 실존 — 전건 직접 열람)

| ID | 확인 경로 | 실존 | 서지 대조 |
|---|---|---|---|
| S42 | arxiv.org/abs/2603.01063 | ✓ | 제목 정확 일치 "Unleashing VLA Potentials in Autonomous Driving via Explicit Learning from Failures". 저자 Yuechen Luo 외 7인, v1 2026-03-01. 등록 서술(실패 3범주 planning/reasoning/execution 진단 → 교정 샘플 RL 재주입, NAVSIM SOTA) 초록과 일치 |
| S37 | arxiv.org/abs/2404.10595 + WACV 2025 openaccess + coda-dataset.github.io | ✓ | "Automated Evaluation of Large Vision-Language Models on Self-Driving Corner Cases" (CODA-LM), Kai Chen 외 13인, WACV 2025 게재 확인. "9,768 장면"은 CODA2022 기반으로 확인 ✓ |
| S38 | arxiv.org/abs/2501.04003 + github.com/worldbench/DriveBench + iccv.thecvf.com/virtual/2025/poster/931 | ✓ | "Are VLMs Ready for Autonomous Driving? …" (DriveBench), Shaoyuan Xie 외 7인. arXiv v1엔 게재 표기 없으나 GitHub·ICCV 사이트 교차로 **ICCV 2025 게재 확인** — SOURCES의 "2025 (ICCV)" 정당 |
| S04 (시드) | arxiv.org/abs/2601.07821 | ✓ | 제목·부제·저자 8인 정확 일치, v1 2026-01-12, 도메인 manipulation ✓, "IR 실패 73.1% 감소 + 성능 11.3% 향상" 초록 원문 확인 ✓ |
| S06 (시드) | arxiv.org/abs/2602.18037 (+v1 페이지) | ✓ | ICML 2026 채택 표기 확인 ✓. **v1(2026-02-20) 제목은 "…Prevents Reward Hacking…"(등록과 일치), v2(2026-07-03)에서 "…Mitigates Reward Hacking…"으로 개명** → 인용 시 현행 제목 필요 (C4) |

### 체크리스트 2 상세 (주장-출처 대응)

1. **[검증됨-S20,S31] CARLA 유형별 페널티 계수** (q1, P2): leaderboard.carla.org/evaluation_v1_0/ 에서
   보행자 0.50 / 차량 0.60 / 정적물 0.65 / 신호 0.70 / 정지표지 0.80 **전부 원문 확인** ✓.
   Bench2Drive(arXiv:2406.03877 전문 Table 7)에서 Pedestrian 0.50 / Vehicles 0.60 / Other 0.65 /
   Red Light 0.70 확인 ✓ — 단 **정지표지 0.80은 S31 쪽에서 확인 실패** (C7).
2. **[단일출처-S18] curse of rarity** (P1, q1): nature.com/articles/s41467-024-49194-0 열람 —
   "Curse of rarity for autonomous vehicles", Henry X. Liu & Shuo Feng, Nature Communications 15:4808
   (2024). 핵심 주장(안전-임계 이벤트 희소성이 학습·검증의 근본 병목, 희소할수록 그래디언트 추정
   분산 증가) **주장 지지 확인** ✓. 단 유형은 'Comment'(논평) — SOURCES 유형 표기 정밀화 필요 (C6).
3. **[검증됨-S31] Bench2Drive 44 시나리오 × 5능력** (q2): 전문에서 44 시나리오 / 220 short routes /
   5 ability(Merging·Overtaking·Emergency Brake·Give Way·Traffic Sign) **확인** ✓. 내용 정확,
   태그만 단일 출처 문법 위반 (C1).
4. **[검증됨-S32] SafeBench 8유형 + NHTSA + DDPG/SAC/TD3/PPO** (q2): ar5iv 전문에서 8유형 명칭
   (Straight Obstacle ~ Crossing Negotiation) 전부 일치, "NHTSA pre-crash 요약 기반" 문구, 4개 RL
   알고리즘 평가 **확인** ✓. 내용 정확, 태그만 단일 출처 (C1).
5. **[검증됨-S30] MetaDrive cost 체계** (q1, q3): ar5iv 전문에서 "collision to vehicles, obstacles,
   sidewalk and buildings raises a cost +1 at each time step"(유형 무관 단일 채널) ✓, cost limit=1 ✓,
   PPO-Lag/SAC-Lag/CPO 비교 ✓. **단 "train/test 50/50 맵 분리"는 접근한 arXiv 판본 전문에서 문구
   확인 실패** — 후속 논문들(MetaDrive 안전 벤치마크 사용)에서 50/50 세팅 통용은 확인 (C8).
   PID 승수는 SAC-Lag에만 적용 (C8).
- (보너스) **[단일출처-S10] ROAD "-20 균일 페널티" 비판** (q1): arxiv.org/html/2505.24317 전문에서
  "applying a uniform penalty of -20 for any agent involved in a collision" **원문 확인** ✓.
  책임 비율 스케일(r_crash = λ×P_baseline×liability ratio, {1, 0.5, 0}) ✓, 커리큘럼 없음 ✓.
- (보너스) **q1의 [미검증] "Balancing Progress and Safety(2025)" 사례**: arXiv:2505.06737 실존 확인,
  §I에서 "the accumulated progress penalty associated with extended waiting can outweigh the
  collision penalty" **원문 확인** — 사례 서술 사실임. SOURCES 등록 후 승격 가능 (C9).

### 체크리스트 4 상세 (신규성 — S42 초록 실독 대조)

- **S42 (ELF-VLA)의 실제 내용** (초록 실독): SFT로 초기화된 **VLA 모델의 RL 최적화 정체**를 문제
  삼고, 스칼라 보상 대신 구조화된 진단 피드백(실패가 planning / reasoning / trajectory execution
  중 어디서 왔는지 식별) → 피드백 유도 수정(refinement) 생성 → **교정된 고보상 샘플을 훈련에
  재주입**해 표적 그래디언트 제공. NAVSIM 벤치마크 PDMS/EPDMS SOTA.
- **H1과의 대조**: H1은 (i) 제약 RL(CMDP)에서 **클래스별 Lagrangian 승수 λ_c·예산 d_c의 온라인
  적응**과 (ii) **클래스별 실패 통계 비례의 시나리오 샘플링 쿼터**를 결합, SafeMetaDriveEnv
  상태기반 RL에서 희소 클래스 실패율의 선택적 감소를 겨냥. S42에는 cost/제약 구조 조정도, 시나리오
  수준 커리큘럼도, 클래스별 가중 적응도 없음 — **메커니즘·최적화 대상(제약 만족 vs 점수 최대화)·
  도메인 셋업(VLA 파인튜닝 vs 상태기반 safe RL)이 상이. 재진술 아님으로 판정.**
  아이디어 수준 겹침("실패 유형이 표적 학습 신호를 만든다")은 존재하므로 TOPIC의 "최위험 경쟁작"
  지정과 정면 구분 의무는 타당하며 유지해야 함.
- 단, S42의 "교정 샘플 재주입"도 넓게 보면 실패 유형이 **훈련 데이터 분포**를 바꾸는 것이므로,
  "실패 클래스가 데이터 분포 자체를 구동하는 것은 우리"라는 문구는 "시나리오 수준 클래스 쿼터 vs
  샘플 수준 교정 주입"으로 정밀화하는 편이 안전 (C10).
- **S09 (CurricuVLM)**: 초록 실독 — VLM이 unsafe 이벤트를 서술형(narrative)으로 분석해 개인화
  시나리오를 생성하는 커리큘럼 ✓, 이산 taxonomy 없음 ✓ (TOPIC·H1 서술과 일치). TRC 2026 게재
  확인(ScienceDirect S0968090X26000379) ✓. 단 "reward 불변"은 초록에 명시가 없어 초록만으로는
  확인 불가 — 정황(메커니즘이 시나리오 생성)상 지지되나 전문 확인 권고 (C10).
- **S10 (ROAD)**: 전문 실독 — 책임 단일축({1,0.5,0} 3단계) 페널티 스케일 ✓, 커리큘럼·시나리오
  샘플링 없음(고정 2000 시나리오) ✓. TOPIC 구분 서술 정확.
- **S40 (Seeing Before Colliding)**: 초록 실독 — frozen VLM을 CMDP Lagrangian에 **anticipatory
  cost 항**으로 통합(사전) ✓, MetaDrive Medium에서 파국률 41%→26% ✓ (단 이는 held-out 일반화
  실험, 주 환경은 Safety-Gymnasium FormulaOne). "사전 vs 사후(분류 통계 기반)" 구분 서술 정확.
- **시드 Tier1~3 대조**: FARL[S04]과의 구분(단일 범주 IR 실패의 회피·복구, manipulation vs 다범주
  taxonomy→가중·커리큘럼, driving)은 H1 자가 점검에 있고 사실관계 정확 ✓. **그러나 템플릿이
  "구분 필수"로 못박은 ReCoVLA[S24]·SARM[S26], 그리고 CROSSCHECK_RULES가 지정한 LRM[S21]과의
  구분 서술이 H1 자가 점검과 TOPIC 포지셔닝 표 어디에도 없음** (C3).

---

## 2. 이슈 목록 (심각도순)

### 치명 — 0건

(표본 내 출처 날조·부존재 없음, 주장을 지지하지 않는 출처 불일치 없음, 선정 가설 반증 가능)

### 중요 — 3건

- [x] C1. [중요 | findings/q1·q2·q3 + PROBLEMS.md P4 + SOURCES.md 검증 메모] **단일 출처에
      [검증됨-S##] 단일 ID 태그 — RESEARCH_RULES 태그 문법 위반 11곳(+메모 권고 1곳), 검증 상태
      과대 표시.** 규칙상 [검증됨]은 "독립된 출처 2개 이상 일치" 전용. 해당 위치:
      q1(L21 [검증됨-S30], L23 [검증됨-S01]) / q2(L7 [검증됨-S31], L8 [검증됨-S32],
      L17 [검증됨-S31], L21 [검증됨-S32], L27 [검증됨-S07]) / q3(L7 [검증됨-S30], L11 [검증됨-S06],
      L17 [검증됨-S30], L21 [검증됨-S06]) / PROBLEMS P4([검증됨-S06]) / SOURCES 검증 메모의
      "`[검증됨-S01]`" 인용 권고(위반의 근원).
      → **수정**: 각각 [단일출처-S##]로 강등하거나 독립 2차 출처를 추가 등록 후 [검증됨-S##,S##]로.
      "원문을 직접 열어 확인함"의 의미라면 별도 표기(예: 확인 메모)로 분리하고 태그 문법은 지킬 것.
      SOURCES 검증 메모의 S01 인용 권고도 [단일출처-S01]로 정정.
- [x] C2. [중요 | PROBLEMS.md > P4] **"adaptive reward 스킴은 reward hacking 리스크를 내재한다
      [검증됨-S06]" — 과대 귀속.** S06(초록·ICML 2026 확인)은 RLHF/RLVR에서 보상모델 최적화 시의
      reward hacking과 gradient regularization 방어(정확도-flatness 이론 연결)를 다루며, "온라인
      가변 가중 스킴 고유의 내재 리스크"라는 명제 자체는 직접 지지하지 않음(시드 안중현.md의
      프레이밍이 유입된 것). 방어 기법 근거로서의 S06 인용(q3)은 타당.
      → **수정**: P4에서 리스크 명제와 방어 기법 근거를 분리 — 예: "가중치 온라인 변경은 보상
      비정상성을 도입한다(논리 전개/별도 출처)"와 "reward hacking 일반 리스크와 GR 방어
      [단일출처-S06]"로 재서술. 필요 시 reward hacking 서베이 등 독립 출처 추가.
- [x] C3. [중요 | HYPOTHESES.md > H1 신규성 자가 점검 + TOPIC.md 포지셔닝 표] **템플릿 의무
      "FARL·ReCoVLA·SARM과의 구분 필수" 중 ReCoVLA[S24]·SARM[S26] 구분 서술 누락, CROSSCHECK_RULES
      지정 대조 대상 LRM[S21]도 미대조** — 시드가 "최근접 경쟁작(ReCoVLA)"으로 지목한 항목이 빠져
      신규성이 문서상 불명확하게 남음.
      → **수정**: H1 자가 점검(또는 TOPIC 포지셔닝 표)에 각 1줄 추가. 검증자 소견상 구분은 성립:
      ReCoVLA = VLA 실패 **복구**용 reward 재컴파일(manipulation, 분류→가중·커리큘럼 아님) /
      SARM = 태스크 **스테이지** 조건 reward model(실패 taxonomy·안전 제약 무관) /
      LRM = VLM 온라인 reward 생성(H1은 VLM 비사용 상태기반 제약 RL) — 이 취지로 명문화할 것.

### 사소 — 8건

- [x] C4. [사소 | SOURCES.md > S06] 등록 제목은 v1 기준 "…Prevents…"이나 **v2(2026-07-03)에서
      "Gradient Regularization Mitigates Reward Hacking…"으로 개명됨** (arXiv v1/v2 페이지 대조로
      확인). → 제목을 현행(v2)으로 갱신하고 "v1 제목 Prevents" 주석. 시드 유래 표기임을 메모.
- [x] C5. [사소 | SOURCES.md > S09·S10·S37·S38·S42] "(확인 예정)" 저자·서지 미기입 — 본 감사로
      확인 완료: S42 = Yuechen Luo, Qimao Chen, Fang Li, Shaoqing Xu, Jaxin Liu, Ziying Song,
      Zhi-xin Yang, Fuxi Wen (v1 2026-03-01) / S37 = Kai Chen 외 13인 (WACV 2025) / S38 =
      Shaoyuan Xie, Lingdong Kong 외 (ICCV 2025 게재 — GitHub·ICCV 사이트 교차 확인) / S09 =
      Zihao Sheng, Zilin Huang, Yansong Qu, Yue Leng, Sruthi Bhavanam, Sikai Chen (TRC vol.185,
      2026 게재 확인) / S10 = Yongming Chen 외 8인 (v1 2025-05-30). → SOURCES.md에 반영.
- [x] C6. [사소 | SOURCES.md > S18] Nature Communications 15:4808은 유형이 **'Comment'(논평)** —
      '저널 논문(연구 논문)' 표기는 부정확. → 유형을 'Nature Comms Comment'로 정밀화 (신뢰도 '상'
      유지 시 "권위지 초청 논평" 사유 주석 권장).
- [x] C7. [사소 | findings/q1 핵심 답변] CARLA 계수 열거 중 **"정지표지 0.80"은 S20에서만 확인** —
      S31(Bench2Drive Table 7) 전문 조회에서는 0.50/0.60/0.65/0.70(+timeout·too slow·no give way
      0.70)만 확인되고 stop sign 0.80 미확인. → 해당 원소만 [단일출처-S20] 성격임을 주석하거나
      S31 원문 표에서 재확인 후 유지.
- [x] C8. [사소 | findings/q3 세부 근거 + SOURCES.md > S30 관련란] "train/test **50/50** 맵 분리"
      수치를 S30 접근본(ar5iv 전문)에서 확인 실패 — 원문은 "maps … split into training and test
      sets"만 명시(수치 없음). 50/50 세팅 자체는 MetaDrive 안전 벤치마크를 쓰는 후속 논문들에서
      통용됨을 확인. 또한 **PID 승수는 SAC-Lag에만** 적용("equip SAC-Lag with a PID controller"),
      PPO-Lag은 아님. → TPAMI 최종판에서 50/50 문구 위치를 특정하거나 보조 출처(후속 논문/공식
      문서)를 추가하고, PID 표기를 SAC-Lag 한정으로 명확화.
- [x] C9. [사소 | findings/q1 세부 근거 + SOURCES.md] [미검증] 표기된 "Balancing Progress and
      Safety(2025)" 사례가 **원문에서 확인됨** — arXiv:2505.06737 §I "the accumulated progress
      penalty associated with extended waiting can outweigh the collision penalty" (Fig.1: 대기
      대신 충돌 선택). → SOURCES.md에 신규 등록 후 [미검증]→[단일출처-S##]로 승격 (등록 전 [S##]
      인용 금지 규칙 준수. 게재처는 arXiv 프리프린트로 등록 — IV 2025 게재 여부는 확인 실패).
- [x] C10. [사소 | TOPIC.md 포지셔닝 표 + HYPOTHESES.md H1] S42 구분 문구 "실패 클래스가 …
      데이터 분포 자체를 구동"은 S42의 교정 샘플 재주입(역시 실패 유형이 데이터 분포를 바꿈)과
      부분 중첩 — "시나리오 수준 클래스 쿼터 vs 샘플 수준 교정 주입"으로 정밀화 권고. S09의
      "reward 불변/안 건드림"은 초록 미명시(정황 지지) — 전문 확인하거나 "보상 조정은 보고되지
      않음"으로 완화.
- [x] C11. [사소 | HYPOTHESES.md > H2·H3] 반증 조건에 수치 임계값 없음 (H2 "유의하지 않으면",
      H3 "차이가 없으면"). 선정 가설이 H1이고 H2·H3은 ablation으로 흡수되므로 치명적이지 않으나,
      실험 설계 시 H1 수준(효과 크기·p값·시드 수)의 임계값을 부여할 것.

---

## 3. 판정

## **FIX_REQUIRED**

- 근거 (판정 규칙 기계적 적용): **치명 0건, 중요 3건(C1·C2·C3), 사소 8건** → "중요 이슈 ≥ 3"
  조건 충족으로 FIX_REQUIRED.
- 긍정 소견 (PATCH 범위 판단용): 표본 검증한 출처는 전부 실존하고(5/5) 날조·유령 인용은 발견되지
  않았다. 스팟체크한 사실 주장(CARLA 계수, curse of rarity, Bench2Drive 44×5, SafeBench 8유형,
  MetaDrive cost 체계, ROAD -20)은 원문이 실제로 지지한다. 선정 가설 H1은 반증 가능하며 S42의
  재진술이 아니다. 문제의 축은 (a) 태그 문법의 체계적 오용(검증 상태 과대 표시), (b) P4의 출처
  과대 귀속 1건, (c) 시드가 의무화한 경쟁작 구분 서술 누락 — 셋 다 국소 수정으로 해소 가능하다.
- 다음 액션: PHASE: PATCH에서 C1~C3 필수 해소, C4~C11 권장 반영. 본 감사의 서지 확인 결과(C5)를
  그대로 반영하면 재검증 비용이 낮다.

---

### 부록 — 검증 증적 (열람 경로)

- S42: arxiv.org/abs/2603.01063 (초록 전문) / S37: arxiv.org/abs/2404.10595 + WACV2025 openaccess +
  coda-dataset.github.io / S38: arxiv.org/abs/2501.04003 + github.com/worldbench/DriveBench +
  iccv.thecvf.com/virtual/2025/poster/931 / S04: arxiv.org/abs/2601.07821 / S06:
  arxiv.org/abs/2602.18037 및 …v1 (제목 대조)
- S20: leaderboard.carla.org/evaluation_v1_0/ / S18: nature.com/articles/s41467-024-49194-0 /
  S31: arxiv.org/html/2406.03877 (Table 2·7) / S32: ar5iv.labs.arxiv.org/html/2206.09682 /
  S30: ar5iv.labs.arxiv.org/html/2109.12674 / S10: arxiv.org/html/2505.24317 /
  S09: arxiv.org/abs/2502.15119 + ScienceDirect S0968090X26000379 / S40: arxiv.org/abs/2606.11266 /
  S11: arxiv.org/abs/2104.13906 / 미등록 사례: arxiv.org/abs/2505.06737 (html v3 §I)
- 확인 실패로 기록한 항목: S30의 "50/50" 문구(접근본 기준), S31의 stop sign 0.80, S09의 "reward
  불변"(초록 기준), arXiv:2505.06737의 IV 2025 게재 여부.
