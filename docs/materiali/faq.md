# FAQ – problemi comuni

Non trovate la risposta? Aprite un'issue con il modello **Domanda** o **Problema in un lab** ([CONTRIBUTING](../../CONTRIBUTING.md)).

- [Accesso a GHE.com](#accesso-a-ghecom)
- [La policy MCP è disattivata](#la-policy-mcp-è-disattivata)
- [Lavoro da una macchina ponte (jump host)](#lavoro-da-una-macchina-ponte-jump-host)
- [Python non trovato o versione troppo vecchia](#python-non-trovato-o-versione-troppo-vecchia)
- [`pip install` bloccato / niente pytest](#pip-install-bloccato--niente-pytest)
- [I test falliscono: è un errore?](#i-test-falliscono-è-un-errore)
- [Altre domande](#altre-domande)

---

### Accesso a GHE.com

`GitHub.com ✅ · GHE.com ✅ (GA)` – [Authenticate to GHE.com](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)

- **Il login in VS Code finisce su github.com.** Nella finestra di accesso scegliete **"Continue with GHE.com"**, oppure impostate nel `settings.json` utente `"github-enterprise.uri": "https://SUBDOMAIN.ghe.com"` e `"github.copilot.advanced": { "authProvider": "github-enterprise" }`. Trovate un esempio commentato in [.vscode/settings.json](../../.vscode/settings.json).
- **JetBrains** (plugin ≥ 1.4.11): *Authentication Provider* = `SUBDOMAIN.ghe.com`.
- **Copilot CLI:** `copilot login --host https://SUBDOMAIN.ghe.com` (oppure `COPILOT_GH_HOST` / `GH_HOST`).
- **Timeout o errori di rete:** spesso dipendono dal proxy aziendale. Verificate con il team di rete e leggete [Network connections in VS Code](https://code.visualstudio.com/docs/setup/network).
- **"No license":** la licenza Copilot (Business/Enterprise) va assegnata dall'amministratore dell'organizzazione ([billing](https://docs.github.com/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing)).
- **Pochi modelli nel model picker:** probabilmente è attiva la policy *Restrict Copilot to data residency compliant models*. È normale: usate **Auto** o un modello disponibile ([supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models)).
- **Copilot su GitHub Enterprise Server?** Non è disponibile ([annuncio](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)).

### La policy MCP è disattivata

`GitHub.com ✅ · GHE.com ✅ (GA)` per la policy – [Configure enterprise allowlist](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)

- Se la policy enterprise **"MCP servers in Copilot"** è disattivata, **nessun** server MCP funziona, nemmeno quello locale del Lab 2.
- Anche un server non presente nell'allowlist (`allowedMcpServers`) o presente nella denylist (`deniedMcpServers` in `managed-settings.json`) non parte.
- Cosa fare durante il workshop: seguite il [Lab 2](../labs/02-mcp.md) in demo sullo schermo del facilitatore. Il passo C si può fare lo stesso, perché i test `python -m pytest src/python/tests/test_mcp_server.py -q` girano **senza** Copilot.
- Dopo il workshop chiedete all'amministratore di abilitare la policy e, se serve, di aggiungere `sparkle-network` e il GitHub MCP server all'allowlist.

### Lavoro da una macchina ponte (jump host)

Alcuni sviluppatori raggiungono GHE.com solo da una **macchina ponte**. Avete due strade:

1. **Lavorare dalla macchina ponte**, la soluzione più semplice. Fate lì tutto il [setup](../labs/00-setup.md) e controllate che ci siano:
   - VS Code con l'estensione GitHub Copilot Chat;
   - git e gli strumenti del [linguaggio scelto](prerequisiti.md);
   - la possibilità di avviare processi locali (`python`), necessaria per il server MCP del Lab 2;
   - se possibile, l'accesso a PyPI o a un mirror interno; altrimenti leggete [la voce su pip](#pip-install-bloccato--niente-pytest).
2. **Usare il devcontainer** ([.devcontainer/devcontainer.json](../../.devcontainer/devcontainer.json)):
   - con **GitHub Codespaces**: `GitHub.com ✅ · GHE.com: non documentato – verificare` con l'amministratore ([Codespaces](https://docs.github.com/en/codespaces));
   - in locale con Dev Containers ([doc](https://code.visualstudio.com/docs/devcontainers/containers)), se la macchina locale raggiunge GHE.com.

Verificate **prima del workshop** quale delle due funziona per voi. Se nessuna funziona, seguite i lab in demo e rifateli dopo.

### Python non trovato o versione troppo vecchia

- `python --version` deve mostrare **3.11 o superiore**. Su Linux/macOS provate `python3`; su Windows `py -3`.
- `./scripts/check.sh` (oppure `.\scripts\check.ps1`) cerca automaticamente `python3`, `python` (e su Windows `py -3`) e controlla la versione.
- Se Python non è installabile sul vostro PC, usate la macchina ponte o il devcontainer ([voce precedente](#lavoro-da-una-macchina-ponte-jump-host)).
- Su Windows, se `.\scripts\check.ps1` è bloccato dalla execution policy, eseguite direttamente `python -m pytest -q` dalla cartella `src/python`.
- Documentazione Python: <https://docs.python.org/3/>.

### `pip install` bloccato / niente pytest

- Usate il mirror PyPI interno, se c'è.
- Senza pytest, `./scripts/check.sh` e `.\scripts\check.ps1` usano [scripts/mini_pytest.py](../../scripts/mini_pytest.py) per i test in `src/python/tests`. È un runner **di riserva**, scritto solo con la standard library, che supporta il sottoinsieme di pytest usato nei lab: funzioni `test_*`, fixture semplici, `pytest.mark.parametrize`, `pytest.raises` e `pytest.approx`.
- Il runner di riserva non sostituisce pytest: appena possibile installate `src/python/requirements-dev.txt`.

### I test falliscono: è un errore?

Dipende da **quali** test:

- **Gli smoke test del progetto scelto e i test del server MCP** devono passare su un repository appena creato. Se falliscono, verificate l'SDK e le dipendenze indicati nel [Setup](../labs/00-setup.md).
- **Nel Lab 4** i test che **scrivete voi** possono **fallire di proposito**: servono a trovare comportamenti che non rispettano le regole di business. Non correggete i test per farli passare: capite se sbaglia il test o il codice ([Lab 4, passo D](../labs/04-test.md#passo-d--investigare-i-fallimenti-5)).
- **Nel Lab 06** la modifica al file di pricing può far fallire alcuni test. È previsto: ripristinate il file alla fine ([Lab 06, passo F](../labs/06-code-review-locale.md#passo-f--pulizia-1)).
- **In CI** il workflow esegue di default solo i test già presenti, quindi resta verde anche con i vostri test del Lab 4. Per eseguire tutti i test, avviatelo a mano con l'opzione *tutti i test*.

### Altre domande

- **Posso usare i prompt file?** Funzionano solo nel Local harness, che è deprecato: convertiteli in skill ([prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files)).
- **Copilot non usa le mie istruzioni.** Controllate percorso e nome del file (`.github/copilot-instructions.md`) e verificate che il file compaia tra i riferimenti della risposta ([custom instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions)).
- **Quanto costa?** Leggete il [billing nel cheat sheet](cheat-sheet.md#billing-in-5-punti). Per la review locale in IDE il costo è non documentato ([Lab 06](../labs/06-code-review-locale.md)).
