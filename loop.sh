#!/usr/bin/env bash
# ============================================================
# 오토 리서치 루프 하네스 (bash 버전)
# 실행:  bash loop.sh
# 중단:  리포 루트에 STOP 파일 생성 (touch STOP) 또는 Ctrl+C
# ============================================================
set -u

MAX_ITERATIONS="${MAX_ITERATIONS:-60}"   # [가드레일] 총 회차 상한
MAX_TURNS="${MAX_TURNS:-60}"             # [가드레일] 회차당 에이전트 턴 상한
SLEEP_SECONDS="${SLEEP_SECONDS:-15}"     # [가드레일] 회차 간 쿨다운
STALL_LIMIT="${STALL_LIMIT:-3}"          # [가드레일] 연속 무진행 허용 횟수
MODEL="${MODEL:-}"                       # 비우면 CLI 기본 모델

cd "$(dirname "$0")"
command -v claude >/dev/null 2>&1 || { echo "[오류] claude CLI 없음"; exit 1; }
mkdir -p logs

# [가드레일] 도구 허용 목록 — 파일/웹/git(add,commit,status,diff,log)만
ALLOWED_TOOLS="Read,Write,Edit,Glob,Grep,WebSearch,WebFetch,TodoWrite,Bash(git add:*),Bash(git commit:*),Bash(git status:*),Bash(git diff:*),Bash(git log:*)"

stall=0
for ((i=1; i<=MAX_ITERATIONS; i++)); do
  # [가드레일 1] 수동 정지 스위치
  [ -f STOP ] && { echo "[가드레일] STOP 파일 감지 - 루프 종료"; break; }

  # [가드레일 2] 완료 상태 감지
  if grep -q "PHASE: DONE" research/STATE.md 2>/dev/null; then
    echo "[가드레일] PHASE: DONE - 리서치 완료"; break
  fi

  echo ""
  echo "===== Iteration $i/$MAX_ITERATIONS ====="
  head_before=$(git rev-parse HEAD)

  log=$(printf "logs/iter-%03d.log" "$i")
  model_args=()
  [ -n "$MODEL" ] && model_args=(--model "$MODEL")

  # [가드레일 3] 회차당 턴 상한 + 도구 허용 목록으로 격리 실행
  claude -p "$(cat PROMPT.md)" \
    --permission-mode acceptEdits \
    --allowedTools "$ALLOWED_TOOLS" \
    --max-turns "$MAX_TURNS" \
    "${model_args[@]}" > "$log" 2>&1 || echo "[경고] claude 비정상 종료 (exit $?)"
  echo "로그 저장: $log"

  # [가드레일 4] 미커밋 변경 자동 체크포인트
  if [ -n "$(git status --porcelain)" ]; then
    git add -A && git commit -m "auto-checkpoint: iteration $i" >/dev/null
    echo "[가드레일] 미커밋 변경 자동 체크포인트"
  fi

  # [가드레일 5] 진행 정체(stall) 감지
  head_after=$(git rev-parse HEAD)
  if [ "$head_before" = "$head_after" ]; then
    stall=$((stall+1))
    echo "[가드레일] 진행 없음 ($stall/$STALL_LIMIT)"
    [ "$stall" -ge "$STALL_LIMIT" ] && { echo "[가드레일] 정체 한도 초과 - 루프 종료"; break; }
  else
    stall=0
  fi

  sleep "$SLEEP_SECONDS"
done

echo ""
echo "루프 종료. 확인: research/STATE.md (현재 페이즈), paper/DRAFT.md (논문), logs/ (회차 로그)"
