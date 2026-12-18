<#
.SYNOPSIS
    Install all 17 PowerPoint AI Agent Skills from powerpoint-agent-skills into a local skills directory.

.DESCRIPTION
    Dynamically discovers every skill folder under ./skills/ (containing SKILL.md)
    and installs them into the target agent skills directory (defaults to
    ~/.gemini/config/skills). Works with Antigravity, Claude Code, Codex, and
    other SKILL.md-compatible AI agents.

.PARAMETER TargetDir
    Destination skills directory. Defaults to ~/.gemini/config/skills.

.PARAMETER DryRun
    Show what would be installed without modifying the filesystem.

.PARAMETER Force
    Overwrite existing skill directories in TargetDir without prompting.

.EXAMPLE
    .\scripts\install-skills.ps1 -DryRun

.EXAMPLE
    .\scripts\install-skills.ps1 -TargetDir "$HOME\.claude\skills" -Force
#>

[CmdletBinding()]
param(
    [string]$TargetDir = (Join-Path $HOME ".gemini\config\skills"),
    [switch]$DryRun,
    [switch]$Force
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillsSource = Join-Path $RepoRoot "skills"

if (-not (Test-Path -LiteralPath $SkillsSource)) {
    throw "Skills source directory not found: $SkillsSource"
}

$DiscoveredDirs = @(Get-ChildItem -LiteralPath $SkillsSource -Directory | Sort-Object Name)
if ($DiscoveredDirs.Count -eq 0) {
    throw "No skill directories found in: $SkillsSource"
}

$ResolvedTarget = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($TargetDir)

Write-Host "powerpoint-agent-skills Installer" -ForegroundColor Cyan
Write-Host "  Source     : $SkillsSource"
Write-Host "  Target     : $ResolvedTarget"
Write-Host "  Discovered : $($DiscoveredDirs.Count) skill folders"
Write-Host "  Mode       : $(if ($DryRun) { 'DRY-RUN' } else { 'INSTALL' })"
Write-Host ""

if (-not $DryRun -and -not (Test-Path -LiteralPath $ResolvedTarget)) {
    New-Item -ItemType Directory -Path $ResolvedTarget -Force | Out-Null
}

$Invalid = @()
$InstalledCount = 0
$SkippedCount = 0

foreach ($Dir in $DiscoveredDirs) {
    $Skill = $Dir.Name
    $SrcPath = $Dir.FullName
    $DstPath = Join-Path $ResolvedTarget $Skill

    $SkillMd = Join-Path $SrcPath "SKILL.md"
    if (-not (Test-Path -LiteralPath $SkillMd)) {
        Write-Host "  [INVALID] $Skill (missing SKILL.md)" -ForegroundColor Red
        $Invalid += $Skill
        continue
    }

    $Exists = Test-Path -LiteralPath $DstPath

    if ($DryRun) {
        if ($Exists -and -not $Force) {
            Write-Host "  [DRY-RUN] Would skip existing: $Skill (use -Force to overwrite)" -ForegroundColor Yellow
            $SkippedCount++
        } elseif ($Exists -and $Force) {
            Write-Host "  [DRY-RUN] Would overwrite: $Skill -> $DstPath" -ForegroundColor Green
            $InstalledCount++
        } else {
            Write-Host "  [DRY-RUN] Would install: $Skill -> $DstPath" -ForegroundColor Green
            $InstalledCount++
        }
        continue
    }

    if ($Exists -and -not $Force) {
        Write-Host "  [SKIP] $Skill already exists at $DstPath (use -Force to overwrite)" -ForegroundColor Yellow
        $SkippedCount++
        continue
    }

    if ($Exists -and $Force) {
        Remove-Item -LiteralPath $DstPath -Recurse -Force
    }

    Copy-Item -LiteralPath $SrcPath -Destination $DstPath -Recurse -Force
    Write-Host "  [OK] Installed $Skill -> $DstPath" -ForegroundColor Green
    $InstalledCount++
}

Write-Host ""
Write-Host "Summary: $InstalledCount $(if ($DryRun) { 'planned' } else { 'installed' }), $SkippedCount skipped, $($Invalid.Count) invalid (total discovered: $($DiscoveredDirs.Count))." -ForegroundColor Cyan

if ($Invalid.Count -gt 0) {
    Write-Error "Invalid skill folders (missing SKILL.md): $($Invalid -join ', ')"
    exit 1
}

exit 0
