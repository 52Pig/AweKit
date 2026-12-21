param(
    [string]$ProjectRoot = (Split-Path -Parent $PSScriptRoot)
)

$ErrorActionPreference = "Stop"
$validator = Join-Path $PSScriptRoot "validate_skills.py"
python $validator --project-root $ProjectRoot
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

$skillCreatorValidator = Join-Path $HOME ".codex\skills\.system\skill-creator\scripts\quick_validate.py"
if (Test-Path -LiteralPath $skillCreatorValidator) {
    $catalog = Get-Content -LiteralPath (Join-Path $ProjectRoot "catalog.json") -Raw | ConvertFrom-Json
    foreach ($skill in $catalog.skills) {
        $skillPath = Join-Path $ProjectRoot $skill.path
        python $skillCreatorValidator $skillPath
        if ($LASTEXITCODE -ne 0) {
            exit $LASTEXITCODE
        }
    }
}
