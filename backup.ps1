param(
  [string]$RemoteUrl = "",
  [string]$Branch = "main",
  [string]$Message = ""
)

$ErrorActionPreference = "Stop"

function Write-Step([string]$Text) {
  Write-Host "[backup] $Text"
}

function Invoke-Git {
  param(
    [Parameter(Mandatory = $true)]
    [string[]]$Args,
    [switch]$AllowFail
  )

  & git @Args
  $code = $LASTEXITCODE

  if (-not $AllowFail -and $code -ne 0) {
    throw "git $($Args -join ' ') failed with exit code $code"
  }

  return $code
}

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  throw "git is not installed or not in PATH."
}

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $repoRoot

if (-not (Test-Path ".git")) {
  Invoke-Git -Args @("init") | Out-Null
  Invoke-Git -Args @("branch", "-M", $Branch) | Out-Null
  Write-Step "Initialized git repository on branch '$Branch'."
}

$name = (git config --get user.name 2>$null)
$email = (git config --get user.email 2>$null)

if ([string]::IsNullOrWhiteSpace($name) -or [string]::IsNullOrWhiteSpace($email)) {
  $defaultName = if ([string]::IsNullOrWhiteSpace($env:USERNAME)) { "Backup Bot" } else { $env:USERNAME }
  $defaultEmail = if ([string]::IsNullOrWhiteSpace($env:USERNAME)) { "backup-bot@local" } else { "$($env:USERNAME)@local" }

  Invoke-Git -Args @("config", "user.name", $defaultName) | Out-Null
  Invoke-Git -Args @("config", "user.email", $defaultEmail) | Out-Null
  Write-Step "Configured local git identity as '$defaultName <$defaultEmail>'."
  Write-Step "You can change it later with: git config user.name \"Your Name\"; git config user.email \"you@example.com\""
}

if ([string]::IsNullOrWhiteSpace($Message)) {
  $Message = "backup: $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
}

if (-not [string]::IsNullOrWhiteSpace($RemoteUrl)) {
  $currentOrigin = (git remote get-url origin 2>$null)

  if ([string]::IsNullOrWhiteSpace($currentOrigin)) {
    Invoke-Git -Args @("remote", "add", "origin", $RemoteUrl) | Out-Null
    Write-Step "Added remote 'origin'."
  } elseif ($currentOrigin.Trim() -ne $RemoteUrl) {
    Invoke-Git -Args @("remote", "set-url", "origin", $RemoteUrl) | Out-Null
    Write-Step "Updated remote 'origin'."
  }
}

Invoke-Git -Args @("add", "-A") | Out-Null

$status = git status --porcelain
if ([string]::IsNullOrWhiteSpace(($status -join ""))) {
  Write-Step "No changes to commit."
} else {
  Invoke-Git -Args @("commit", "-m", $Message) | Out-Null
  Write-Step "Committed changes."
}

$originExists = $false
$originUrl = (git remote get-url origin 2>$null)
if ($LASTEXITCODE -eq 0 -and -not [string]::IsNullOrWhiteSpace($originUrl)) {
  $originExists = $true
}

if ($originExists) {
  Invoke-Git -Args @("branch", "-M", $Branch) | Out-Null

  $upstream = (git rev-parse --abbrev-ref --symbolic-full-name "@{u}" 2>$null)
  if ($LASTEXITCODE -eq 0 -and -not [string]::IsNullOrWhiteSpace($upstream)) {
    Invoke-Git -Args @("push") | Out-Null
  } else {
    Invoke-Git -Args @("push", "-u", "origin", $Branch) | Out-Null
  }

  Write-Step "Pushed to remote repository."
} else {
  Write-Step "No remote configured. Backup is local only."
  Write-Step "To push to GitHub, run: .\\backup.ps1 -RemoteUrl https://github.com/<user>/<repo>.git"
}
