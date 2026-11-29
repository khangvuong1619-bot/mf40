# chay_tat_ca.ps1 - ALL IN ONE (Windows PowerShell 5.1+). CHI DEMO. Khong dat lenh, khong gan EA len chart.
# Chay: powershell -ExecutionPolicy Bypass -File .\chay_tat_ca.ps1
# Dieu kien: MT5 da cai, DANG MO va DA DANG NHAP tai khoan DEMO (script se tu dung neu khong phai demo).
param(
    [string[]]$Symbols = @("XAUUSD", "USOIL", "BTCUSD"),
    [switch]$BoQuaMT5,        # bo qua xuat du lieu (dung CSV co san trong data\)
    [switch]$ChayClaude       # sau khi xong, nho Claude Code (neu da cai) doc bao cao va nhan xet
)
$ErrorActionPreference = "Continue"   # lenh ngoai (pip/pytest) ghi stderr khong duoc lam script chet; ta kiem $LASTEXITCODE thu cong
Set-Location $PSScriptRoot
$utf8 = New-Object System.Text.UTF8Encoding($false)
$nhatKy = New-Object System.Collections.Generic.List[string]
function Ghi($m) { Write-Host $m; $nhatKy.Add($m) | Out-Null }
function Tieu($m) { Ghi ""; Ghi "=== $m ===" }

Tieu "1. Kiem moi truong"
$py = $null
foreach ($c in @("py", "python")) {
    if (Get-Command $c -ErrorAction SilentlyContinue) { $py = $c; break }
}
if (-not $py) { throw "Chua cai Python 3.11+ (https://www.python.org/downloads/, tich 'Add to PATH')." }
$pyArgs = @(); if ($py -eq "py") { $pyArgs = @("-3") }
Ghi ("Python: " + (& $py @pyArgs --version))
if (-not (Test-Path ".venv")) { & $py @pyArgs -m venv .venv }
$vpy = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
& $vpy -m pip install -q --disable-pip-version-check pytest MetaTrader5
if ($LASTEXITCODE -ne 0) { throw "pip install that bai (MetaTrader5 chi co cho Python 64-bit tren Windows)." }
Ghi "Da cai pytest va MetaTrader5 trong .venv"

Tieu "2. Test"
$kqTest = (& $vpy -m pytest -q 2>&1 | Out-String)
Ghi $kqTest.Trim()
if ($LASTEXITCODE -ne 0) { throw "Test do -> dung. Khong chay tiep khi test chua xanh." }

Tieu "3. Xuat du lieu tu MT5 (chi doc, chi DEMO)"
if (-not $BoQuaMT5) {
    $out = (& $vpy -m src.xuat_mt5 @Symbols 2>&1 | Out-String)
    Ghi $out.Trim()
    if ($LASTEXITCODE -ne 0) { throw "Xuat du lieu that bai hoac khong phai DEMO -> dung. Mo MT5, dang nhap tai khoan DEMO roi chay lai." }
} else { Ghi "Bo qua xuat MT5 (dung data\*.csv co san)" }

Tieu "4. Backtest tung ma (phi rieng; tu chay them ban phi gap doi)"
New-Item -ItemType Directory -Force -Path reports | Out-Null
$ketQua = @()
foreach ($s in $Symbols) {
    $csv = "data\${s}_D1.csv"
    if (-not (Test-Path $csv)) { Ghi "[$s] KHONG co $csv -> bo qua"; continue }
    $phi = 3.0   # mac dinh neu khong do duoc spread
    $f = "data\${s}_chi_phi.txt"
    if (Test-Path $f) {
        $t = (Get-Content $f -Raw).Trim()
        if ($t -match '^[0-9.]+$') { $phi = [math]::Round([double]::Parse($t, [Globalization.CultureInfo]::InvariantCulture) / 2 + 1, 1) }
    }
    Ghi "[$s] phi gia dinh moi chieu = $phi bp (spread/2 + 1bp; spread chi do 1 lan, la UOC LUONG THO)"
    $o = (& $vpy -m src.backtest_csv $csv ([string]::Format([Globalization.CultureInfo]::InvariantCulture, "{0}", $phi)) 2>&1 | Out-String)
    Ghi $o.Trim()
    $ketQua += [pscustomobject]@{ Ma = $s; Phi = $phi; KetQua = $o.Trim() }
    Add-Content -Path "reports\so-thu.md" -Encoding UTF8 -Value ("- {0} | {1} | phi {2} bp | SMA200/ATR20x3`n{3}`n" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $s, $phi, $o.Trim())
}

Tieu "5. Bien dich EA (neu tim thay MetaEditor)"
$trangThaiEA = "Chua bien dich (khong tim thay MetaEditor hoac thu muc MQL5\Experts)"
$me = Get-ChildItem "$env:ProgramFiles", "${env:ProgramFiles(x86)}" -Filter metaeditor64.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
$exp = Get-ChildItem "$env:APPDATA\MetaQuotes\Terminal" -Directory -ErrorAction SilentlyContinue |
    ForEach-Object { Join-Path $_.FullName "MQL5\Experts" } | Where-Object { Test-Path $_ } | Select-Object -First 1
if ($me -and $exp) {
    $dst = Join-Path $exp "XAU01_Demo.mq5"
    Copy-Item "mql5\XAU01_Demo.mq5" $dst -Force
    $logEA = Join-Path $PSScriptRoot "reports\bien-dich-ea.log"
    & $me.FullName "/compile:$dst" "/log:$logEA" | Out-Null
    $txt = if (Test-Path $logEA) { Get-Content $logEA -Raw -Encoding Unicode } else { "" }
    if ($txt -match "(\d+) error") { $trangThaiEA = "MetaEditor bao: $($Matches[0]) (xem reports\bien-dich-ea.log)" }
    else { $trangThaiEA = "Da chay bien dich nhung khong doc duoc ket qua - mo MetaEditor, nhan F7 va kiem 0 errors" }
} else { Ghi $trangThaiEA }
Ghi $trangThaiEA

Tieu "6. Bao cao"
$b = New-Object System.Collections.Generic.List[string]
$b.Add("# Bao cao chay may ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))")
$b.Add("")
$b.Add("Chi DEMO. Khong co lenh nao duoc dat. EA chua duoc gan len chart.")
$b.Add("")
$b.Add("## Test")
$b.Add(($kqTest.Trim() -split "`n" | Select-Object -Last 1))
$b.Add("")
$b.Add("## Backtest (du lieu CFD cua broker demo; phi la uoc luong tho)")
foreach ($k in $ketQua) { $b.Add("### $($k.Ma) (phi $($k.Phi) bp)"); $b.Add('```'); $b.Add($k.KetQua); $b.Add('```') }
$b.Add("")
$b.Add("## EA")
$b.Add($trangThaiEA)
$b.Add("")
$b.Add("## Doc ket qua the nao")
$b.Add("- Sharpe nua sau <= 0 -> DUNG y tuong cho ma do. Sharpe > 2 tren nen ngay -> nghi bug nhin truoc.")
$b.Add("- Qua duoc hai luat tren CHUA phai bang chung co loi the: da do tren du lieu ngau nhien, luat nay chi chan duoc mot phan.")
$b.Add("- Chua do khop Strategy Tester; chua co USOIL contract_size that trong backtest (backtest tinh theo loi suat, khong theo lot).")
$b.Add("- Buoc tiep (tay): MT5 Strategy Tester D1 'Every tick based on real ticks', doi chieu so lenh voi Python truoc khi gan EA len chart DEMO.")
[IO.File]::WriteAllLines((Join-Path $PSScriptRoot "reports\bao-cao-chay-may.md"), $b, $utf8)
Ghi "Da ghi reports\bao-cao-chay-may.md"

if ($ChayClaude -and (Get-Command claude -ErrorAction SilentlyContinue)) {
    Tieu "7. Claude Code nhan xet (chi doc + ghi bao cao)"
    $p = "Doc AGENTS.md va reports/bao-cao-chay-may.md. Nhan xet trung thuc: ma nao cham dieu kien dung, rui ro con lai, chi ra mo ta nao trong bao cao co the sai. Ghi nhan xet vao reports/nhan-xet.md. Khong dat lenh, khong sua config/nguong.json, khong sua test."
    claude -p $p --permission-mode acceptEdits
}
Ghi ""
Ghi "XONG. Mo reports\bao-cao-chay-may.md. Chua gan EA len chart - lam sau khi doi chieu Strategy Tester."
