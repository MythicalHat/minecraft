# Monifactory x Freak Craft - server installer (Windows PowerShell)
# Downloads Forge 1.20.1-47.4.28 and every server mod from CurseForge's CDN,
# checking each file against the exact version that was tested.
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$ProgressPreference = "SilentlyContinue"
$Forge = "1.20.1-47.4.28"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

if (-not (Get-Command java -ErrorAction SilentlyContinue)) { Write-Host "Java 17 is required: https://adoptium.net/temurin/releases/?version=17"; exit 1 }

if (-not (Test-Path "libraries/net/minecraftforge/forge/$Forge/win_args.txt")) {
  Write-Host "Installing Forge $Forge..."
  Invoke-WebRequest "https://maven.minecraftforge.net/net/minecraftforge/forge/$Forge/forge-$Forge-installer.jar" -OutFile forge-installer.jar
  & java -jar forge-installer.jar --installServer . *> forge-install.log
  if ($LASTEXITCODE -ne 0) { Write-Host "Forge install failed, see forge-install.log"; exit 1 }
  Remove-Item forge-installer.jar, forge-installer.jar.log -ErrorAction SilentlyContinue
}

New-Item -ItemType Directory -Force mods | Out-Null
$rows = Get-Content server-mods.tsv -Encoding UTF8 | Where-Object { $_ } | ForEach-Object { $p = $_ -split "`t"; [pscustomobject]@{Url=$p[0]; Hash=$p[1]; Name=$p[2]} }
$fail = 0; $i = 0
foreach ($r in $rows) {
  $i++; $f = Join-Path "mods" $r.Name
  if ((Test-Path -LiteralPath $f) -and ((Get-FileHash -LiteralPath $f -Algorithm SHA1).Hash.ToLower() -eq $r.Hash)) { continue }
  Write-Host "[$i/$($rows.Count)] $($r.Name)"
  $ok = $false
  foreach ($try in 1..3) {
    try {
      Invoke-WebRequest $r.Url -OutFile "$f.part"
      if ((Get-FileHash -LiteralPath "$f.part" -Algorithm SHA1).Hash.ToLower() -eq $r.Hash) { Move-Item -Force -LiteralPath "$f.part" $f; $ok = $true; break }
    } catch { }
    Remove-Item -LiteralPath "$f.part" -ErrorAction SilentlyContinue; Start-Sleep 2
  }
  if (-not $ok) { Write-Host "  FAILED: $($r.Name)"; $fail++ }
}
$names = $rows.Name
Get-ChildItem mods -Filter *.jar | Where-Object { $names -notcontains $_.Name } | ForEach-Object { Write-Host "Removing unlisted $($_.Name)"; Remove-Item -LiteralPath $_.FullName }

if ($fail -gt 0) { Write-Host "$fail mod(s) failed to download. Run install.bat again."; exit 1 }
Write-Host "Done. Accept the Minecraft EULA by setting eula=true in eula.txt (created on first start), then run start.bat"
