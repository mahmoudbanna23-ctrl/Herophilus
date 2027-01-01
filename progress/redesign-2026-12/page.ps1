param([string]$html, [int]$w, [int]$vh, [string]$outPrefix)
# Renders $html at width $w: one viewport shot ($w x $vh) and a full-page shot cut into $vh-tall slices.
$ErrorActionPreference = 'Continue'
$chrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
if (-not (Test-Path $chrome)) { $chrome = 'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe' }
$url = 'file:///' + ($html -replace '\\','/')
function Shot($out, $h) {
  for ($i = 0; $i -lt 3; $i++) {
    if (Test-Path $out) { Remove-Item $out }
    & $chrome --headless=new --disable-gpu --hide-scrollbars --user-data-dir="D:/scratch 2026/chrome-prof-icons" --window-size="$w,$h" --screenshot="$out" $url 2>$null | Out-Null
    Start-Sleep -Milliseconds 500
    if ((Test-Path $out) -and (Get-Item $out).Length -gt 5000) { return }
  }
}
Shot "$outPrefix-view.png" $vh
$tall = "$outPrefix-fulltmp.png"
Shot $tall 12000
Add-Type -AssemblyName System.Drawing
$src = [System.Drawing.Bitmap]::FromFile($tall)
$bg = $src.GetPixel(2, $src.Height - 2)
$last = 0
for ($y = $src.Height - 1; $y -ge 0; $y -= 4) {
  $hit = $false
  for ($x = 0; $x -lt $src.Width; $x += 8) { $p = $src.GetPixel($x, $y); if ([math]::Abs($p.R-$bg.R)+[math]::Abs($p.G-$bg.G)+[math]::Abs($p.B-$bg.B) -gt 12) { $hit = $true; break } }
  if ($hit) { $last = $y; break }
}
$h = [math]::Min($src.Height, $last + 40)
$n = 0
for ($top = 0; $top -lt $h; $top += $vh) {
  $n++
  $r = New-Object System.Drawing.Rectangle 0, $top, $src.Width, ([math]::Min($vh, $h - $top))
  $c = $src.Clone($r, $src.PixelFormat); $c.Save("$outPrefix-part$n.png", [System.Drawing.Imaging.ImageFormat]::Png); $c.Dispose()
}
$src.Dispose(); Remove-Item $tall
"$outPrefix : height ~$h, parts $n"
