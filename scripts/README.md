# Script

| Script | A cosa serve |
|---|---|
| [check.sh](check.sh) / [check.ps1](check.ps1) | Verificano Python ≥ 3.11 ed eseguono i test di `src/python` con pytest. Se pytest manca usano il runner di riserva |
| [mini_pytest.py](mini_pytest.py) | Runner di test di riserva, solo standard library (sottoinsieme di pytest usato nei lab) |
| [check_links.py](check_links.py) | Controlla link relativi e ancore nei file Markdown (usato anche in CI) |
| [mkdocs_hooks.py](mkdocs_hooks.py) | Hook MkDocs del sito GitHub Pages: trasforma i link a file fuori da `docs/` in URL del repository |
| [publish.sh](publish.sh) / [publish.ps1](publish.ps1) | Pubblicano il repository con GitHub CLI: git init, commit iniziale su `main`, `gh repo create`, push e, se richiesto, template |

## Verifica locale

```bash
./scripts/check.sh                  # Linux/macOS (argomenti passati a pytest da src/python, default -q)
python scripts/check_links.py
```

```powershell
.\scripts\check.ps1                 # Windows PowerShell
```

## Pubblicazione (per chi gestisce il repository)

Prerequisiti: [GitHub CLI](https://cli.github.com/) autenticata sull'host (`gh auth status --hostname HOST`) e identità git configurata.

```bash
# GitHub.com, privato, marcato come template
scripts/publish.sh --repo OWNER/REPO --template

# GHE.com con data residency (GH_HOST oppure --host)
GH_HOST=SUBDOMAIN.ghe.com scripts/publish.sh --repo OWNER/REPO --visibility internal --template

# Anteprima dei comandi, senza eseguirli
scripts/publish.sh --repo OWNER/REPO --host SUBDOMAIN.ghe.com --template --dry-run
```

```powershell
.\scripts\publish.ps1 -Repo OWNER/REPO -GhHost SUBDOMAIN.ghe.com -Visibility internal -Template
```

### Windows: script is not digitally signed

With the `RemoteSigned` execution policy, Windows can block an unsigned script
downloaded from the internet. After reviewing and trusting the script, unblock
only that file (run from the workshop root):

```powershell
Unblock-File -LiteralPath .\scripts\publish.ps1
```

Then rerun the publishing command. If already inside `scripts`, use
`.\publish.ps1` instead. This does not change the execution policy.
If an organization policy requires signed scripts (`AllSigned`), use an approved
signed copy or contact your administrator; unblocking does not satisfy that policy.

Gli script equivalgono a `GH_HOST=SUBDOMAIN.ghe.com gh repo create OWNER/REPO --private --source=. --push`, seguito da `gh repo edit OWNER/REPO --template` se richiesto.
Prima di pubblicare controllano che nel repository non ci siano file riservati ai facilitatori.

Altre opzioni: `--visibility private|internal|public` (default `private`), `--local-only` (solo git init e commit), `--with-solutions DIR` (le istruzioni sono nel pacchetto del facilitatore).
Tutte le opzioni: `scripts/publish.sh --help` oppure `Get-Help .\scripts\publish.ps1 -Detailed`.

Disponibilità di "template repository" su GHE.com: non documentata nelle fonti del workshop, da verificare con l'amministratore ([doc](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)).
