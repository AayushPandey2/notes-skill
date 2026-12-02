<#
.SYNOPSIS
Installs or uninstalls Scriptorium and all /scribe-* command entrypoints for all supported AI agents.

.DESCRIPTION
Copies the self-contained Scriptorium runtime into each target agent skills directory
(~/.agents/skills, ~/.claude/skills, ~/.gemini/skills, ~/.codex/skills, ~/.copilot/skills)
and creates top-level command wrappers (scribe-notes, scribe-ytnotes, scribe-doubt,
scribe-quiz, scribe-audit, scribe-setfolder) pointing to ../scriptorium/skills/<cmd>/SKILL.md
so every agent discovers all commands directly.

.EXAMPLE
powershell -ExecutionPolicy Bypass -File tools/install_skills.ps1

.EXAMPLE
powershell -ExecutionPolicy Bypass -File tools/install_skills.ps1 -Agents gemini,claude

.EXAMPLE
powershell -ExecutionPolicy Bypass -File tools/install_skills.ps1 -Uninstall
#>

[CmdletBinding()]
param(
    [string[]]$Agents = @('agents', 'claude', 'gemini', 'codex', 'copilot'),
    [string[]]$Destinations = @(),
    [switch]$Uninstall,
    [switch]$Force
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $PSScriptRoot
$MarkerName = '.scriptorium-installed'
$CommandNames = @('scribe-notes', 'scribe-ytnotes', 'scribe-doubt', 'scribe-quiz', 'scribe-audit', 'scribe-setfolder')
$RepoOnlyRegex = '\[([^\]]+)\]\(([^)\r\n]*(?:evaluations/|design/|specs/)[^)\r\n]*)\)'

$AgentMap = @{
    'agents'  = (Join-Path $HOME '.agents\skills')
    'claude'  = (Join-Path $HOME '.claude\skills')
    'gemini'  = (Join-Path $HOME '.gemini\skills')
    'codex'   = (Join-Path $HOME '.codex\skills')
    'copilot' = (Join-Path $HOME '.copilot\skills')
}

$TargetDirs = @()
if ($Destinations.Count -gt 0) {
    $TargetDirs = $Destinations
} else {
    foreach ($agent in $Agents) {
        $key = $agent.ToLowerInvariant().Trim()
        if (-not $AgentMap.ContainsKey($key)) {
            throw "Unknown agent '$agent'. Supported: $($AgentMap.Keys -join ', ')"
        }
        $TargetDirs += $AgentMap[$key]
    }
}

function Copy-RuntimeTree {
    param(
        [string]$SourceRoot,
        [string]$DestSkillRoot
    )

    if (Test-Path -LiteralPath $DestSkillRoot) {
        $markerPath = Join-Path $DestSkillRoot $MarkerName
        if (-not (Test-Path -LiteralPath $markerPath) -and -not $Force) {
            throw "Refusing to overwrite unmanaged directory '$DestSkillRoot'. Re-run with -Force to replace it."
        }
        Remove-Item -LiteralPath $DestSkillRoot -Recurse -Force
    }

    New-Item -ItemType Directory -Path $DestSkillRoot -Force | Out-Null

    foreach ($topFile in @('SKILL.md', 'router.md', '.skills.json')) {
        $src = Join-Path $SourceRoot $topFile
        if (Test-Path -LiteralPath $src) {
            $dst = Join-Path $DestSkillRoot $topFile
            if ($topFile.EndsWith('.md')) {
                $content = Get-Content -LiteralPath $src -Raw -Encoding UTF8
                $content = [regex]::Replace($content, $RepoOnlyRegex, '$1 (repository-only reference)')
                [System.IO.File]::WriteAllText($dst, $content, (New-Object System.Text.UTF8Encoding($false)))
            } else {
                Copy-Item -LiteralPath $src -Destination $dst -Force
            }
        }
    }

    foreach ($dirName in @('core', 'skills', 'docs')) {
        $srcDir = Join-Path $SourceRoot $dirName
        if (-not (Test-Path -LiteralPath $srcDir)) { continue }

        $files = Get-ChildItem -LiteralPath $srcDir -Recurse -File
        foreach ($file in $files) {
            $rel = $file.FullName.Substring($SourceRoot.Length).TrimStart('\', '/').Replace('\', '/')
            if ($dirName -eq 'docs' -and ($rel.StartsWith('docs/design/') -or $rel.StartsWith('docs/specs/'))) {
                continue
            }
            $dst = Join-Path $DestSkillRoot ($rel.Replace('/', [System.IO.Path]::DirectorySeparatorChar))
            $dstParent = Split-Path -Parent $dst
            if (-not (Test-Path -LiteralPath $dstParent)) {
                New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
            }
            if ($file.Extension -eq '.md') {
                $content = Get-Content -LiteralPath $file.FullName -Raw -Encoding UTF8
                $content = [regex]::Replace($content, $RepoOnlyRegex, '$1 (repository-only reference)')
                [System.IO.File]::WriteAllText($dst, $content, (New-Object System.Text.UTF8Encoding($false)))
            } else {
                Copy-Item -LiteralPath $file.FullName -Destination $dst -Force
            }
        }
    }

    [System.IO.File]::WriteAllText((Join-Path $DestSkillRoot $MarkerName), "scriptorium`n", (New-Object System.Text.UTF8Encoding($false)))
}

function Get-FrontmatterDescription {
    param([string]$SkillFile)
    $raw = Get-Content -LiteralPath $SkillFile -Raw -Encoding UTF8
    $match = [regex]::Match($raw, '(?ms)^---\r?\n(.*?)\r?\n---')
    if (-not $match.Success) { return '' }
    $fm = $match.Groups[1].Value
    $descMatch = [regex]::Match($fm, '(?m)^description:\s*(.+)$')
    if ($descMatch.Success) {
        return $descMatch.Groups[1].Value.Trim()
    }
    return ''
}

foreach ($dest in $TargetDirs) {
    $destFull = [System.IO.Path]::GetFullPath($dest)
    if ($Uninstall) {
        foreach ($folder in (@('scriptorium') + $CommandNames)) {
            $targetPath = Join-Path $destFull $folder
            if (Test-Path -LiteralPath $targetPath) {
                $markerPath = Join-Path $targetPath $MarkerName
                if ((Test-Path -LiteralPath $markerPath) -or $Force) {
                    Remove-Item -LiteralPath $targetPath -Recurse -Force
                    Write-Host "Removed $targetPath"
                } else {
                    Write-Warning "Skipped unmanaged directory $targetPath (use -Force to remove)"
                }
            }
        }
        continue
    }

    New-Item -ItemType Directory -Path $destFull -Force | Out-Null
    $scriptoriumRoot = Join-Path $destFull 'scriptorium'
    Copy-RuntimeTree -SourceRoot $RepoRoot -DestSkillRoot $scriptoriumRoot

    foreach ($cmd in $CommandNames) {
        $canonSkill = Join-Path $scriptoriumRoot "skills\$cmd\SKILL.md"
        if (-not (Test-Path -LiteralPath $canonSkill)) {
            throw "Missing canonical skill entrypoint: $canonSkill"
        }
        $desc = Get-FrontmatterDescription -SkillFile $canonSkill
        $cmdDir = Join-Path $destFull $cmd
        if (Test-Path -LiteralPath $cmdDir) {
            $markerPath = Join-Path $cmdDir $MarkerName
            if (-not (Test-Path -LiteralPath $markerPath) -and -not $Force) {
                throw "Refusing to overwrite unmanaged directory '$cmdDir'. Re-run with -Force to replace it."
            }
            Remove-Item -LiteralPath $cmdDir -Recurse -Force
        }
        New-Item -ItemType Directory -Path $cmdDir -Force | Out-Null

        $wrapper = @"
---
name: $cmd
description: $desc
---

# $cmd

Read [the complete skill](../scriptorium/skills/$cmd/SKILL.md) before starting the task. Follow its instructions and resolve its references from its own location.
"@
        [System.IO.File]::WriteAllText((Join-Path $cmdDir 'SKILL.md'), ($wrapper.TrimEnd() + "`n"), (New-Object System.Text.UTF8Encoding($false)))
        [System.IO.File]::WriteAllText((Join-Path $cmdDir $MarkerName), "scriptorium-command:$cmd`n", (New-Object System.Text.UTF8Encoding($false)))
    }

    Write-Host "Installed scriptorium + $($CommandNames.Count) commands -> $destFull"
}
