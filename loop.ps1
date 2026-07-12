# ============================================================
# 오토 리서치 루프 하네스 (Windows PowerShell 5.1 호환)
# 실행:  powershell -ExecutionPolicy Bypass -File loop.ps1
# 중단:  리포 루트에 STOP 파일 생성 (New-Item STOP) 또는 Ctrl+C
# ============================================================
param(
    [int]$MaxIterations = 60,     # [가드레일] 총 회차 상한
    [int]$MaxTurns      = 60,     # [가드레일] 회차당 에이전트 턴 상한
    [int]$SleepSeconds  = 15,     # [가드레일] 회차 간 쿨다운 (API 배압)
    [int]$StallLimit    = 3,      # [가드레일] 연속 무진행 허용 횟수
    [string]$Model      = ""      # 비우면 CLI 기본 모델
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
    Write-Host "[오류] claude CLI를 찾을 수 없습니다. 설치 후 다시 실행하세요."
    exit 1
}
if (-not (Test-Path "logs")) { New-Item -ItemType Directory "logs" | Out-Null }

# [가드레일] 도구 허용 목록 — 파일/웹/git(add,commit,status,diff,log)만. 파괴적 명령 차단.
$allowedTools = "Read,Write,Edit,Glob,Grep,WebSearch,WebFetch,TodoWrite," +
                "Bash(git add:*),Bash(git commit:*),Bash(git status:*),Bash(git diff:*),Bash(git log:*)"

$stall = 0
for ($i = 1; $i -le $MaxIterations; $i++) {

    # [가드레일 1] 수동 정지 스위치
    if (Test-Path "STOP") { Write-Host "[가드레일] STOP 파일 감지 - 루프 종료"; break }

    # [가드레일 2] 완료 상태 감지
    $state = ""
    if (Test-Path "research/STATE.md") { $state = Get-Content "research/STATE.md" -Raw -Encoding UTF8 }
    if ($state -match "PHASE:\s*DONE") { Write-Host "[가드레일] PHASE: DONE - 리서치 완료"; break }

    Write-Host ""
    Write-Host ("===== Iteration {0}/{1} =====" -f $i, $MaxIterations)
    $headBefore = git rev-parse HEAD

    $prompt = Get-Content "PROMPT.md" -Raw -Encoding UTF8
    $log = Join-Path "logs" ("iter-{0:d3}.log" -f $i)

    # [가드레일 3] 회차당 턴 상한 + 도구 허용 목록으로 격리 실행
    $claudeArgs = @(
        "-p", $prompt,
        "--permission-mode", "acceptEdits",
        "--allowedTools", $allowedTools,
        "--max-turns", "$MaxTurns"
    )
    if ($Model -ne "") { $claudeArgs += @("--model", $Model) }

    & claude @claudeArgs | Out-File $log -Encoding utf8
    Write-Host ("로그 저장: {0}" -f $log)

    # [가드레일 4] 에이전트가 커밋을 잊었으면 자동 체크포인트 (회차 = 롤백 단위)
    $dirty = git status --porcelain
    if (-not [string]::IsNullOrWhiteSpace(($dirty -join "`n"))) {
        git add -A
        git commit -m ("auto-checkpoint: iteration {0}" -f $i) | Out-Null
        Write-Host "[가드레일] 미커밋 변경 자동 체크포인트"
    }

    # [가드레일 5] 진행 정체(stall) 감지 - 커밋이 늘지 않으면 카운트
    $headAfter = git rev-parse HEAD
    if ($headBefore -eq $headAfter) {
        $stall++
        Write-Host ("[가드레일] 진행 없음 ({0}/{1})" -f $stall, $StallLimit)
        if ($stall -ge $StallLimit) { Write-Host "[가드레일] 정체 한도 초과 - 루프 종료 (STATE.md 확인 필요)"; break }
    } else {
        $stall = 0
    }

    Start-Sleep -Seconds $SleepSeconds
}

Write-Host ""
Write-Host "루프 종료. 확인: research/STATE.md (현재 페이즈), paper/DRAFT.md (논문), logs/ (회차 로그)"
