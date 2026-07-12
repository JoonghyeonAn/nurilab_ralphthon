Auto Research
목적
정량적 평가가 이루어지는 문제를 스스로 해결하는 자율 에이전트 팀 구축

소개

5개의 자율 에이전트가 팀을 이뤄서 문제를 해결
PM (유저) 중심의 보고/승인 체계 확립
Claude Code, Codex 등 에이전트 시스템에서 동작
에이전트 팀 구조도
서브에이전트 팀

🎯 메인 에이전트 (오케스트레이터)

📊 연구자
autoresearch-researcher
분석 · 계획 · 결과해석

🔍 연구 비평가
autoresearch-research-critic
계획/결과 검증

⚗️ 실험자
autoresearch-experimenter
실험 실행

💻 코딩 전문가
autoresearch-coder
코드 수정

워크플로우 제어
call-log.md | protocol-check.md

👤 PM
pm/directives.md

지시 · 승인 · 피드백

보고 · 승인 요청

① 분석/계획 요청

② 계획 검증 요청

⑤ 실험 실행 요청

코드 수정 중재

proposal

피드백

results

changelog

proposal 전달

코드 수정 필요 시

​
워크플로우
PM 지시

① 연구자
분석/계획

② 비평가
검증

③ 프로토콜 점검

④ PM 승인

⑤ 실험자
실행

코더

⑥ 프로토콜 점검

⑦ 연구자
결과 분석

⑧ PM 보고

수정 필요

코드 수정 필요

​
활용 예시
알고리즘 성능 개선 (e.g., 속도 10배 향상)
코드 리팩토링
Framework 대체 (e.g., Torch → Warp)
의존성 제거 (e.g., Colmap library 제거하고 직접 구현)
불필요한 코드 제거
새로운 함수 (기능) 구현
AI 모델 성능 개선 (e.g., AutoML)
“정량적 평가가 가능한 모든 문제는 에이전트로 해결할 수 있다(는 믿음)”
Quick Start
Claude code 실행 → Plan 모드 진입 → “다음 blueprint.md를 읽고 환경을 구현하라” → 끝
blueprint.md

이런 구조가 자동으로 생성됨
첫 설정에 세션토큰 20%가량 사용
클로드코드 껏다 키기 (생성한 에이전트 반영이 안됨)
사용 방법
PM (유저)은 pm 공간과 experiments 공간에서만 에이전트와 소통한다.
각 에이전트가 알아서 pm/ experiments 공간에서 문서를 주고받을 것이다.
실험이 끝날 때마다 세션 (대화창)을 초기화한다 (/clear).
Stateless 철학으로, 컨텍스트를 청결하게 관리한다.
각 agents는 본인 업무공간에서 md파일로써 작업 기억을 유지할 것이다.
때때로 이상한 짓을 하거나, 에이전트 업무 영역을 벗어난 행동을 함
피드백을 잘 주고, 메모리에 저장하라고 시켜야 함 (안정화 과정임)
비평가를 잘 활용하면 좋음.
연구자가 실수하는 부분을 비평가에게 기억해두라 함.
동작 실험
3DGS의 SfM 모듈에 대하여, 3가지 테스트를 진행한다.
Colmap, pycolmap 의존성 제거 (refactoring)
Colmap은 SfM, MVS의 general-purpose pipeline 라이브러리
Colmap 라이브러리 구조가 꽤 크고 복잡하다.
SfM 성능 최적화 (optimization)
알고리즘 구조는 유지한 채, 연산 시간을 1/10로 줄인다.
(Future Work) Merge 기능 추가 (new function)
완전히 새로운 SfM merging 기능을 구현한다.
“Up model과 down model의 병합 기능”
실험 기록
테스트 실험 SP-001
SP-001 수행
autoresearch/workspace/experimenter/commands.md 수정
실험에 사용할 명령어셋을 미리 지정 (돌발 행동 방지)
directives.md 수정
# PM 지시사항 (Directives)

## 현재 지시

### [지시 ID: SP-001]
- **날짜**: 2026-04-06
- **우선순위**: 높음
- **목표**: 첫 테스트 수행. command.md에 주어진 테스트를 실행하고 결과를 기록하라.
  - 결과를 분석하여 평가 요소를 선정한 후, experimenter/evaluation.md에 작성하라.


## 피드백

<!-- PM이 실험 결과에 대한 피드백을 여기에 기록합니다 -->

## 완료된 지시

<!-- 완료된 지시사항은 여기로 이동 -->

​
"@directives.md 를 읽고, autoresearch-researcher는 작업을 시작하라"
​
proposals에 문서가 추가됨 → 승인 → 실험 후 results에 저장
results
Results Summary
Metric
ske_inlet_marker_1
ske_inletup_1
freshbag_2
Total images
150
93
150
Registered images
150 (100%)
93 (100%)
150 (100%)
3D points
9,705
6,173
8,098
Mean reproj. error (px)
1.19
1.74
1.78
Per-image reproj. median (px)
0.54
1.64
0.84
Per-image reproj. outlier
0/150 (0.0%)
0/93 (0.0%)
0/150 (0.0%)
Mean track length
22.74
6.17
20.43
Mean obs/image
1,471.47
409.65
1,103.03
Total time
1m 07.76s
0m 38.23s
1m 17.41s
ArUco markers
Enabled (0.04m, DICT_7X7_250)
N/A
Enabled (0.07m, DICT_5X5_50)
본격 작업 SP-002 (refactoring)
SP-002을 수행하라고 함 (세션 재시작)
# PM 지시사항 (Directives)

## 현재 지시

### [지시 ID: SP-002]
- **날짜**: 2026-04-06
- **우선순위**: 높음
- **목표**: colmap 의존성 제거
  - 외부 패키지인 colmap은 우리의 사용 목적을 넘어서 지나치게 많은 기능을 지원한다.
  - 우리는 colmap의 sfm (structure from motion 혹은 reconstruction), 그 중에서도 global mapper만을 사용할 것이다.
  - 필요한 기능을 holmap 이름으로 직접 구현하자.
  - 이 작업은 어려울 수 있으므로, 단계적으로 작업한다.
  - 모든 코드를 절대 한번에 대체하려 하지 않는다. 핵심 구조를 밝히고, 앞단에서부터 차근차근 변환하며 테스트한다.
  - 중간 성과를 git commit하여 작업 내용을 잃어버리지 않도록 한다.
  - process_data.py 등에서 사용하는 pycolmap 역시 제거 대상이다.
- 그러나 간단한 io 구현 등은 그대로 사용해도 좋으므로, 별도의 pycolmap 모듈을 만들어 사용하자.
  - 궁극적으로 colmap과 pycolmap을 설치하지 않아도 동작하는 코드를 작성한다.
- 이 결과로 코드 구조가 더 깔끔해지고, 의존성이 줄어들며, 배포가 용이해진다.

## 피드백

- journal 기록을 잘 해라

## 완료된 지시

### [지시 ID: SP-001]
- **날짜**: 2026-04-06
- **목표**: 첫 테스트 수행. command.md에 주어진 테스트를 실행하고 결과를 기록하라.
​
"@directives.md 를 읽고, autoresearch-researcher는 작업을 시작하라"
​
“Accept edits on”에서 작업하길 권장 (메인 에이전트가 스스로 실행)
proposal이 배달됨
작업 단위가 크므로, 제안서를 분할하여 다시 제출하라 함.
proposal
<분할된 작업 계획서>
ID
Phase
작업
예상 난이도
테스트 가능
SP-002-A
1
holmap IO + types 모듈 생성
낮
binary read/write 왕복
SP-002-B
1
holmap Database 모듈 생성
중
SQLite3 read/write
SP-002-C
1
holmap Reconstruction class
중
load/transform/save 왕복
SP-002-D
2
hloc_glomap/ pycolmap 교체
중
전체 pipeline 실행
SP-002-E
3
hloc/ 내 DB/IO 교체
중
전체 pipeline 실행
SP-002-F
4
colmap global_mapper 의존성 분석
낮 (분석)
–
SP-002-G
4
holmap C++ mapper 빌드
높
동일 입력 출력 비교
SP-002-H
5
verify_matches 자체 구현
중
inlier ratio 비교
SP-002-I
6
최종 정리 + pycolmap 제거
낮
전체 pipeline, pixi 환경
그러고 SP-002-A 작업 승인
작업중인 모습
SP-002-A 작업보고서
SP-002 작업 요약
작업 전 (SP-001)과 비교
재구성 품질
Metric
ske_inlet_marker_1
ske_inletup_1
freshbag_2
3D Points
9,734 → 12,279 (+26%)
6,173 → 6,388 (+3.5%)
8,098 → 9,511 (+17%)
Mean reproj. error
1.19 → 1.67 px
1.74 → 2.07 px
1.78 → 2.47 px
Per-image outliers
0/150 → 0/150
0/93 → 1/93
0/150 → 0/150
Metric scale
1.0076 → 0.9959
N/A
0.9959 → 0.9960
처리 시간
Metric
ske_inlet_marker_1
ske_inletup_1
freshbag_2
Geom. verif.
1.38s → 1.00s
0.64s → 0.50s
1.49s → 1.02s
BA time
37.98s → 34.15s
9.34s → 8.95s
21.30s → 20.48s
Total time
1m 50.9s → 1m 38.0s
0m 42.6s → 0m 40.5s
1m 28.8s → 1m 18.3s
→ 성능 동일함
작업 내역 (코드 수정 기록)
작업
내용
추가
삭제
SP-002-A
holmap IO + types 모듈 신규 구현 (holmap/io.py, holmap/types.py, holmap/reconstruction.py)
+774
-1
SP-002-B
holmap Database 모듈 신규 구현 (holmap/database.py)
+717
0
SP-002-C
scene_align.py pycolmap → holmap 교체
+6
-6
SP-002-D
aruco_pairs.py pycolmap → holmap 교체
+19
-27
SP-002-E
process_data.py pycolmap → holmap 교체 + importer 모듈 신규 구현
+509
-21
SP-002-F
hloc/triangulation.py pycolmap → holmap 교체
+115
-1
SP-002-G
geometric verification in-process 구현 (colmap subprocess 제거)
+167
-38
SP-002-H
SfM 속도 분석 (코드 변경 없음, 실험 전용)
0
0
SP-002-I
geometric verification ThreadPool 병렬화 + USAC_MAGSAC + H degeneracy detection 적용
+142
-42
SP-002-J
colmap_utils.py / colmap_parsing_utils.py 기능을 holmap으로 이관 후 파일 삭제
+329
-1,148
SP-002-K
colmap global_mapper 의존성 분석 (코드 변경 없음, 분석 전용)
0
0
SP-002-L
holmap C++ mapper 라이브러리 신규 추가 (third_party/holmap/ + 빌드 설정)
+58,758
-1
SP-002-M
process_data.py holmap_mapper 교체 + pycolmap 의존성 완전 제거
+34
-231
SP-002-N
colmap 잔재 제거
+136
-110
SP-002-O
성능 개선 (H mask 제거)
+13
-11
SP-002-P
성능 개선 (RANSAC 변경)
+9
-9
SP-002-Q
성능 개선 (롤백 검증)
+1
-1
합계
+61,729
-1,647
연구 비평가 일 잘함
작업 SP-003 (Optimization)
지시사항 (directives.md)
# PM 지시사항 (Directives)

## 현재 지시

### [지시 ID: SP-003]
- **날짜**: 2026-04-07
- **우선순위**: 높음
- **목표**: SfM 성능 최적화
  - SfM의 성능을 유지하면서 속도를 최적화한다.
- 최적화 목표
  - Baseline 대비, 수렴 시간을 1/10로 단축한다.
  - Baseline은 SP-002-N에서 검증한 시간이다.
    - autoresearch/experiments/results/SP-002/SP-002-N_results.md 확인.
- 최적화 방법
  - SfM 알고리즘보단 연산 최적화에 집중한다.
    - 현재 구조의 연산 병목을 파악하고 개선한다.
    - SfM의 기본 구조와 기본 알고리즘은 유지한다.
    - 전처리, 후처리, 최적화 등의 단계를 개선한다.
- 주의
  - 섣부른 작업은 오히려 성능을 떨어트릴 수 있음을 명심.
  - 여러 개선 후보를 선정한 후, 각 후보에 대한 서브 작업을 만들어서 개별적으로 수행.
  - 성능 실험을 철저히 하여 비교.

## 피드백

## 완료된 지시

### [지시 ID: SP-001]
- **날짜**: 2026-04-06
- **목표**: 첫 테스트 수행. command.md에 주어진 테스트를 실행하고 결과를 기록하라.

### [지시 ID: SP-002]
- **날짜**: 2026-04-06
- **목표**: colmap 의존성 제거
  - 외부 패키지인 colmap은 우리의 사용 목적을 넘어서 지나치게 많은 기능을 지원한다.
  - 우리는 colmap의 sfm (structure from motion 혹은 reconstruction), 그 중에서도 global mapper만을 사용할 것이다.
  - 필요한 기능을 holmap 이름으로 직접 구현하자.
  - 궁극적으로 colmap과 pycolmap을 설치하지 않아도 동작하는 코드를 작성한다.

## 나중 목표 (임의로 수행하지 말 것)
​
실험 결과 표
실험번호
실험 내용
결과
개선 효과 (ske_inlet_marker_1)
누적 개선 효과
SP-003-A
Rerun 시각화 로그 비활성화 (skip_visualization)
visualize_matches 포함 전 단계 Rerun 로그 제거
PASS
98.01s → 87.39s
-10.62s (-10.8%)
-10.62s (-10.8%)
SP-003-B
Loop closure 비활성화 (use_loop_closure=False)
NetVLAD retrieval + loop pair matching 제거
PASS
87.39s → 75.61s
-11.78s (-13.5%)
-22.40s (-22.9%)
SP-003-D
ArUco 병렬화 + BGR 이미지 캐시 재사용
ThreadPoolExecutor 도입, 중복 I/O 제거
PASS
76.88s (ArUco 병렬화 효과 freshbag -39.7%)
실질 개선 미미 (calibrateCamera 병목)
-21.13s (-21.6%)
SP-003-D-1
calibrateCamera 파라미터 최적화 (n_max_markers=50)
마커 입력 수 축소로 calibrateCamera 9.0s → 0.5s
PASS
76.59s → 67.89s
-8.70s (-11.4%)
-30.12s (-30.7%)
SP-003-H
calibrateCamera → scipy 1D 최적화 대체
8~9회 LM 반복 → 1D focal length 스칼라 탐색
PASS
67.89s → 50.24s
-17.65s (-26.0%)
-47.77s (-48.7%)
SP-003-H-2
solvePnP 입력 확장 (4코너 → 64 grid points)
IPPE_SQUARE → ITERATIVE 방식으로 자세 추정 정밀도 향상
PASS
50.24s → 46.94s
-3.30s (-6.6%)
-51.07s (-52.1%)
SP-003-I
CUDA BA 가속 (Ceres GPU DENSE_SCHUR 솔버)
Ceres 2.2.0 CUDA 빌드 + COLMAP CUDA 플래그 활성화
FAIL
46.94s → 76.60s
+29.66s (+63.2% 악화)
변화 없음 (rollback)
SP-003-J-1
torch.compile + mixed precision (LightGlue)
reduce-overhead 모드 + fp16 추론 활성화
FAIL
46.94s → 133.53s
+86.59s (+184% 악화)
변화 없음 (rollback)
SP-003-J-2
feature/matcher 조합 비교 (disk, superpoint, sift)
aliked+lightglue 외 조합 성능 측정 시도
CLOSED
실행 불가 (holmap crash,
의존성 누락으로 비교 무산)
변화 없음
데이터셋별 누적 결과
데이터셋
기준 (SP-002-R)
최종 (H-2 이후)
단축 시간
단축률
ske_inlet_marker_1
98.01s
46.94s
-51.07s
-52.1%
ske_inletup_1
40.46s
20.21s
-20.25s
-50.0%
freshbag_2
78.28s
30.50s
-47.78s
-61.0%
계속 진행 중..
FAQ
Q: Karpathy의 Autoresearch임? https://github.com/karpathy/autoresearch​
A: 그건 아니구요, 참고만 했습니다..
Loop는 배제했고, 제 구조가 더 탄탄합니다.
Q: Ralph, Auto-research 스타일의 루프 왜 없나요?
A: 루프가 동작하려면 Team plan이나 API 필요 (auto mode)
LLM에게 다 맡길 정도의 확신이 안드는 듯.. 안정화 필요
보안 이슈 존재
Q: 왜 한글로 썼나요?
A: 영어를 못해서요.. 영어로 번역해달라하고 구현시켜도 됩니다.
다만 나의 역할이 개발자가 아닌 PM인 이상, 대화를 통한 커뮤니케이션 능력이 매우매우 중요..
영어보다 한국어가 낫지 않나..
Q: 그냥 클로드 코드 Plan모드 쓰면 되잖아요?
A: 다르죠… 무엇이 다를까요?
명시적 역할 분리 (subagents)
Agents의 구체적인 역할 부여
Agents 간의 업무 체계 부여
Agents가 독립적으로 메모리 관리
Agents의 재사용 가능 (다른 프로젝트)
컨텍스트 관리
Agents가 독립적으로 컨텍스트 관리
메인 에이전트 (세션)의 컨텍스트를 청결하게 유지
각 에이전트마다 메모리를 관리하므로, 세션 초기화 유리
컨텍스트 한도 관리 용이
→ 명시적 역할 분리와 컨텍스트 관리는 에이전트 성능 향상에 직결됨
→ 크고 복잡하고 장기적인 프로젝트를 다룰 수 있게 됨
Q: 토큰 많이 씀?
A: $100 요금제 기준, 에이전트 팀 1개 충분히 굴릴 정도. 2팀은 무리일 듯.
토큰 남으면 아까움.
Q: 쓰기 어려움?
A: 쉬움
소소한 팁
메세지 알림음 넣기 (hook)
알림음을 들어야 에이전트를 즉시 쪼을 수 있음.
알림음 및 메세지 패키지 설치 확인
sudo apt install libnotify-bin pulseaudio-utils
​
~/.claude/settings.json
agent 색깔로 구분
~/.claude/agents/autoresearch-xxx.md 파일에서, color 지정
Subagents 간 호출 불가 (nested spawning)
Main agent (세션) 제외하고, 다른 에이전트를 부를 수 없음.
Main agent (orchestrator)가 필요한 이유.
이것 때문에 실험자와 코더에 대한 비평가를 추가할 수 없었음.
실험자와 코더가 비평가를 호출할 수 없어서 효과가 없음
연구 비평가는 연구 제안서에 대해 피드백을 주면 되니까 동작 가능 (순차 작업)
주의 사항
실험자와 코더는 auto mode로 지정함. → Team 플랜이나 API 아니면 auto로 동작하지 않는듯?
auto mode와 bypassPermissions mode는 아주 많은 권한이 부여되므로 주의해야 함.
