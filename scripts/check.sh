#!/usr/bin/env bash
# Verifica che sia disponibile Python >= 3.11 ed esegue i test del repository.
# Se pytest non è installato usa il runner di riserva scripts/mini_pytest.py.
#
# Uso: ./scripts/check.sh [argomenti per pytest]
#   ./scripts/check.sh                      # tutti i test (-q)
#   ./scripts/check.sh -q tests/test_smoke.py
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

PY=""
FOUND=""
for candidate in "$ROOT/.venv/bin/python" python3 python; do
  if ! command -v "$candidate" >/dev/null 2>&1; then
    continue
  fi
  version="$("$candidate" -c 'import sys; print("%d.%d.%d" % sys.version_info[:3])' 2>/dev/null || true)"
  [ -n "$version" ] || continue
  FOUND="${FOUND}${candidate}=${version} "
  if "$candidate" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)'; then
    PY="$candidate"
    break
  fi
done

if [ -z "$PY" ]; then
  echo "ERRORE: serve Python 3.11 o superiore (trovato: ${FOUND:-nessuno})." >&2
  echo "Vedi docs/materiali/faq.md, voce 'Python non trovato o versione troppo vecchia'." >&2
  exit 1
fi
echo "OK: Python $("$PY" -c 'import sys; print("%d.%d.%d" % sys.version_info[:3])') ($PY)"

if "$PY" -c 'import pytest' >/dev/null 2>&1; then
  echo "Esecuzione dei test con pytest..."
  exec "$PY" -m pytest "${@:--q}"
else
  echo "ATTENZIONE: pytest non è installato (pip install -r requirements-dev.txt)." >&2
  echo "Uso il runner di riserva scripts/mini_pytest.py (solo standard library)." >&2
  exec "$PY" "$ROOT/scripts/mini_pytest.py" "$@"
fi
