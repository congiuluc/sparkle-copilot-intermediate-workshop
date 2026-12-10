<#
.SYNOPSIS
  Pubblica questo repository su GitHub.com o GHE.com (data residency) con GitHub CLI (gh).

.DESCRIPTION
  Inizializza git (se serve), crea il commit iniziale sul branch main, crea il repository
  con "gh repo create" e fa push. Facoltativamente lo marca come template e pubblica le
  soluzioni del facilitatore in un repository PRIVATO SEPARATO (mai nel repository partecipanti).

  Per il repository partecipanti equivale a:
    $env:GH_HOST = 'SUBDOMAIN.ghe.com'; gh repo create OWNER/REPO --private --source=. --push
    gh repo edit OWNER/REPO --template

.PARAMETER Repo
  Repository da creare, nel formato OWNER/REPO (obbligatorio).
.PARAMETER GhHost
  Host GitHub. Default: variabile d'ambiente GH_HOST oppure github.com. Per GHE.com: SUBDOMAIN.ghe.com
.PARAMETER Visibility
  private (default) | internal | public
.PARAMETER Template
  Marca il repository come template ("Use this template").
.PARAMETER WithSolutions
  Cartella con il pacchetto soluzioni del facilitatore da pubblicare in un repository privato separato.
.PARAMETER SolutionsRepo
  Nome del repository delle soluzioni (default: OWNER/REPO-soluzioni).
.PARAMETER LocalOnly
  Solo operazioni locali (git init e commit iniziale): niente gh, niente push.
.PARAMETER DryRun
  Mostra i comandi senza eseguirli.

.EXAMPLE
  .\scripts\publish.ps1 -Repo OWNER/REPO -Template
.EXAMPLE
  .\scripts\publish.ps1 -Repo OWNER/REPO -GhHost SUBDOMAIN.ghe.com -Visibility internal -Template
.EXAMPLE
  .\scripts\publish.ps1 -Repo OWNER/REPO -GhHost SUBDOMAIN.ghe.com -Template -WithSolutions ..\copilot-intermediate-workshop-soluzioni
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Repo,

    [string]$GhHost = $(if ($env:GH_HOST) { $env:GH_HOST } else { 'github.com' }),

    [ValidateSet('private', 'internal', 'public')]
    [string]$Visibility = 'private',

    [switch]$Template,

    [string]$WithSolutions = '',

    [string]$SolutionsRepo = '',

    [switch]$LocalOnly,

    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$CommitMessage = 'Commit iniziale: materiale del workshop GitHub Copilot Intermediate'
$Description = 'Workshop GitHub Copilot Intermediate - materiale e laboratori per i partecipanti'
$SolDescription = 'Workshop GitHub Copilot Intermediate - SOLUZIONI (solo facilitatori)'
$RepoPattern = '^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9._-]+$'

function Write-Info([string]$Message) { Write-Host "==> $Message" -ForegroundColor Cyan }
function Write-Warn([string]$Message) { Write-Host "ATTENZIONE: $Message" -ForegroundColor Yellow }
function Stop-WithError([string]$Message) {
    Write-Host "ERRORE: $Message" -ForegroundColor Red
    exit 1
}

# Esegue un comando nativo e interrompe lo script se fallisce (o lo stampa in modalità DryRun).
function Invoke-Step {
    param([string]$Exe, [string[]]$Arguments)
    if ($DryRun) {
        Write-Host "[dry-run] $Exe $($Arguments -join ' ')"
        return
    }
    & $Exe @Arguments
    if ($LASTEXITCODE -ne 0) { Stop-WithError "comando fallito ($LASTEXITCODE): $Exe $($Arguments -join ' ')" }
}

# Esegue un comando nativo in silenzio e restituisce l'exit code (per i controlli).
function Test-Native {
    param([string]$Exe, [string[]]$Arguments)
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        & $Exe @Arguments *> $null
        return $LASTEXITCODE
    }
    finally {
        $ErrorActionPreference = $previous
    }
}

# Esegue un comando nativo e ne restituisce l'output (stringa vuota se fallisce).
function Get-NativeOutput {
    param([string]$Exe, [string[]]$Arguments)
    $previous = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $out = & $Exe @Arguments 2>$null
        if ($LASTEXITCODE -ne 0 -or $null -eq $out) { return '' }
        return (@($out) -join "`n").Trim()
    }
    finally {
        $ErrorActionPreference = $previous
    }
}

# ---------------------------------------------------------------- validazione parametri
if ($Repo -notmatch $RepoPattern) { Stop-WithError "formato non valido per -Repo: '$Repo' (atteso OWNER/REPO)." }
if ($Repo -like 'OWNER/*' -or $Repo -like '*/REPO') { Stop-WithError 'sostituite i segnaposto OWNER/REPO con valori reali.' }

$GhHost = $GhHost -replace '^https://', '' -replace '/$', ''
if ($GhHost -like 'SUBDOMAIN.*') { Stop-WithError 'sostituite il segnaposto SUBDOMAIN con il sottodominio della vostra enterprise.' }
if ($Visibility -eq 'public') { Write-Warn "visibilità 'public': il repository sarà visibile a chiunque possa accedere all'host." }

if ($WithSolutions) {
    if (-not $SolutionsRepo) { $SolutionsRepo = "$Repo-soluzioni" }
    if ($SolutionsRepo -notmatch $RepoPattern) { Stop-WithError "formato non valido per -SolutionsRepo: '$SolutionsRepo'." }
    if ($SolutionsRepo -eq $Repo) { Stop-WithError 'il repository delle soluzioni deve essere diverso da quello dei partecipanti.' }
}

$Root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path

# ---------------------------------------------------------------- prerequisiti
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { Stop-WithError 'git non è installato: https://git-scm.com/doc' }

if (-not $LocalOnly) {
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        if ($DryRun) { Write-Warn 'GitHub CLI (gh) non trovata: in modalità -DryRun proseguo comunque.' }
        else { Stop-WithError 'GitHub CLI (gh) non è installata: https://cli.github.com/' }
    }
    elseif (-not $DryRun) {
        Write-Info "Verifico l'autenticazione di gh su $GhHost"
        if ((Test-Native -Exe 'gh' -Arguments @('auth', 'status', '--hostname', $GhHost)) -ne 0) {
            Stop-WithError "gh non è autenticato su $GhHost. Eseguite: gh auth login --hostname $GhHost"
        }
    }
}
$env:GH_HOST = $GhHost

# ---------------------------------------------------------------- controlli di sicurezza
# Nessun file riservato ai facilitatori deve finire nel repository dei partecipanti.
$forbiddenNames = @(
    'BUGS.md', 'fixes.patch', 'README-FACILITATORE.md', 'copilot-instructions.md', 'SKILL.md',
    'AGENTS.md', 'REVIEW.md', '.mcp.json', 'mcp.json', 'copilot-setup-steps.yml', 'test_pricing.py', 'test_orders.py'
)
$skipDirs = @('.git', '.venv', 'venv', 'node_modules')
$forbidden = @(Get-ChildItem -Path $Root -Recurse -File -Force | Where-Object {
        $relative = $_.FullName.Substring($Root.Length).TrimStart('\', '/')
        $first = ($relative -split '[\\/]')[0]
        ($skipDirs -notcontains $first) -and (
            ($forbiddenNames -contains $_.Name) -or $_.Name -like '*.agent.md' -or $_.Name -like '*.instructions.md'
        )
    })
if ($forbidden.Count -gt 0) {
    $forbidden | ForEach-Object { Write-Host $_.FullName }
    Stop-WithError 'trovati file delle soluzioni nel repository partecipanti: rimuoveteli prima di pubblicare.'
}

$SolDir = ''
if ($WithSolutions) {
    if (-not (Test-Path -Path $WithSolutions -PathType Container)) { Stop-WithError "cartella delle soluzioni non trovata: $WithSolutions" }
    $SolDir = (Resolve-Path $WithSolutions).Path
    $rootWithSep = $Root.TrimEnd('\', '/') + [IO.Path]::DirectorySeparatorChar
    if (($SolDir.TrimEnd('\', '/') + [IO.Path]::DirectorySeparatorChar).StartsWith($rootWithSep, [StringComparison]::OrdinalIgnoreCase)) {
        Stop-WithError 'la cartella delle soluzioni non può stare dentro il repository partecipanti.'
    }
    if (-not (Test-Path (Join-Path $SolDir 'README-FACILITATORE.md'))) {
        Stop-WithError "$SolDir non sembra il pacchetto soluzioni (manca README-FACILITATORE.md)."
    }
}

# ---------------------------------------------------------------- git locale
function Assert-GitIdentity([string]$Dir) {
    $name = Get-NativeOutput -Exe 'git' -Arguments @('-C', $Dir, 'config', 'user.name')
    $email = Get-NativeOutput -Exe 'git' -Arguments @('-C', $Dir, 'config', 'user.email')
    if (-not $name -or -not $email) {
        if ($DryRun) { Write-Warn 'identità git non configurata (user.name / user.email).' }
        else { Stop-WithError 'configurate l''identità git: git config --global user.name "Nome Cognome"; git config --global user.email "nome@example.com"' }
    }
}

function Initialize-Repo([string]$Dir) {
    if (-not (Test-Path (Join-Path $Dir '.git'))) {
        Write-Info "Inizializzo il repository git in $Dir"
        Invoke-Step -Exe 'git' -Arguments @('-C', $Dir, 'init', '-q')
    }
    if ((Test-Native -Exe 'git' -Arguments @('-C', $Dir, 'rev-parse', '--verify', '-q', 'HEAD')) -ne 0) {
        Assert-GitIdentity $Dir
        Write-Info "Creo il commit iniziale sul branch main in $Dir"
        Invoke-Step -Exe 'git' -Arguments @('-C', $Dir, 'symbolic-ref', 'HEAD', 'refs/heads/main')
        Invoke-Step -Exe 'git' -Arguments @('-C', $Dir, 'add', '-A')
        Invoke-Step -Exe 'git' -Arguments @('-C', $Dir, 'commit', '-q', '-m', $CommitMessage)
    }
    else {
        $branch = Get-NativeOutput -Exe 'git' -Arguments @('-C', $Dir, 'symbolic-ref', '--short', 'HEAD')
        if ($branch -ne 'main') { Stop-WithError "in $Dir il branch corrente è '$branch': passate a main prima di pubblicare." }
        $status = Get-NativeOutput -Exe 'git' -Arguments @('-C', $Dir, 'status', '--porcelain')
        if ($status) { Stop-WithError "in $Dir ci sono modifiche non committate: fate commit (o stash) prima di pubblicare." }
        Write-Info "Repository git già inizializzato in $Dir (branch main, nessuna modifica in sospeso)"
    }
}

Initialize-Repo $Root
if ($SolDir) { Initialize-Repo $SolDir }

if ($LocalOnly) {
    Write-Info "Modalità -LocalOnly: nessuna operazione su $GhHost."
    exit 0
}

# ---------------------------------------------------------------- creazione e push
function Publish-Repo([string]$Dir, [string]$Name, [string]$Vis, [string]$Desc) {
    if (-not $DryRun) {
        if ((Test-Native -Exe 'gh' -Arguments @('repo', 'view', $Name)) -eq 0) { Stop-WithError "il repository $Name esiste già su $GhHost." }
        if ((Test-Native -Exe 'git' -Arguments @('-C', $Dir, 'remote', 'get-url', 'origin')) -eq 0) {
            Stop-WithError "in $Dir esiste già un remote 'origin': rimuovetelo (git remote remove origin) o pubblicate a mano."
        }
    }
    Write-Info "Creo $Name su $GhHost (visibilità: $Vis) e faccio push del branch main"
    Invoke-Step -Exe 'gh' -Arguments @('repo', 'create', $Name, "--$Vis", "--source=$Dir", '--remote=origin', '--push', '--description', $Desc)
}

Publish-Repo -Dir $Root -Name $Repo -Vis $Visibility -Desc $Description

if ($Template) {
    Write-Info "Marco $Repo come template repository"
    Invoke-Step -Exe 'gh' -Arguments @('repo', 'edit', $Repo, '--template')
}

if ($SolDir) {
    Write-Warn "le soluzioni vengono pubblicate in un repository PRIVATO SEPARATO ($SolutionsRepo), mai come template."
    Publish-Repo -Dir $SolDir -Name $SolutionsRepo -Vis 'private' -Desc $SolDescription
    Write-Warn "date accesso a $SolutionsRepo solo ai facilitatori (team dedicato) e NON ai partecipanti."
}

Write-Info "Fatto. Repository partecipanti: https://$GhHost/$Repo"
if ($SolDir) { Write-Info "Repository soluzioni (privato): https://$GhHost/$SolutionsRepo" }
if ($GhHost -ne 'github.com') {
    Write-Info "Ricordate di aggiornare il badge CI nel README (github.com -> $GhHost) e di sostituire OWNER/REPO."
}
