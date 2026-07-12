# 출처 대장 (append-only — 재번호·삭제 금지, 잘못된 항목은 상태를 '폐기'로)

등록 규칙: `harness/rules/RESEARCH_RULES.md`. 등록된 소스만 `[S##]`로 인용 가능.

| ID | 제목 | 저자/기관 | 연도 | 링크/arXiv | 유형 | 신뢰도 | 관련 | 상태 |
|---|---|---|---|---|---|---|---|---|
| S01 | CoIRL-AD: Collaborative-Competitive Imitation-Reinforcement Learning in Latent World Models for Autonomous Driving | Xiaoji Zheng, Ziyuan Yang, Yanhao Chen, Yuhang Peng, Yuanrong Tang, Gengyuan Liu, Bokui Chen, Jiangtao Gong | 2025 (arXiv v1) / ICML 2026 poster | arXiv:2510.12560, https://icml.cc/virtual/2026/poster/62362 | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / A2·A4 / long-tail reward signal 보완 | 활성 |
| S02 | Focus-Then-Contact: Speeding Up Robotic Contact-Rich Task Learning with Affordance-Guided Real-World Residual Reinforcement Learning | Guanren Qiao, Ruixiang Ouyang, Sheng Xu, Ruixing Jin, Yueci Deng, Yunxin Tai, Kui Jia, Guiliang Liu | 2026 (ICML poster) | https://icml.cc/virtual/2026/poster/66289 (arXiv ID 미확인) | 학회 논문(ICML 2026 poster) | 상 | 시드 Tier1 / semantic 영역 → reward 유도, 방법론 비교 기준 | 활성 |
| S03 | Position: Good Embodied Reward Models Need Bad Behavior Data | Ran Tian, Yilin Wu, Andrea Bajcsy (CMU) | 2026 | arXiv:2606.01036 | position paper (ICML 2026 position track spotlight) | 상 | 시드 Tier1 / 실패 데이터 → reward model 정렬, motivation 논거 | 활성 |

## 검증 메모 (등록 시점 확인 사항)

- **[S01]** arXiv 초록·ICML 포스터 페이지로 실존 확인 (2026-07-12). 시드(안중현.md)의
  "nuScenes 충돌률 27% 상대 감소" 수치는 **초록에 없음** — 원문 본문 확인 전까지 `[미검증]` 유지.
  초록의 주장: "consistently improves robustness over strong IL-based baselines",
  특히 cross-city generalization과 long-tail 시나리오에서 큰 이득. 코드: github.com/SEU-zxj/CoIRL-AD.
- **[S02]** ICML 2026 포스터 페이지로 실존 확인 (2026-07-12). human-in-the-loop 잔차(residual) RL +
  affordance-guided reward + force-control feedback, 6개 contact-rich task에서 평가.
  arXiv 버전은 검색에서 못 찾음 — 인용은 ICML 포스터 기준.
- **[S03]** arXiv 페이지로 실존 확인 (2026-07-12). ICML 2026 position track **spotlight** 채택 명시.
  시드에 적힌 통칭 "bad robot data"와 달리 실제 제목은 "Bad **Behavior** Data" — 인용 시 실제 제목 사용.
  핵심 주장: 성공 데이터 편중이 unsafe interaction·shortcut 과보상을 낳고, 실패(negative) 데이터
  노출이 인간 선호 정렬을 개선.
