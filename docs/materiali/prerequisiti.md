# GitHub Copilot Intermediate · Prerequisiti 🚀

Ciao! Ci vediamo **giovedì 10 dicembre 2026, 15:00–18:00 (CET)** su **Microsoft Teams** con Luca Congiu (Microsoft).
Il workshop è **pratico**: per sfruttarlo al meglio dedicate **10 minuti** al setup **entro mercoledì sera**.

> 🖥️ **Raggiungete GHE.com solo da una macchina ponte (jump host)?** Fate tutto il setup **su quella macchina** e verificate di poter installare estensioni di VS Code e avviare `python`.
> In alternativa usate il devcontainer (vedi [00-setup – Piano B](../labs/00-setup.md#piano-b--devcontainer-e-github-codespaces) e la [FAQ](faq.md#lavoro-da-una-macchina-ponte-jump-host)).

## 1. Installate (5')

| Cosa | Verifica | Link |
|---|---|---|
| VS Code (ultima versione) | `Help > About` | <https://code.visualstudio.com/docs/agents/overview> |
| Estensione **GitHub Copilot Chat** | vista Extensions | <https://code.visualstudio.com/docs/agents/overview> |
| Python 3.11 o superiore | `python --version` | <https://docs.python.org/3/> |
| git | `git --version` | <https://git-scm.com/doc> |
| *(facoltativo)* Copilot CLI, Node 22+ | `copilot --version` | <https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli> |

Disponibilità: Copilot in VS Code e Copilot CLI `GitHub.com ✅ · GHE.com ✅ (GA)` ([annuncio data residency](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)).

## 2. Accedete a GHE.com da VS Code (3')

Guida ufficiale: <https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom>

1. Aprite VS Code → icona Copilot → accesso.
2. Scegliete **"Continue with GHE.com"** e indicate il sottodominio di Sparkle (`SUBDOMAIN.ghe.com`).
3. In alternativa aggiungete al `settings.json` **utente** (trovate un esempio commentato anche in [.vscode/settings.json](../../.vscode/settings.json)):

   ```json
   {
     "github-enterprise.uri": "https://SUBDOMAIN.ghe.com",
     "github.copilot.advanced": { "authProvider": "github-enterprise" }
   }
   ```

4. Aprite la Chat e scrivete `Ciao, quale modello stai usando?`. Se risponde, siete pronti.

*(Copilot CLI, facoltativo: `copilot login --host https://SUBDOMAIN.ghe.com`)*

## 3. Il vostro repository e il test finale (2')

1. Dalla pagina del repository del workshop premete **Use this template** → *Create a new repository* e create la **vostra copia** (`OWNER/REPO`) nella vostra organizzazione ([doc](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template); GitHub.com ✓ · GHE.com: non documentato nelle fonti del workshop). In alternativa clonate direttamente il repository del workshop.
2. Poi:

```bash
git clone https://SUBDOMAIN.ghe.com/OWNER/REPO.git
cd REPO
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   Linux/macOS: source .venv/bin/activate
pip install -r requirements-dev.txt
./scripts/check.sh        # Windows: .\scripts\check.ps1   (oppure: python -m pytest -q)
```

✅ Atteso: Python ≥ 3.11 rilevato e **tutti i test passano**.

## Qualcosa non va?

- Il login finisce su github.com invece che su GHE.com → usate l'opzione "Continue with GHE.com" o le impostazioni del punto 2.3.
- Errori di rete/proxy → verificate con il vostro team IT o usate la macchina ponte autorizzata.
- Copilot dice che non avete una licenza → contattate l'amministratore GitHub della vostra organizzazione.
- `pip install` bloccato → usate il mirror PyPI interno, se presente. In alternativa `./scripts/check.sh` esegue i test anche senza pytest ([FAQ](faq.md#pip-install-bloccato--niente-pytest)).
- Altro → [FAQ](faq.md).

Se il problema resta, scriveteci **prima** del workshop indicando sistema operativo e messaggio d'errore. Potete anche aprire un'issue con il modello **Problema in un lab**. A giovedì! 👋
