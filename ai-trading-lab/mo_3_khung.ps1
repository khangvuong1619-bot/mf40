# mo_3_khung.ps1 - mo MOT cua so Windows Terminal chia 3 khung: Claude (lam chinh) | Codex (chi doc) | agy (phan bien).
# Chay: powershell -ExecutionPolicy Bypass -File .\mo_3_khung.ps1
# Can Windows Terminal (lenh wt). Neu khong co: cai "Windows Terminal" tu Microsoft Store.
$d = $PSScriptRoot
if (-not (Get-Command wt -ErrorAction SilentlyContinue)) { Write-Host "Khong thay 'wt'. Cai Windows Terminal tu Microsoft Store roi chay lai."; exit 1 }
$a = "-d `"$d`" --title Claude powershell -NoExit -Command claude ; " +
     "split-pane -V -d `"$d`" --title Codex-chi-doc powershell -NoExit -Command `"codex --sandbox read-only --ask-for-approval on-request`" ; " +
     "split-pane -H -d `"$d`" --title agy-phan-bien powershell -NoExit -Command agy"
Start-Process wt -ArgumentList $a
Write-Host "Da mo 3 khung. Nho: agy -> /config -> Agent Mode = plan. Chi Claude duoc sua code."
