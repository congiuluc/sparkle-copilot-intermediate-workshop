# Lab 2 – Integrazioni: MCP e connectors (30')

⏱️ 16:25 – 16:55 · Modalità: VS Code, Chat in modalità **Agent** · Prerequisito: policy **"MCP servers in Copilot"** abilitata

Disponibilità:
- **MCP in VS Code:** `GitHub.com ✅` · `GHE.com: non documentato esplicitamente – verificare` (richiede la policy MCP)
- **GitHub MCP server su GHE.com:** `✅ (documentato)`

Fonti: [MCP configuration (VS Code)](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) · [GitHub MCP server](https://github.com/github/github-mcp-server) · [Allowlist MCP enterprise](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist) · [Data residency](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)

**Obiettivo:** collegare Copilot a strumenti esterni via **Model Context Protocol (MCP)**. Userete due server:
- il GitHub MCP server della vostra enterprise GHE.com;
- un piccolo server MCP locale che espone la rete Sparkle (PoP, rotte, prezzi).

> 🚫 Se la policy MCP non è abilitata nella vostra enterprise, nessun server MCP funzionerà: seguite il lab in demo sullo schermo del facilitatore ([FAQ](../materiali/faq.md#la-policy-mcp-è-disattivata)).

---

## Passo A – Concetti (5')

- Un **server MCP** espone dei **tool**, cioè funzioni con input descritto da uno JSON Schema, che l'agent può invocare durante una sessione.
- Ci sono due trasporti: **stdio**, un processo locale avviato dal client, e **http**, un server remoto.
- Dove si configura MCP:

| Dove | File / impostazione | GitHub.com | GHE.com | Fonte |
|---|---|---|---|---|
| VS Code (harness Copilot) – team | `.mcp.json` nella root del workspace, chiave `mcpServers` | ✅ | non documentato – verificare | [MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) |
| VS Code – personale | `~/.copilot/mcp-config.json` | ✅ | non documentato – verificare | [MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) |
| VS Code – **legacy** (Local harness) | `.vscode/mcp.json` con `servers` / `inputs`. Non usatelo per configurazioni nuove | ✅ (legacy) | non documentato – verificare | [MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) |
| Copilot CLI | `~/.copilot/mcp-config.json`, opzione `--additional-mcp-config` | ✅ | ✅ (CLI GA) | [Configure MCP servers](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers) |
| Cloud agent / code review | JSON `mcpServers` nelle impostazioni del repository; secret con prefisso `COPILOT_MCP_`; solo tool | ✅ | ✅ (GA) | [Configure MCP servers](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers) |

Campi di un server in `.mcp.json`: `type` (`stdio` | `http`), `command` / `args`, `env`, `cwd`, `url` / `headers`, `tools`.

> ⚙️ La configurazione guidata di `.mcp.json` potrebbe richiedere l'impostazione sperimentale
> `chat.mcp.workspaceRootConfig.enabled`: verificatelo con la vostra versione di VS Code
> ([MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)).

---

## Passo B – GitHub MCP server su GHE.com (8')

`GitHub.com ✅ (remoto https://api.githubcopilot.com/mcp/) · GHE.com ✅ (remoto https://copilot-api.SUBDOMAIN.ghe.com/mcp)` – [GitHub MCP server](https://github.com/github/github-mcp-server)

1. Nella root del repository create `.mcp.json`:

   ```json
   {
     "mcpServers": {
       "github": {
         "type": "http",
         "url": "https://copilot-api.SUBDOMAIN.ghe.com/mcp"
       }
     }
   }
   ```

   Sostituite `SUBDOMAIN` con il sottodominio di Sparkle. I toolset predefiniti sono `context`, `repos`, `issues`, `pull_requests` e `users`.
   Per l'autenticazione e per l'eventuale esecuzione **locale** (variabile `GITHUB_HOST=https://SUBDOMAIN.ghe.com`) seguite la sezione GHE.com del [README del GitHub MCP server](https://github.com/github/github-mcp-server).

   <details><summary>Alternativa legacy: <code>.vscode/mcp.json</code> (solo Local harness)</summary>

   ```json
   {
     "servers": {
       "github": { "type": "http", "url": "https://copilot-api.SUBDOMAIN.ghe.com/mcp" }
     }
   }
   ```
   </details>

2. Avviate il server dalla vista dei server MCP o dal codelens nel file, poi completate l'accesso a GHE.com se richiesto.
3. In Chat, modalità **Agent**:

   ```text
   Usando il GitHub MCP server, elenca le issue aperte del repository congiuluc/sparkle-copilot-intermediate-workshop (o della vostra copia).
   ```

4. Create un'issue di prova, che userete nel Lab 4 per i bug trovati:

   ```text
   Crea nel repository congiuluc/sparkle-copilot-intermediate-workshop (o nella vostra copia) un'issue "Lab 4 – bug trovati dai test"
   con etichetta "bug" (se esiste) e corpo "Da completare durante il Lab 4".
   ```

   Se Copilot chiede conferma prima di eseguire il tool, **leggete i parametri** prima di approvare.

---

## Passo C – Un server MCP locale in Python, senza build (12')

`GitHub.com ✅ · GHE.com: non documentato – verificare (dipende dalla policy MCP)` – [MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

Il repository contiene già [src/python/tools/network_mcp_server.py](../../src/python/tools/network_mcp_server.py), un server MCP **minimale** scritto con la sola standard library.
Parla **JSON-RPC 2.0 su stdio**, con un messaggio JSON per riga, e gestisce `initialize`, `notifications/initialized`, `tools/list` e `tools/call`.
Tool esposti:

| Tool | Input | Output |
|---|---|---|
| `list_pops` | – | PoP con codice, nome, città, paese |
| `get_route` | `a_end`, `z_end` | prezzo EUR/Gbps/mese e latenza |
| `quote_price` | `a_end`, `z_end`, `bandwidth_gbps`, `term_months` | canone mensile e valore contratto calcolati dal `PricingService` |

1. **Capire il codice** (Ask): `Spiega src/python/tools/network_mcp_server.py: come gestisce i messaggi e perché i log vanno su stderr?`
2. **Provarlo a mano** dal terminale (Linux/macOS; su Windows usate i test del passo 3):

   ```bash
   printf '%s\n' \
    '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18"}}' \
    '{"jsonrpc":"2.0","method":"notifications/initialized"}' \
    '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
    | python src/python/tools/network_mcp_server.py
   ```

3. **Test automatici del server condiviso:** `python scripts/mini_pytest.py src/python/tests/test_mcp_server.py` (oppure `python -m pytest src/python/tests/test_mcp_server.py -q` se avete installato pytest).
4. **Configurarlo** in `.mcp.json`, aggiungendo la voce accanto a `github`:

   ```json
   {
     "mcpServers": {
       "github": { "type": "http", "url": "https://copilot-api.SUBDOMAIN.ghe.com/mcp" },
       "sparkle-network": {
         "type": "stdio",
         "command": "python",
         "args": ["src/python/tools/network_mcp_server.py"],
         "tools": ["*"]
       }
     }
   }
   ```

   Se il server non parte, usate il percorso assoluto dello script in `args`. In alternativa usate come `command` il Python del virtualenv: `.venv/Scripts/python.exe` su Windows, `.venv/bin/python` su Linux/macOS.
5. **Usarlo** in Chat (modalità **Agent**):

   ```text
   Quanto costa un circuito 10 Gbps Palermo–Marseille per 36 mesi?
   ```

   Verificate che Copilot invochi `quote_price` (e magari `list_pops` per ricavare i codici `PMO` e `MRS`).
   **Annotate il canone restituito**: lo ricontrolleremo nel Lab 4.
6. **Estensione (se avanza tempo):** chiedete all'agent di aggiungere un tool `list_routes_from`, con tutte le rotte da un PoP, **e** il relativo test in `src/python/tests/test_mcp_server.py`.

**Confrontate il preventivo MCP con l'app del vostro percorso.** Il server usa sempre il pricing Python; le tre app leggono gli stessi prezzi da `data/network.json`.

=== "Python"

    ```bash
    cd src/python
    python -m capacity_orders quote PMO MRS --gbps 10 --term 36
    ```

=== "C#"

    ```bash
    dotnet run --project src/csharp/CapacityOrders -- quote PMO MRS 10 36
    ```

=== "Java"

    ```bash
    mvn -f src/java/pom.xml -q compile exec:java "-Dexec.args=quote PMO MRS 10 36"
    ```

Conservate entrambi i risultati per il Lab 4: una modifica in Java o C# non cambia il server MCP Python.

---

## Passo D – Governance (5') 🔐

- **Policy enterprise "MCP servers in Copilot"**: deve essere abilitata perché qualsiasi server MCP funzioni. Allowlist e denylist si configurano con `allowedMcpServers` / `deniedMcpServers` in `managed-settings.json`.
  `GitHub.com ✅ · GHE.com ✅ (GA)` – [Configure enterprise allowlist](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist)
- **Copilot connectors**: in **preview**. GitHub gestisce configurazione e autenticazione.
  `GitHub.com ✅ (preview) · GHE.com: preview, probabilmente non disponibile fino al GA – verificare` – [MCP servers (VS Code)](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- **Copilot Extensions** (GitHub App): dismesse il 10/11/2025 a favore di MCP.
  `GitHub.com ❌ · GHE.com ❌` – [Changelog](https://github.blog/changelog/2025-09-24-deprecate-github-copilot-extensions-github-apps/)
- Buone pratiche:
  - usate solo server di fonti fidate;
  - limitate i tool esposti con il campo `tools`;
  - non mettete segreti in chiaro nei file versionati;
  - leggete i parametri prima di approvare una chiamata.

## ✅ Checklist

- [ ] `.mcp.json` contiene `github` (http) e `sparkle-network` (stdio).
- [ ] Il GitHub MCP server elenca le issue della vostra copia del repository su GHE.com.
- [ ] I test del server MCP passano e avete confrontato il preventivo con quello del progetto scelto.
- [ ] Copilot risponde alla domanda sul circuito Palermo–Marseille usando `quote_price`.

---

← [Lab 1 – Personalizzazione](01-personalizzazione.md) · [Indice dei lab](README.md) · [Lab 3 – Documentazione →](03-documentazione.md)
