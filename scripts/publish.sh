#!/usr/bin/env bash
# Pubblica questo repository su GitHub.com o GHE.com (data residency) con GitHub CLI (gh).
# Inizializza git (se serve), crea il commit iniziale sul branch main, crea il repository e fa push.
# Lanciate "scripts/publish.sh --help" per tutte le opzioni.
set -euo pipefail

COMMIT_MSG="Commit iniziale: materiale del workshop GitHub Copilot Intermediate"
DESCRIPTION="Workshop GitHub Copilot Intermediate - materiale e laboratori per i partecipanti"
SOL_DESCRIPTION="Workshop GitHub Copilot Intermediate - SOLUZIONI (solo facilitatori)"

REPO=""
HOST="${GH_HOST:-github.com}"
VISIBILITY="private"
TEMPLATE=false
WITH_SOLUTIONS=""
SOLUTIONS_REPO=""
DRY_RUN=false
LOCAL_ONLY=false

usage() {
  cat <<'EOF'
Uso: scripts/publish.sh --repo OWNER/REPO [opzioni]

Inizializza git (se serve), crea il commit iniziale sul branch main, crea il repository
con GitHub CLI (gh) e fa push.

Opzioni:
  --repo OWNER/REPO           repository da creare (obbligatorio)
  --host HOST                 host GitHub (default: variabile GH_HOST oppure github.com)
                              GHE.com con data residency: SUBDOMAIN.ghe.com
  --visibility VIS            private (default) | internal | public
  --template                  marca il repository come template ("Use this template")
  --with-solutions DIR        pubblica anche le soluzioni del facilitatore contenute in DIR
                              in un repository PRIVATO SEPARATO (mai nel repository partecipanti)
  --solutions-repo OWNER/R    nome del repository delle soluzioni (default: OWNER/REPO-soluzioni)
  --local-only                solo operazioni locali (git init e commit iniziale): niente gh, niente push
  --dry-run                   mostra i comandi senza eseguirli
  -h, --help                  mostra questo aiuto

Esempi:
  scripts/publish.sh --repo OWNER/REPO --template
  GH_HOST=SUBDOMAIN.ghe.com scripts/publish.sh --repo OWNER/REPO --visibility internal --template
  scripts/publish.sh --repo OWNER/REPO --host SUBDOMAIN.ghe.com --template \
      --with-solutions ../copilot-intermediate-workshop-soluzioni

Equivale, per il repository partecipanti, a:
  GH_HOST=SUBDOMAIN.ghe.com gh repo create OWNER/REPO --private --source=. --push
  GH_HOST=SUBDOMAIN.ghe.com gh repo edit OWNER/REPO --template
EOF
}

info() { printf '==> %s\n' "$*"; }
warn() { printf 'ATTENZIONE: %s\n' "$*" >&2; }
die() { printf 'ERRORE: %s\n' "$*" >&2; exit 1; }

run() {
  if "$DRY_RUN"; then
    printf '[dry-run]'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

need_value() {
  [ "$#" -ge 2 ] && [ -n "$2" ] && [ "${2#--}" = "$2" ] || die "l'opzione $1 richiede un valore."
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --repo) need_value "$@"; REPO="$2"; shift 2 ;;
    --host) need_value "$@"; HOST="$2"; shift 2 ;;
    --visibility) need_value "$@"; VISIBILITY="$2"; shift 2 ;;
    --template) TEMPLATE=true; shift ;;
    --with-solutions) need_value "$@"; WITH_SOLUTIONS="$2"; shift 2 ;;
    --solutions-repo) need_value "$@"; SOLUTIONS_REPO="$2"; shift 2 ;;
    --local-only) LOCAL_ONLY=true; shift ;;
    --dry-run) DRY_RUN=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; die "opzione sconosciuta: $1" ;;
  esac
done

# ---------------------------------------------------------------- validazione parametri
REPO_RE='^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9._-]+$'
[ -n "$REPO" ] || { usage >&2; die "manca --repo OWNER/REPO."; }
[[ "$REPO" =~ $REPO_RE ]] || die "formato non valido per --repo: '$REPO' (atteso OWNER/REPO)."
case "$REPO" in OWNER/*|*/REPO) die "sostituite i segnaposto OWNER/REPO con valori reali." ;; esac

HOST="${HOST#https://}"
HOST="${HOST%/}"
case "$HOST" in SUBDOMAIN.*) die "sostituite il segnaposto SUBDOMAIN con il sottodominio della vostra enterprise." ;; esac

case "$VISIBILITY" in
  private|internal) ;;
  public) warn "visibilità 'public': il repository sarà visibile a chiunque possa accedere all'host." ;;
  *) die "visibilità non valida: '$VISIBILITY' (private | internal | public)." ;;
esac

if [ -n "$WITH_SOLUTIONS" ]; then
  SOLUTIONS_REPO="${SOLUTIONS_REPO:-${REPO}-soluzioni}"
  [[ "$SOLUTIONS_REPO" =~ $REPO_RE ]] || die "formato non valido per --solutions-repo: '$SOLUTIONS_REPO'."
  [ "$SOLUTIONS_REPO" != "$REPO" ] || die "il repository delle soluzioni deve essere diverso da quello dei partecipanti."
fi

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# ---------------------------------------------------------------- prerequisiti
command -v git >/dev/null 2>&1 || die "git non è installato: https://git-scm.com/doc"

if ! "$LOCAL_ONLY"; then
  if ! command -v gh >/dev/null 2>&1; then
    if "$DRY_RUN"; then
      warn "GitHub CLI (gh) non trovata: in modalità --dry-run proseguo comunque."
    else
      die "GitHub CLI (gh) non è installata: https://cli.github.com/"
    fi
  elif ! "$DRY_RUN"; then
    info "Verifico l'autenticazione di gh su $HOST"
    gh auth status --hostname "$HOST" >/dev/null 2>&1 \
      || die "gh non è autenticato su $HOST. Eseguite: gh auth login --hostname $HOST"
  fi
fi
export GH_HOST="$HOST"

# ---------------------------------------------------------------- controlli di sicurezza
# Nessun file riservato ai facilitatori deve finire nel repository dei partecipanti.
FORBIDDEN="$(find "$ROOT" \( -name .git -o -name .venv -o -name venv -o -name node_modules \) -prune -o \
  -type f \( -name 'BUGS.md' -o -name 'fixes.patch' -o -name 'README-FACILITATORE.md' \
  -o -name 'copilot-instructions.md' -o -name '*.agent.md' -o -name 'SKILL.md' \
  -o -name '*.instructions.md' -o -name 'AGENTS.md' -o -name 'REVIEW.md' -o -name '.mcp.json' \
  -o -name 'mcp.json' -o -name 'copilot-setup-steps.yml' -o -name 'test_pricing.py' -o -name 'test_orders.py' \) -print)"
if [ -n "$FORBIDDEN" ]; then
  printf '%s\n' "$FORBIDDEN" >&2
  die "trovati file delle soluzioni nel repository partecipanti: rimuoveteli prima di pubblicare."
fi

SOL_DIR=""
if [ -n "$WITH_SOLUTIONS" ]; then
  [ -d "$WITH_SOLUTIONS" ] || die "cartella delle soluzioni non trovata: $WITH_SOLUTIONS"
  SOL_DIR="$(cd "$WITH_SOLUTIONS" && pwd)"
  case "$SOL_DIR/" in
    "$ROOT"/*) die "la cartella delle soluzioni non può stare dentro il repository partecipanti." ;;
  esac
  [ -f "$SOL_DIR/README-FACILITATORE.md" ] \
    || die "$SOL_DIR non sembra il pacchetto soluzioni (manca README-FACILITATORE.md)."
fi

# ---------------------------------------------------------------- git locale
check_identity() {
  local dir="$1"
  if [ -z "$(git -C "$dir" config user.name || true)" ] || [ -z "$(git -C "$dir" config user.email || true)" ]; then
    if "$DRY_RUN"; then
      warn "identità git non configurata (user.name / user.email)."
    else
      die "configurate l'identità git: git config --global user.name \"Nome Cognome\" && git config --global user.email \"nome@example.com\""
    fi
  fi
}

prepare_repo() {
  local dir="$1"
  if [ ! -d "$dir/.git" ]; then
    info "Inizializzo il repository git in $dir"
    run git -C "$dir" init -q
  fi
  if ! git -C "$dir" rev-parse --verify -q HEAD >/dev/null 2>&1; then
    check_identity "$dir"
    info "Creo il commit iniziale sul branch main in $dir"
    run git -C "$dir" symbolic-ref HEAD refs/heads/main
    run git -C "$dir" add -A
    run git -C "$dir" commit -q -m "$COMMIT_MSG"
  else
    local branch
    branch="$(git -C "$dir" symbolic-ref --short HEAD 2>/dev/null || echo '(detached)')"
    [ "$branch" = "main" ] || die "in $dir il branch corrente è '$branch': passate a main prima di pubblicare."
    [ -z "$(git -C "$dir" status --porcelain)" ] \
      || die "in $dir ci sono modifiche non committate: fate commit (o stash) prima di pubblicare."
    info "Repository git già inizializzato in $dir (branch main, nessuna modifica in sospeso)"
  fi
}

prepare_repo "$ROOT"
[ -z "$SOL_DIR" ] || prepare_repo "$SOL_DIR"

if "$LOCAL_ONLY"; then
  info "Modalità --local-only: nessuna operazione su $HOST."
  exit 0
fi

# ---------------------------------------------------------------- creazione e push
create_and_push() {
  local dir="$1" repo="$2" visibility="$3" description="$4"
  if ! "$DRY_RUN"; then
    if gh repo view "$repo" >/dev/null 2>&1; then
      die "il repository $repo esiste già su $HOST."
    fi
    if git -C "$dir" remote get-url origin >/dev/null 2>&1; then
      die "in $dir esiste già un remote 'origin': rimuovetelo (git remote remove origin) o pubblicate a mano."
    fi
  fi
  info "Creo $repo su $HOST (visibilità: $visibility) e faccio push del branch main"
  run gh repo create "$repo" "--$visibility" --source="$dir" --remote=origin --push --description "$description"
}

create_and_push "$ROOT" "$REPO" "$VISIBILITY" "$DESCRIPTION"

if "$TEMPLATE"; then
  info "Marco $REPO come template repository"
  run gh repo edit "$REPO" --template
fi

if [ -n "$SOL_DIR" ]; then
  warn "le soluzioni vengono pubblicate in un repository PRIVATO SEPARATO ($SOLUTIONS_REPO), mai come template."
  create_and_push "$SOL_DIR" "$SOLUTIONS_REPO" "private" "$SOL_DESCRIPTION"
  warn "date accesso a $SOLUTIONS_REPO solo ai facilitatori (team dedicato) e NON ai partecipanti."
fi

info "Fatto. Repository partecipanti: https://$HOST/$REPO"
[ -z "$SOL_DIR" ] || info "Repository soluzioni (privato): https://$HOST/$SOLUTIONS_REPO"
if [ "$HOST" != "github.com" ]; then
  info "Ricordate di aggiornare il badge CI nel README (github.com -> $HOST) e di sostituire OWNER/REPO."
fi
