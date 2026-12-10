# Workshop GitHub Copilot Intermediate

[![CI](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue)
![Lingua](https://img.shields.io/badge/lingua-italiano-green)

> Su **GHE.com** sostituite `github.com/OWNER/REPO` nel badge con `SUBDOMAIN.ghe.com/OWNER/REPO` (vedi [GHE.com](#ghecom-github-enterprise-cloud-con-data-residency)).

Questo repository contiene il materiale per i partecipanti al workshop **"GitHub Copilot Intermediate"**:

- **Cliente:** TI Sparkle
- **Quando:** giovedì 10 dicembre 2026, 15:00–18:00 CET, online su Microsoft Teams
- **Facilitatore:** Luca Congiu (Microsoft)

Nei laboratori lavorerete su `sparkle-capacity-orders`, una piccola app Python per gli **ordini di capacità internazionale** di un carrier wholesale: PoP, rotte, prezzi, sconti e workflow degli ordini.
Personalizzerete GitHub Copilot con istruzioni, custom agent e skill, lo collegherete a server MCP, gli farete scrivere documentazione e test e proverete la code review.

> ⚠️ **Codice didattico.** Mancano volutamente documentazione e test, e le convenzioni sono incoerenti. Qualche comportamento **non rispetta** le regole di business: lo scoprirete nel Lab 4.
> Non usatelo come riferimento per la produzione e **non correggete** questi difetti prima del lab.

---

## Agenda (CET)

| Ora | Durata | Sessione | Materiale |
|---|---|---|---|
| 15:00 | 15' | Introduzione: GitHub Copilot oggi | [slide](docs/slide.md) |
| 15:15 | 20' | Modelli: scelta, capacità e consumi | [slide](docs/slide.md) · [cheat sheet](docs/materiali/cheat-sheet.md#billing-in-5-punti) |
| 15:35 | 40' | **Lab 1 – Personalizzazione** | [01-personalizzazione.md](docs/labs/01-personalizzazione.md) |
| 16:15 | 10' | Pausa | – |
| 16:25 | 30' | **Lab 2 – MCP** | [02-mcp.md](docs/labs/02-mcp.md) |
| 16:55 | 20' | **Lab 3 – Documentazione** | [03-documentazione.md](docs/labs/03-documentazione.md) |
| 17:15 | 25' | **Lab 4 – Test** | [04-test.md](docs/labs/04-test.md) |
| 17:40 | 10' | Demo: Copilot CLI, cloud agent, code review | [05-bonus-cli-cloud-agent-review.md](docs/labs/05-bonus-cli-cloud-agent-review.md) |
| 17:50 | 10' | Domande e prossimi passi | [FAQ](docs/materiali/faq.md) · [risorse](docs/materiali/risorse.md) |

Bonus da fare in autonomia (circa 15'): [Lab 06 – Code review locale](docs/labs/06-code-review-locale.md).

---

## Quick start in 5 passi

1. **Prerequisiti:** VS Code aggiornato con l'estensione GitHub Copilot Chat, Python 3.11 o superiore, git e accesso a GHE.com. Trovate tutto in [prerequisiti](docs/materiali/prerequisiti.md) e [00-setup](docs/labs/00-setup.md).
2. **Copia personale:** premete **Use this template** → *Create a new repository* nella vostra organizzazione (vedi [sotto](#come-usare-questo-repository)).
3. **Clone e ambiente:**

   ```bash
   git clone https://SUBDOMAIN.ghe.com/OWNER/REPO.git
   cd REPO
   python -m venv .venv
   # Windows: .venv\Scripts\activate   ·   Linux/macOS: source .venv/bin/activate
   pip install -r requirements-dev.txt
   ```

4. **Verifica:** `./scripts/check.sh` (Linux/macOS) oppure `./scripts/check.ps1` (Windows PowerShell). In alternativa usate `python -m pytest -q`. **Tutti i test devono passare.**
5. **Copilot:** aprite la cartella in VS Code, fate il login a GHE.com ([guida](docs/labs/00-setup.md#2-login-a-ghecom-da-vs-code)), aprite la Chat e scrivete `Descrivi in 3 righe cosa fa questo repository`.

Comandi dell'app:

```bash
python -m capacity_orders pops                               # elenco PoP
python -m capacity_orders quote PMO NYC --gbps 20 --term 36  # preventivo
python -m capacity_orders demo                               # crea ordini di esempio
python -m capacity_orders serve --port 8080                  # API HTTP
```

---

## Laboratori

| # | Lab | Durata | Cosa farete | Guida |
|---|---|---|---|---|
| 00 | Setup e prerequisiti | prima del workshop | Login a GHE.com, ambiente Python, test | [00-setup.md](docs/labs/00-setup.md) |
| 1 | Personalizzare Copilot | 40' | `copilot-instructions.md`, istruzioni per percorso, `AGENTS.md`, custom agent, skill | [01-personalizzazione.md](docs/labs/01-personalizzazione.md) |
| 2 | Integrazioni: MCP | 30' | GitHub MCP server su GHE.com e server MCP locale in Python | [02-mcp.md](docs/labs/02-mcp.md) |
| 3 | Documentazione | 20' | Codice legacy, docstring, README, diagramma Mermaid, ADR | [03-documentazione.md](docs/labs/03-documentazione.md) |
| 4 | Test | 25' | Test di comportamento e analisi dei fallimenti | [04-test.md](docs/labs/04-test.md) |
| 05 | Demo: CLI, cloud agent, code review | 10' | Copilot CLI, cloud agent, review su PR | [05-bonus-cli-cloud-agent-review.md](docs/labs/05-bonus-cli-cloud-agent-review.md) |
| 06 | Bonus: code review locale | ~15' | Review in IDE e con `/review` nella CLI, `REVIEW.md` | [06-code-review-locale.md](docs/labs/06-code-review-locale.md) |

Indice dei lab: [docs/labs/README.md](docs/labs/README.md).

## Materiali

| Materiale | Descrizione |
|---|---|
| [Prerequisiti](docs/materiali/prerequisiti.md) | Setup da fare prima del workshop (10 minuti) |
| [Cheat sheet](docs/materiali/cheat-sheet.md) | File di personalizzazione, comandi, MCP, billing, permessi |
| [Glossario](docs/materiali/glossario.md) | Harness, custom agent, skill, hook, MCP, AI credits e altri termini |
| [FAQ](docs/materiali/faq.md) | Problemi comuni: GHE.com, policy MCP, macchina ponte, Python, test che falliscono |
| [Risorse](docs/materiali/risorse.md) | Link alla documentazione ufficiale |
| [Fonti verificate](docs/materiali/fonti-verificate.md) | Fatti di prodotto usati nel workshop, verificati il 9/12/2026 |
| [Slide](docs/slide.md) | Indice delle 38 slide del deck |
| [ADR](docs/adr/0001-in-memory-repository.md) | Architecture Decision Records dell'app |

---

## Come usare questo repository

**Consigliato: "Use this template".** Ognuno lavora su una **copia personale** e può fare commit, push, aprire issue e PR e assegnare lavoro al cloud agent senza disturbare gli altri.

1. In alto nella pagina del repository premete **Use this template** → **Create a new repository**.
2. Come owner scegliete la vostra organizzazione su GHE.com e come visibilità **private** o **internal**.
3. Clonate la vostra copia (passo 3 del [quick start](#quick-start-in-5-passi)).

Documentazione: [Creating a repository from a template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template). Disponibilità: GitHub.com ✓ · GHE.com: non documentato nelle fonti del workshop, da verificare con l'amministratore.

**In alternativa: clone.** Clonate direttamente questo repository (`git clone https://SUBDOMAIN.ghe.com/OWNER/REPO.git`) e lavorate su un branch personale (`git switch -c lab/<vostro-nome>`). Per il Lab 2 (issue) e la demo del cloud agent serve un repository su cui abbiate permesso di scrittura.

**Cosa c'è e cosa creerete voi.** La cartella `.github/` contiene solo CI e template, cioè **nessuna personalizzazione di Copilot**. I file `copilot-instructions.md`, le istruzioni, gli agent, le skill e `.mcp.json` li creerete durante i lab. Dettagli in [.github/CONTENUTO.md](.github/CONTENUTO.md).

**CI.** Il workflow [ci.yml](.github/workflows/ci.yml) esegue di default solo i test già presenti (`tests/test_smoke.py`, `tests/test_mcp_server.py`). I test che aggiungerete nel Lab 4 possono **fallire di proposito** finché non correggete il codice. Per includerli, lanciate il workflow a mano con l'opzione *tutti i test*.

**Senza accesso a PyPI** (per esempio dalla macchina ponte) `scripts/check.sh` usa un runner di riserva che si basa solo sulla standard library. Dettagli nella [FAQ](docs/materiali/faq.md#pip-install-bloccato--niente-pytest).

**Sito GitHub Pages.** Prerequisiti, lab e materiali di `docs/` sono pubblicati come sito (MkDocs Material, tema chiaro/scuro e ricerca) dal workflow [pages.yml](.github/workflows/pages.yml) a ogni push su `main`.
Prima esecuzione: *Settings → Pages → Source = GitHub Actions*. Anteprima locale:

```bash
pip install -r requirements-docs.txt
mkdocs serve        # http://127.0.0.1:8000
```

### Struttura

```
.devcontainer/     devcontainer (piano B: Codespaces o Dev Containers)
.github/           CI, Pages, template di issue e PR, Dependabot (nessuna personalizzazione Copilot)
.vscode/           estensioni consigliate, impostazioni d'esempio per GHE.com (commentate)
capacity_orders/   applicazione (modelli, pricing, ordini, repository, API HTTP, CLI, legacy_billing)
data/              rete di esempio (PoP, rotte, clienti)
docs/              sito GitHub Pages (index.md, stylesheets/, assets/)
docs/adr/          Architecture Decision Records
docs/labs/         guide dei laboratori 00–06
docs/materiali/    prerequisiti, cheat sheet, glossario, FAQ, risorse, fonti verificate
docs/slide.md      indice delle slide
scripts/           check (Python + test), runner di riserva, verifica link, pubblicazione
tests/             test (pytest)
tools/             server MCP di esempio per il Lab 2
```

---

## GHE.com (GitHub Enterprise Cloud con data residency)

TI Sparkle usa **GHE.com con data residency UE**. Ovunque trovate `SUBDOMAIN`, sostituitelo con il sottodominio della vostra enterprise e `OWNER/REPO` con organizzazione e nome del repository.

| Cosa | GitHub.com | GHE.com | Fonte |
|---|---|---|---|
| URL del repository | `https://github.com/OWNER/REPO` | `https://SUBDOMAIN.ghe.com/OWNER/REPO` | – |
| Login VS Code | predefinito | "Continue with GHE.com" oppure `github-enterprise.uri` + `github.copilot.advanced.authProvider` (esempio commentato in [.vscode/settings.json](.vscode/settings.json)) | [Authenticate to GHE.com](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom) |
| Login Copilot CLI | `copilot login` | `copilot login --host https://SUBDOMAIN.ghe.com` (oppure `COPILOT_GH_HOST` / `GH_HOST`) | [Authenticate to GHE.com](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom) |
| GitHub MCP server remoto | `https://api.githubcopilot.com/mcp/` | `https://copilot-api.SUBDOMAIN.ghe.com/mcp` | [github-mcp-server](https://github.com/github/github-mcp-server) |
| Badge CI | `https://github.com/OWNER/REPO/...` | `https://SUBDOMAIN.ghe.com/OWNER/REPO/...` | – |

Con data residency funzionano su GHE.com tutte le funzionalità Copilot **GA**. Le funzionalità in **preview** potrebbero arrivare solo al GA ([fonte](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency) · [annuncio 13/04/2026](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)).
In ogni lab trovate per ogni funzionalità la disponibilità su GitHub.com e GHE.com.

---

## Licenza

[MIT](LICENSE). Copyright (c) 2026 Workshop GitHub Copilot Intermediate contributors.

> 📝 **Nota:** verificare la licenza con il proprietario del repository prima della pubblicazione.

## Contribuire, sicurezza, condotta

- Errori nei lab o proposte di miglioramento: [CONTRIBUTING.md](CONTRIBUTING.md)
- Segnalazioni di sicurezza: [SECURITY.md](SECURITY.md)
- Codice di condotta: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Contatti

- **Facilitatore:** Luca Congiu, Microsoft
- **Domande durante e dopo il workshop:** aprite un'issue con il modello **Domanda**. Per i problemi nei lab usate il modello **Problema in un lab** ([template](.github/ISSUE_TEMPLATE/)).
