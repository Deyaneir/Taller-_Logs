$InputFile = $null
$Prefix = "x"
$l = 1000
$d = $false
$suffix = ""

$i = 0
while ($i -lt $args.Count) {
    switch -Regex ($args[$i]) {
        '^-l$' { $l = [int]$args[++$i] }
        '^-d$' { $d = $true }
        '^--additional-suffix=(.+)$' { $suffix = $matches[1] }
        '^--additional-suffix$' { $suffix = $args[++$i] }
        default {
            if ($InputFile -eq $null) { $InputFile = $args[$i] }
            elseif ($Prefix -eq "x" -and $args[$i] -notmatch '^-') { $Prefix = $args[$i] }
        }
    }
    $i++
}

if ($InputFile -eq $null) { throw "Se requiere archivo de entrada" }

$counter = 0
Get-Content $InputFile -ReadCount $l | ForEach-Object {
    $ext = if ($d) { $counter.ToString("00") } else { [char](97 + $counter) }
    $_ | Out-File -Encoding utf8 "$Prefix$ext$suffix"
    $counter++
}
