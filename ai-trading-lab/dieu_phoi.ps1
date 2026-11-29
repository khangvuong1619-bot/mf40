# dieu_phoi.ps1 - chay tuan tu trong MOT cua so. Chi DEMO. Khong dat lenh, khong sua code.
# Chay: powershell -ExecutionPolicy Bypass -File .\dieu_phoi.ps1
# Vai: Claude Code = nguoi lam chinh (ban tu mo rieng). Script nay chi: (1) chay pipeline, (2) nho Codex soat (CHI DOC),
#      (3) chep prompt phan bien cho agy vao clipboard (agy dan tay, o che do plan), (4) gom ket qua vao reports\.
param([switch]$BoQuaPipeline, [switch]$BoQuaCodex)
$ErrorActionPreference = "Continue"
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force -Path reports | Out-Null
function Tieu($m) { Write-Host ""; Write-Host "=== $m ===" -ForegroundColor Cyan }
function Hoi($m) { $r = Read-Host "$m (y/N)"; return ($r -eq "y" -or $r -eq "Y") }

Tieu "Buoc 1/3: Pipeline (test, du lieu MT5 demo, backtest, bien dich EA)"
if (-not $BoQuaPipeline) {
    if (Hoi "MT5 dang mo va dang nhap tai khoan DEMO? Chay pipeline") {
        powershell -ExecutionPolicy Bypass -File .\chay_tat_ca.ps1
    } else { Write-Host "Bo qua pipeline." }
} else { Write-Host "Bo qua pipeline (theo tham so)." }

Tieu "Buoc 2/3: Codex soat doc lap (CHI DOC, sandbox read-only)"
if (-not $BoQuaCodex -and (Get-Command codex -ErrorAction SilentlyContinue)) {
    if (Hoi "Nho Codex soat code va bao cao (khong sua file)? Dung ha muc goi ChatGPT cua ban") {
        Get-Content -Raw -Encoding UTF8 .\prompts\soat-codex.md |
            codex exec --sandbox read-only -o reports\soat-codex.md -
        if (Test-Path reports\soat-codex.md) { Write-Host "Da ghi reports\soat-codex.md" }
        else { Write-Host "Khong thay reports\soat-codex.md. Neu codex bao sai co (-o / --sandbox), chay 'codex exec --help' va dan loi cho Claude." }
    }
} else { Write-Host "Bo qua Codex (chua cai hoac bi tat)." }

Tieu "Buoc 3/3: Antigravity phan bien (dan tay, che do PLAN)"
Get-Content -Raw -Encoding UTF8 .\prompts\phan-bien-agy.md | Set-Clipboard
Write-Host "Da CHEP prompt phan bien vao clipboard."
Write-Host "1) Mo cua so khac: cd $PSScriptRoot ; agy"
Write-Host "2) Gõ /config -> Agent Mode = plan (KHONG de 'auto'). Esc thoat."
Write-Host "3) Dan (Ctrl+V) prompt. Luu cau tra loi vao reports\phan-bien-agy.md"

Tieu "Xong. Buoc tiep theo"
Write-Host "Quay lai cua so Claude Code va go:"
Write-Host "  Doc reports\bao-cao-chay-may.md, reports\soat-codex.md, reports\phan-bien-agy.md."
Write-Host "  Neu hai nguon bat dong, kiem bang test hoac du lieu, khong tin mo hinh nao. Chi sua cho co bang chung. Khong commit/push khi chua hoi toi."
