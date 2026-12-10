# 00 – Setup e prerequisiti

⏱️ Da completare **prima** del workshop (circa 10 minuti).
Contesto: TI Sparkle usa **GitHub Enterprise Cloud con data residency** (GHE.com, regione EU), in produzione dal 3 dicembre 2026.

**Legenda disponibilità** (usata in tutti i lab):
`GitHub.com ✅` = disponibile su github.com · `GHE.com ✅ (GA)` = disponibile con data residency ·
`non documentato – verificare` = la documentazione non lo conferma.
Regola generale: con data residency su GHE.com funzionano tutte le funzionalità Copilot **GA**. Le funzionalità in **preview** potrebbero arrivare solo al GA
([fonte](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)).
Copilot **non** è disponibile su GitHub Enterprise Server
([annuncio](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)).

Il repository del workshop è [`congiuluc/sparkle-copilot-intermediate-workshop`](https://github.com/congiuluc/sparkle-copilot-intermediate-workshop). Segnaposto usati nel materiale: `SUBDOMAIN` = sottodominio della vostra enterprise su GHE.com; `OWNER/REPO` = organizzazione e nome della **vostra copia** del repository su GHE.com.

---

## 1. Checklist prerequisiti

| # | Controllo | Come verificare | Riferimento |
|---|---|---|---|
| 1 | **VS Code** ultima versione (harness Copilot predefinito da 1.143) | `Help > About` | [VS Code – Agents overview](https://code.visualstudio.com/docs/agents/overview) |
| 2 | Estensione **GitHub Copilot Chat** installata e aggiornata | Vista Extensions | [VS Code – Copilot](https://code.visualstudio.com/docs/agents/overview) |
| 3 | **Python 3.11+** per il server MCP condiviso; per l'app installate l'SDK del [percorso scelto](../materiali/prerequisiti.md) | `python --version` | <https://docs.python.org/3/> |
| 4 | **git** | `git --version` | <https://git-scm.com/doc> |
| 5 | Accesso a **GHE.com** (`https://SUBDOMAIN.ghe.com`) dal PC che userete | aprire l'URL nel browser | [Autenticarsi a GHE.com](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom) |
| 6 | **Licenza Copilot** assegnata (Business o Enterprise) | dopo il login, l'icona Copilot in VS Code non segnala errori di licenza; in caso di dubbi chiedere all'amministratore | [Billing](https://docs.github.com/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing) |
| 7 | Policy **"MCP servers in Copilot"** abilitata (serve per il Lab 2) | chiedere all'amministratore dell'enterprise o dell'organizzazione | [Allowlist MCP enterprise](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist) |
| 8 | **Modelli** disponibili (eventuale policy *Restrict Copilot to data residency compliant models*) | aprire il model picker in Copilot Chat | [Supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models) |
| 9 | (Facoltativo, demo finale e Lab 06) **Copilot CLI**, Node 22+ | `copilot --version` | [Installare Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli) |

> 🖥️ **Macchina ponte (jump host).** Alcuni sviluppatori raggiungono GHE.com solo da una macchina ponte. Avete due possibilità:
> 1. **Lavorare direttamente sulla macchina ponte.** Verificate **in anticipo** che lì ci siano VS Code, Python e git, che si possa installare l'estensione Copilot e che, per il Lab 2, si possano avviare processi locali (`python`).
> 2. **Usare il devcontainer** ([.devcontainer/devcontainer.json](../../.devcontainer/devcontainer.json)) con GitHub Codespaces, se abilitato, oppure in locale (vedi il [piano B](#piano-b--devcontainer-e-github-codespaces)).
>
> Altri casi in [FAQ](../materiali/faq.md#lavoro-da-una-macchina-ponte-jump-host).

---

## 2. Login a GHE.com da VS Code

`GitHub.com ✅ · GHE.com ✅ (GA)` – [Autenticarsi a GHE.com](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)

**Opzione A – finestra di accesso:** nella finestra di accesso di Copilot scegliere **"Continue with GHE.com"** e indicare il vostro sottodominio.

**Opzione B – impostazioni** (`settings.json` utente):

```json
{
  "github-enterprise.uri": "https://SUBDOMAIN.ghe.com",
  "github.copilot.advanced": { "authProvider": "github-enterprise" }
}
```

Sostituire `SUBDOMAIN` con il sottodominio enterprise di Sparkle. Trovate lo stesso esempio, commentato, in [.vscode/settings.json](../../.vscode/settings.json).

Altri client (stessa fonte):
- **JetBrains** (plugin ≥ 1.4.11): impostazione *Authentication Provider* = `SUBDOMAIN.ghe.com`.
- **Copilot CLI**: `copilot login --host https://SUBDOMAIN.ghe.com`. In alternativa usate le variabili `COPILOT_GH_HOST` / `GH_HOST`.

---

## 3. Preparare il repository

1. **Consigliato:** dalla pagina del repository del workshop premete **Use this template** → *Create a new repository* e create la **vostra copia** nella vostra organizzazione su GHE.com, con visibilità private o internal ([doc](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template); GitHub.com ✓ · GHE.com: non documentato nelle fonti del workshop, da verificare). In alternativa clonate il repository del workshop e lavorate su un branch personale.
2. Clonate e verificate:

```bash
git clone https://github.com/congiuluc/sparkle-copilot-intermediate-workshop.git
cd sparkle-copilot-intermediate-workshop
```

Se lavorate sulla vostra copia su GHE.com, clonate invece `https://SUBDOMAIN.ghe.com/OWNER/REPO.git`.

Il codice di ogni linguaggio sta nella sua cartella in `src/` (`src/python`, `src/csharp`, `src/java`). Scegliete il linguaggio dell'app: il sito mantiene la scelta anche cambiando pagina.

=== "Python"

    ```bash
    python -m venv .venv
    # Windows: .venv\Scripts\activate   ·   Linux/macOS: source .venv/bin/activate
    python -m pip install -r src/python/requirements-dev.txt
    cd src/python
    python -m pytest -q
    python -m capacity_orders quote PMO MRS --gbps 5 --term 12
    ```

=== "C#"

    ```bash
    dotnet --list-sdks
    dotnet test src/csharp/Tests
    dotnet run --project src/csharp/CapacityOrders -- quote PMO MRS 5 12
    ```

=== "Java"

    ```bash
    mvn -version
    mvn -f src/java/pom.xml test
    mvn -f src/java/pom.xml -q compile exec:java "-Dexec.args=quote PMO MRS 5 12"
    ```

Risultato atteso per tutti i percorsi: **test verdi**, canone di **600 EUR/mese**, totale di **7.200 EUR** per 12 mesi.

Aprite la radice del repository in VS Code (non la sottocartella del linguaggio). Nella vista Chat indicate il linguaggio scelto e chiedete: `Descrivi in 3 righe cosa fa questo progetto`.

---

## 4. Troubleshooting

| Sintomo | Possibile causa | Cosa fare |
|---|---|---|
| Il login porta a github.com invece che a GHE.com | `authProvider` non impostato | Usare "Continue with GHE.com" o le impostazioni dell'opzione B ([doc](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)) |
| Timeout / errori di rete | Proxy aziendale o rete che non raggiunge GHE.com | Verificare con il team di rete; usare la macchina ponte autorizzata; impostazioni proxy di VS Code: [Network connections in VS Code](https://code.visualstudio.com/docs/setup/network) |
| "No license" / Copilot disabilitato | Licenza non assegnata o policy | Contattare l'amministratore dell'organizzazione |
| Model picker con pochi modelli | Policy sui modelli o *Restrict Copilot to data residency compliant models* attiva | È normale: usare un modello disponibile o **Auto** ([Auto model selection](https://docs.github.com/copilot/concepts/models/auto-model-selection)) |
| Server MCP non si avviano (Lab 2) | Policy "MCP servers in Copilot" disabilitata o server non in allowlist | Segnalarlo al facilitatore: il Lab 2 si segue in demo ([doc](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)) |
| `python` non trovato / versione < 3.11 | Python non installato o non nel `PATH` | Vedere la [FAQ](../materiali/faq.md#python-non-trovato-o-versione-troppo-vecchia) |
| `pip install` bloccato | Nessun accesso a PyPI | Usare un mirror interno, se c'è. In alternativa lanciare `./scripts/check.sh`, che senza pytest usa il runner di riserva ([FAQ](../materiali/faq.md#pip-install-bloccato--niente-pytest)) |

Altri problemi: [FAQ](../materiali/faq.md).

### Piano B – devcontainer e GitHub Codespaces

Il [devcontainer](../../.devcontainer/devcontainer.json) include Python 3.12, .NET 10, JDK 17 e Maven. Eseguite solo i comandi della scheda scelta.

- **GitHub Codespaces**, solo se abilitato sulla vostra enterprise GHE.com:
  `GitHub.com ✅ · GHE.com: non documentato – verificare` con l'amministratore ([Codespaces docs](https://docs.github.com/en/codespaces)).
- **Dev Containers in VS Code**, in locale: [Developing inside a Container](https://code.visualstudio.com/docs/devcontainers/containers).

Nel container il login a GHE.com si fa come al [punto 2](#2-login-a-ghecom-da-vs-code).

---

[Indice dei lab](README.md) · Successivo: [Lab 1 – Personalizzazione →](01-personalizzazione.md)
