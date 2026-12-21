param(
    [string]$SkillName,
    [string]$SkillRoot = (Join-Path $HOME ".codex\skills"),
    [string]$ProjectRoot = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = "Stop"
$catalogPath = Join-Path $ProjectRoot "catalog.json"
$catalog = Get-Content -LiteralPath $catalogPath -Raw | ConvertFrom-Json
New-Item -ItemType Directory -Path $SkillRoot -Force | Out-Null

$selected = @($catalog.skills | Where-Object { -not $SkillName -or $_.name -eq $SkillName })
if ($SkillName -and $selected.Count -eq 0) {
    throw "Skill is not registered in catalog.json: $SkillName"
}

foreach ($skill in $selected) {
    $source = (Resolve-Path -LiteralPath (Join-Path $ProjectRoot $skill.path)).Path
    $target = Join-Path $SkillRoot $skill.name
    if (Test-Path -LiteralPath $target) {
        $item = Get-Item -LiteralPath $target -Force
        $targetPaths = @($item.Target | ForEach-Object {
            if ([System.IO.Path]::IsPathRooted($_)) { $_ } else { Join-Path $item.Parent.FullName $_ }
        })
        if (($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -and
            ($targetPaths | Where-Object { [System.IO.Path]::GetFullPath($_) -eq [System.IO.Path]::GetFullPath($source) })) {
            Write-Host "Already installed: $($skill.name)"
            continue
        }
        throw "Install target exists and is not a junction to the AweKit source: $target"
    }
    New-Item -ItemType Junction -Path $target -Target $source | Out-Null
    Write-Host "Installed $($skill.name) -> $source"
}
