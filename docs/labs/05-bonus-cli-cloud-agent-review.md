# 05 – E altro: Copilot CLI, cloud agent e code review (demo, 10')

⏱️ 17:40 – 17:50 · Demo del facilitatore, da riprovare in autonomia dopo il workshop.

`GitHub.com ✅ · GHE.com ✅ (GA)` per Copilot CLI, cloud agent e code review
([annuncio data residency 13/04/2026](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/) · [data residency](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)).

---

## 1. GitHub Copilot CLI

`GitHub.com ✅ · GHE.com ✅ (GA dal 25/02/2026)` – [Installazione](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli) · [Command reference](https://docs.github.com/en/copilot/reference/cli-command-reference)

**Installazione** (scegliete uno dei tre comandi):

```bash
npm install -g @github/copilot        # richiede Node 22+
winget install GitHub.Copilot          # Windows
brew install --cask copilot-cli        # macOS
```

**Login su GHE.com** ([fonte](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)):

```bash
copilot login --host https://SUBDOMAIN.ghe.com
# oppure variabili d'ambiente COPILOT_GH_HOST / GH_HOST
```

**Comandi utili nella sessione:**

| Comando | Uso |
|---|---|
| `/model` | scegliere il modello |
| `/agent` | scegliere un custom agent (es. *Revisore Pricing*) |
| `/mcp` | gestire i server MCP (configurazione personale in `~/.copilot/mcp-config.json`) |
| `/skills` | elencare le skill (es. `test-changes`) |
| `/plan` | pianificare prima di modificare |
| `/delegate` | delegare il lavoro al **cloud agent** |
| `/review`, `/diff` | rivedere le modifiche (vedi il [Lab 06](06-code-review-locale.md)) |
| `/usage`, `/context` | consumi e contesto della sessione |
| `/permissions` | permessi dei tool |
| `/resume`, `/init` | riprendere una sessione; inizializzare il repository |

- **Shift+Tab** alterna le modalità *standard* / *plan* / *autopilot*.
- Permessi dei tool: `--allow-tool` / `--deny-tool` (**deny vince**), `--allow-all-tools`.
- Istruzioni personali: `~/.copilot/copilot-instructions.md`.

**Script della demo:**

```bash
cd sparkle-copilot-intermediate-workshop
copilot
> /model
> /agent            # scegliere "Revisore Pricing"
```

=== "Python"

    ```text
    Rivedi src/python/capacity_orders/legacy_billing.py e proponi 3 miglioramenti senza modificare file.
    /delegate Aggiungi type hint a src/python/capacity_orders/repository.py senza cambiare il comportamento né i test.
    ```

=== "C#"

    ```text
    Rivedi src/csharp/CapacityOrders/LegacyBilling.cs e proponi 3 miglioramenti senza modificare file.
    /delegate Rendi espliciti i parametri di Calc2 nei punti di chiamata C# con argomenti denominati. Lascia invariati i test.
    ```

=== "Java"

    ```text
    Rivedi src/java/src/main/java/workshop/LegacyBilling.java e proponi 3 miglioramenti senza modificare file.
    /delegate Dai nomi espliciti ai parametri di calc2 nel progetto Java. Lascia invariati comportamento e test.
    ```

---

## 2. Cloud agent (ex coding agent)

`GitHub.com ✅ · GHE.com ✅ (GA)`. Ambiente "cloud sandbox" su GHE.com: non documentato – verificare.
Fonte: [Personalizzare l'ambiente](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)

- Si chiamava *coding agent* fino ad aprile 2026. Lavora in una cloud sandbox, su GitHub Actions o in un ambiente personalizzato, e apre una pull request.
- Si avvia **assegnando un'issue a Copilot**, con `/delegate` dalla CLI o con il prefisso `&`.
- L'amministratore deve abilitare la policy dedicata **"Copilot in the cloud"** (dal 28/10/2026).
- Usa le custom instructions del repository. Su GitHub.com le istruzioni path-specific valgono solo per cloud agent e code review ([support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support)).
- Usa anche le configurazioni MCP del repository: JSON `mcpServers` nelle impostazioni e secret `COPILOT_MCP_…` ([doc](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)).

**Ambiente di esecuzione: `.github/workflows/copilot-setup-steps.yml`**, da creare voi sul branch di default.
Il job deve chiamarsi **`copilot-setup-steps`**. Chiavi personalizzabili: `steps`, `permissions`, `runs-on`, `services`, `snapshot`, `timeout-minutes` (≤ 59).

```yaml
name: "Copilot Setup Steps"

on:
  workflow_dispatch:
  push:
    paths:
      - .github/workflows/copilot-setup-steps.yml
  pull_request:
    paths:
      - .github/workflows/copilot-setup-steps.yml

jobs:
  copilot-setup-steps:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    permissions:
      contents: read
    steps:
      - name: Checkout
        uses: actions/checkout@v4
```

Sotto `steps`, dopo `Checkout`, aggiungete i passi del vostro percorso con la stessa indentazione:

=== "Python"

    ```yaml
    - uses: actions/setup-python@v5
      with:
        python-version: "3.12"
    - run: pip install -r src/python/requirements-dev.txt
    - run: python -m pytest -q src/python/tests/test_smoke.py
    ```

=== "C#"

    ```yaml
    - uses: actions/setup-dotnet@v4
      with:
        dotnet-version: "10.0.x"
    - run: dotnet test src/csharp/Tests --filter FullyQualifiedName~SmokeTests
    ```

=== "Java"

    ```yaml
    - uses: actions/setup-java@v4
      with:
        distribution: temurin
        java-version: "17"
    - run: mvn -f src/java/pom.xml -Dtest=SmokeTest test
    ```

> Su GHE.com verificate con l'amministratore quali runner (`runs-on`) sono disponibili.

---

## 3. Copilot code review

`GitHub.com ✅ · GHE.com ✅ (GA)` – [Use code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)

- Aggiungete **Copilot** tra i *Reviewers* della pull request, oppure usate `gh pr edit 12 --add-reviewer @copilot`.
- Copilot lascia una review di tipo **"Comment"**, che **non** conta come approvazione.
- Livello di effort: **Lite**, **Balanced** (predefinito) o **Max**.
- La review automatica si attiva con i **repository rulesets**, opzione *Review new pushes*.
- Copilot legge le istruzioni dal **branch head** della PR (custom instructions ed eventuale `excludeAgent: "code-review"`) e anche dal file **`REVIEW.md`**.

Esempio di `REVIEW.md` per questo repository:

```markdown
# Linee guida di review – sparkle-capacity-orders
- Importi monetari: usa il tipo decimale stabilito nel Lab 1; segnala la virgola mobile binaria per denaro.
- Ogni modifica a pricing o workflow deve avere test sui valori di confine.
- Le transizioni di stato devono rispettare la tabella del progetto.
- Messaggi di errore in inglese.
- Segnala modifiche al calcolo di fatturazione legacy: richiedono approvazione di Billing.
```

**Demo:**
1. aprire una PR con le correzioni del Lab 4;
2. aggiungere Copilot come reviewer;
3. leggere i commenti;
4. applicare un suggerimento.

La review **prima del commit**, in IDE e nella CLI, è nel bonus [Lab 06 – Code review locale](06-code-review-locale.md).

---

← [Lab 4 – Test](04-test.md) · [Indice dei lab](README.md) · [Lab 06 – Code review locale (bonus) →](06-code-review-locale.md)
