# Fonti verificate – 9 dicembre 2026

Questo è l'elenco dei fatti di prodotto usati nel materiale del workshop "GitHub Copilot – Intermediate" (TI Sparkle, 10/12/2026).
Prima di comunicare un'affermazione che non compare qui, verificatela.

Dove sono usati: [laboratori](../labs/README.md) · [cheat sheet](cheat-sheet.md) · [glossario](glossario.md) · [FAQ](faq.md) · [risorse](risorse.md).
La sezione [Code review locale](#code-review-locale-lab-06--verificato-il-9122026) riguarda il bonus [Lab 06](../labs/06-code-review-locale.md).

## Billing e modelli

- Dal **1° giugno 2026** fatturazione a consumo in **GitHub AI Credits**, prezzo per token per modello; **1 AI credit = 0,01 $**.
  Consumano crediti: Copilot Chat, CLI, cloud agent, Spaces, agent di terze parti. **Non** consumano crediti (illimitati): completamenti inline e next edit suggestions.
  Pool: **Business 1.900**, **Enterprise 3.900** crediti/utente/mese, in pool a livello di billing entity; overage abilitato per default, controllato dalla policy **"AI credits paid usage"**. Premium requests/moltiplicatori: solo legacy.
  → <https://docs.github.com/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing>
- Tabella prezzi (es. GPT-6.2 Sol 2 $/10 $ per 1M token in/out; Claude Sonnet 5.5 2 $/10 $; MAI Code 2 Flash 0,05 $/0,25 $ promo).
  → <https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing>
- **Auto model selection:** 10% di sconto sul costo del modello in Chat e cloud agent sui piani a pagamento; livelli Efficiency / Balance / Intelligence.
  → <https://docs.github.com/copilot/concepts/models/auto-model-selection>
- **Copilot Fusion:** 30% di sconto fino al 31/12/2026. → <https://docs.github.com/copilot/concepts/models/copilot-fusion>
- Modello **LTS: GPT-5.3-Codex**. Elenco modelli → <https://docs.github.com/en/copilot/reference/ai-models/supported-models>

## Data residency (GHE.com)

- Con data residency tutte le funzionalità Copilot **GA** funzionano su GHE.com; le preview possono arrivare solo al GA.
  → <https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency>
- GA su GHE.com incluse agent mode, chat, cloud agent, code review, CLI (annuncio 13/04/2026). Copilot non disponibile su GitHub Enterprise Server.
  → <https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/>
- Policy **"Restrict Copilot to data residency compliant models"** (default off, US ed EU); con enforcement ogni richiesta consuma **+10%** di AI credits.
- Modelli conformi EU: GPT-4o mini, GPT-4.1, GPT-5.2, GPT-5.3-Codex, GPT-5.4 nano, GPT-5.6 Luna/Sol, GPT-6 Astra/Luna/Sol, GPT-6.1 Sol, GPT-6.2 Astra/Sol, Claude Haiku 4.5/5.5, Claude Opus 5.5, Claude Sonnet 5/5.5, Gemini 4 Argon/Carbon/Hydrogen/Neon.
- Ritiri del **14/12/2026** (tra gli altri): Claude Haiku 4.5 e Gemini 4 Argon → alternative Claude Haiku 5.5, Gemini 4 Carbon.
  → <https://github.blog/changelog/2026-11-13-upcoming-deprecation-of-selected-github-copilot-models-in-december/>
- Accesso a GHE.com: VS Code `"github-enterprise.uri": "https://SUBDOMAIN.ghe.com"` + `"github.copilot.advanced": { "authProvider": "github-enterprise" }`, oppure "Continue with GHE.com"; JetBrains plugin ≥ 1.4.11 "Authentication Provider" = `SUBDOMAIN.ghe.com`; CLI `copilot login --host https://SUBDOMAIN.ghe.com` (anche `COPILOT_GH_HOST` / `GH_HOST`).
  → <https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom>

## VS Code e personalizzazione

- Modalità: **Ask / Plan / Agent**. Harness **Copilot** predefinito da VS Code **1.143** (28/10/2026); **Local harness** deprecato in **1.146**, rimozione febbraio 2027. → <https://code.visualstudio.com/docs/agents/overview>
- Prompt file (`.github/prompts/*.prompt.md`) funzionano solo nel Local harness → convertirli in skill. → <https://code.visualstudio.com/docs/agent-customization/prompt-files>
- Custom instructions: `.github/copilot-instructions.md`; `.github/instructions/NOME.instructions.md` con `applyTo` e opzionale `excludeAgent: "code-review"|"cloud-agent"`; `AGENTS.md` ovunque (vince il più vicino) o un solo `CLAUDE.md`/`GEMINI.md` in root; personali CLI `~/.copilot/copilot-instructions.md`. Priorità personali > repository > organizzazione. Su GitHub.com le path-specific valgono solo per cloud agent e code review.
  → <https://docs.github.com/en/copilot/reference/custom-instructions-support> · <https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions> · <https://code.visualstudio.com/docs/agent-customization/custom-instructions>
- Custom agent (ex chat mode, `.chatmode.md` → `.agent.md`): `.github/agents/*.agent.md`, utente `~/.copilot/agents`. Campi VS Code: name, description, argument-hint, tools, agents, model, reasoning-effort, user-invocable, disable-model-invocation, target, mcp-servers, handoffs (solo Local), hooks. GitHub cloud: `description` obbligatoria, prompt ≤ 30.000 caratteri.
  → <https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference> · <https://docs.github.com/en/copilot/reference/custom-agents-configuration>
- Agent Skills: `.github/skills/<nome>/SKILL.md`, personali `~/.copilot/skills/`; `name` obbligatorio (minuscole/cifre/trattini, ≤ 64, uguale alla cartella), `description` obbligatoria (≤ 1024); opzionali argument-hint, user-invocable, disable-model-invocation; invocazione `/<skill-name>`.
  → <https://code.visualstudio.com/docs/agents/reference/agent-skills-reference> · <https://code.visualstudio.com/docs/agent-customization/agent-skills>
- Hooks (**preview**): `.github/hooks/*.json`, eventi sessionStart, userPromptSubmitted, preToolUse, postToolUse… → <https://code.visualstudio.com/docs/agent-customization/hooks>

## MCP

- VS Code (harness Copilot): `.mcp.json` in root con chiave `mcpServers`; personale `~/.copilot/mcp-config.json`; campi type (stdio|http), command/args, env, cwd, url/headers, tools. `.vscode/mcp.json` (`servers`/`inputs`) = formato legacy del Local harness. Configurazione guidata di `.mcp.json` forse dietro `chat.mcp.workspaceRootConfig.enabled`.
  → <https://code.visualstudio.com/docs/agents/reference/mcp-configuration>
- GitHub MCP server: remoto `https://api.githubcopilot.com/mcp/` (GitHub.com); GHE.com remoto `https://copilot-api.SUBDOMAIN.ghe.com/mcp`, locale `GITHUB_HOST=https://SUBDOMAIN.ghe.com`; toolset predefiniti context, repos, issues, pull_requests, users. → <https://github.com/github/github-mcp-server>
- Enterprise: policy **"MCP servers in Copilot"** necessaria; allowlist `allowedMcpServers` / `deniedMcpServers` in `managed-settings.json`. → <https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist>
- CLI: `~/.copilot/mcp-config.json`, `--additional-mcp-config`; cloud agent/code review: JSON `mcpServers` nelle impostazioni del repository, secret con prefisso `COPILOT_MCP_`, solo tool. → <https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers>
- Copilot connectors: preview, GitHub gestisce configurazione e autenticazione. → <https://code.visualstudio.com/docs/agent-customization/mcp-servers>
- Copilot Extensions (GitHub App) dismesse il 10/11/2025 a favore di MCP. → <https://github.blog/changelog/2025-09-24-deprecate-github-copilot-extensions-github-apps/>

## Test

- Flusso: capire il layout dei test → definire il comportamento → aggiungere test senza modificare l'implementazione → eseguire e investigare i fallimenti; Test Explorer "Fix Test Failure"; regola: mai cancellare/indebolire asserzioni, saltare test o cambiare valori attesi per farli passare. → <https://code.visualstudio.com/docs/agents/guides/test-code-with-ai>
- Slash command (cheat sheet GitHub): VS Code `/explain` `/fix` `/fixTestFailure` `/tests` `/new`; Visual Studio `/doc` `/explain` `/fix` `/optimize` `/tests`. → <https://docs.github.com/en/copilot/reference/chat-cheat-sheet>
- Harness Copilot: `/plan` `/compact` `/clear` `/fork` `/automate` `/<skill-name>`. → <https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet>

## Copilot CLI, cloud agent, code review

- Copilot CLI GA dal 25/02/2026. Installazione `npm install -g @github/copilot` (Node 22+), `winget install GitHub.Copilot`, `brew install --cask copilot-cli`. Comandi /model /agent /mcp /delegate /resume /plan /review /skills /usage /permissions /init /context /diff; Shift+Tab standard/plan/autopilot; `--allow-tool` / `--deny-tool` (deny vince), `--allow-all-tools`.
  → <https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli> · <https://docs.github.com/en/copilot/reference/cli-command-reference>
- Cloud agent (ex coding agent, rinominato aprile 2026): cloud sandbox, GitHub Actions o ambiente custom; assegnare issue a Copilot, CLI `/delegate` o prefisso `&`; `.github/workflows/copilot-setup-steps.yml` (job `copilot-setup-steps`, sul branch di default; chiavi steps, permissions, runs-on, services, snapshot, timeout-minutes ≤ 59). Policy "Copilot in the cloud" dal 28/10/2026.
  → <https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment>
- Code review: Copilot dai Reviewers; `gh pr edit N --add-reviewer @copilot`; review "Comment" (non è un'approvazione); effort Lite / Balanced (default) / Max; automatica con repository rulesets, "Review new pushes"; legge le istruzioni dal branch head; anche `REVIEW.md`.
  → <https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review>

## Cambiamenti recenti

| Data | Cambiamento | Fonte |
|---|---|---|
| 10/11/2025 | Copilot Extensions (GitHub App) dismesse a favore di MCP | [changelog](https://github.blog/changelog/2025-09-24-deprecate-github-copilot-extensions-github-apps/) |
| 25/02/2026 | Copilot CLI GA | [install](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli) |
| 13/04/2026 | Copilot con data residency US/EU GA | [changelog](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/) |
| Aprile 2026 | Coding agent rinominato **cloud agent** | [doc](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment) |
| 01/06/2026 | Billing a consumo in GitHub AI Credits | [billing](https://docs.github.com/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing) |
| 31/08/2026 | GitHub Spark ritirato (nuovi utenti bloccati dal 04/08/2026) | https://github.blog/changelog/2026-08-04-upcoming-deprecation-of-github-spark-on-github-com/ |
| 28/10/2026 | Policy "Copilot in the cloud"; harness Copilot predefinito in VS Code 1.143 | [cloud agent](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment) · [VS Code](https://code.visualstudio.com/docs/agents/overview) |
| VS Code 1.146 | Local harness deprecato (rimozione febbraio 2027) | [VS Code](https://code.visualstudio.com/docs/agents/overview) |
| 14/12/2026 | Ritiro di modelli tra cui Claude Haiku 4.5 e Gemini 4 Argon | [changelog](https://github.blog/changelog/2026-11-13-upcoming-deprecation-of-selected-github-copilot-models-in-december/) |

## Da verificare

- `/setupTests`: non trovato nella documentazione attuale → non usarlo.
- Modalità **Edit**: non elencata tra le modalità (Ask / Plan / Agent).
- `.mcp.json`: la configurazione guidata potrebbe richiedere l'impostazione sperimentale `chat.mcp.workspaceRootConfig.enabled`.
- **Copilot connectors** e **cloud sandbox** del cloud agent su GHE.com: non confermati.
- Stato GA/preview di custom agent e skill (e quindi disponibilità su GHE.com): non documentato nelle fonti raccolte.
- GitHub Codespaces su GHE.com (piano B): da confermare con l'admin Sparkle.


## Aggiornamento 9/12/2026 – approfondimenti

Disponibilità: **GitHub.com** e **GHE.com (data residency)**. Con data residency le funzionalità GA sono supportate; quelle in preview arrivano solo al GA ([data residency](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)).

| Funzionalità | Fatti verificati | Stato | GitHub.com | GHE.com | Fonte |
|---|---|---|---|---|---|
| Copilot Fusion | Router a runtime; schemi Single, Cascade, Critique; livelli Standard, High, Max (Fast solo inline chat VS Code); −30% fino al 31/12/2026; esclude modelli disabilitati o non conformi alla data residency; non avvia subagent | GA | ✓ | Non documentato specificamente (regola GA) | [doc](https://docs.github.com/en/copilot/concepts/models/copilot-fusion) |
| copilot-instructions.md | Scopo, stack, comandi verificati, struttura, CI; max 2 pagine; letto da Chat GitHub.com, cloud agent, code review, VS Code, CLI; `copilot init` o `/init` | GA | ✓ | ✓ (regola GA) | [doc](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) · [supporto](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| *.instructions.md | `applyTo` (glob separati da virgola), `excludeAgent`, `description` (solo sessioni Local in VS Code); su GitHub.com solo cloud agent e code review | GA | ✓ | ✓ (regola GA) | [VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions) |
| AGENTS.md | Vince il più vicino; alternativa un solo CLAUDE.md/GEMINI.md in root; cloud agent e CLI leggono tutti e tre, VS Code Chat AGENTS.md | GA | ✓ | ✓ (regola GA) | [supporto](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| Istruzioni di organizzazione | Solo sessioni su GitHub.com e code review | GA | ✓ | ✓ (regola GA) | [doc](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-organization-instructions) |
| Custom agent | `description` obbligatoria; name, target, tools, model, user-invocable, disable-model-invocation, mcp-servers; prompt ≤ 30.000 caratteri; handoffs solo Local; precedenza repo › org › enterprise | Fonti discordanti (preview per JetBrains/Eclipse/Xcode; agent org/enterprise in public preview) | ✓ | Da verificare | [config](https://docs.github.com/en/copilot/reference/custom-agents-configuration) · [VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-agents) · [enterprise](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/prepare-for-custom-agents) |
| Agent skill | Cartella con SKILL.md + script/risorse; caricamento progressivo; `name`, `description`, `license`, `allowed-tools`; percorsi .github/.claude/.agents skills, personali ~/.copilot/skills; cloud agent, code review, CLI, Copilot app, VS Code | GA non dichiarato | ✓ | Da verificare | [VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-skills) · [cloud agent](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |
| Hook | `.github/hooks/*.json` `{"version":1,"hooks":{…}}`; eventi sessione/tool/agenti; nel cloud ask = deny; CLI `allowManagedHooksOnly` | Preview in VS Code; CLI e cloud supportati | ✓ | Non documentato | [reference](https://docs.github.com/en/copilot/reference/hooks-reference) · [VS Code](https://code.visualstudio.com/docs/copilot/customization/hooks) |
| Prompt file | Solo sessioni Local; convertire in skill entro febbraio 2027; migrazione guidata | Deprecati con il Local harness | – | – | [prompt files](https://code.visualstudio.com/docs/copilot/customization/prompt-files) · [migrazione](https://code.visualstudio.com/docs/agent-customization/migrate-customizations) |
| Plugin | `copilot plugin marketplace add OWNER/REPO`, `copilot plugin install NOME@MARKETPLACE`, `/plugin`; marketplace.json in .github/plugin/; awesome-copilot predefinito; VS Code `chat.plugins.enabled`; `managed-settings.json` per marketplace noti e plugin obbligatori/bloccati | Non dichiarato | ✓ | Non documentato | [CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing) · [standard](https://docs.github.com/en/copilot/concepts/enterprise/plugin-standards) · [VS Code](https://code.visualstudio.com/docs/agent-customization/agent-plugins) |
| Canvas | Superfici visive interattive condivise con l'agente; `chat.canvases.enabled` (anche via policy); solo Copilot harness; da plugin o `/create-canvas`; non in Local/Claude/Codex né client browser; anche nella GitHub Copilot app (technical preview) | Preview | ✓ (VS Code, Copilot app) | Solo dal GA | [VS Code](https://code.visualstudio.com/docs/agents/run/canvases) · [changelog](https://github.blog/changelog/2026-06-02-expanded-technical-preview-availability-for-the-github-copilot-app/) |
| Documentazione | Smart actions VS Code: Explain, Fix, Fix Test Failure, Review, commit, alt text (Generate Docs/Tests non più elencate); `/doc` per Visual Studio e Xcode; Cookbook "Creating diagrams"; Copilot Spaces | GA (Spaces: non documentato su GHE.com) | ✓ | ✓ / Spaces da verificare | [smart actions](https://code.visualstudio.com/docs/editing/copilot-smart-actions) · [cheat sheet](https://docs.github.com/en/copilot/reference/chat-cheat-sheet) · [Spaces](https://docs.github.com/en/copilot/concepts/context/spaces) |
| Test | Agent mode: framework e comandi, test senza toccare il codice, esecuzione; Test Explorer Fix Test Failure; Cookbook unit/mock/e2e; `copilot-setup-steps.yml` (timeout ≤ 59 min) | GA | ✓ | ✓ | [VS Code](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai) · [cookbook](https://docs.github.com/en/copilot/tutorials/copilot-chat-cookbook) |
| Permessi VS Code | Manual (default), Assisted (experimental), Allow all; `chat.defaultConfiguration.approvals`; `chat.tools.terminal.autoApprove` (User); `chat.agent.sandbox.enabled`; policy `chat.tools.eligibleForAutoApproval` | GA (Assisted experimental) | ✓ | ✓ (lato client) | [approvals](https://code.visualstudio.com/docs/agents/run/approvals) |
| Permessi CLI | `--allow-tool='shell(git:*)'`, `--deny-tool='shell(git push)'` (deny vince); `--allow-all-paths`, `--allow-all-tools`, `--allow-all`/`--yolo`; `/permissions default\|assisted\|allow-all`; `/add-dir`, `--trust-folder`; `permissions.disableBypassPermissionsMode` | GA | ✓ | ✓ | [CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) |
| Permessi cloud agent | Solo utenti con write access; push solo su `copilot/` o branch della PR; solo PR in bozza, non approva; workflow dopo "Approve and run workflows"; firewall; token GitHub MCP limitato al repository | GA | ✓ | ✓ (cloud sandbox su GHE.com da confermare) | [risks and mitigations](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations) |
| Code review locale | VS Code: selezione › Review (Comments + inline); Source Control › CHANGES › *Copilot Code Review - Uncommitted Changes* (inline + Problems; Apply and Go To Next non committa); Visual Studio 17.14+ Git Changes › Review changes with Copilot; JetBrains Commit › Copilot: Review Code Changes; Xcode Copilot Chat 0.41.0+ › Code Review; CLI `/review`, `/diff` (sperimentale), `/rubber-duck`; legge copilot-instructions.md, AGENTS.md, *.instructions.md, CLAUDE.md, GEMINI.md, REVIEW.md | GA (code review); `/diff` sperimentale | ✓ | GA con data residency; nessuna pagina specifica per l'IDE | [use code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) · [CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) · [smart actions](https://code.visualstudio.com/docs/editing/copilot-smart-actions) |

### Ancora da verificare (nuovi argomenti)

- Se `/tests`, `/doc`, `/explain`, `/fix` funzionano nel Copilot harness di VS Code (le due documentazioni non concordano).
- Stato GA/preview di custom agent org/enterprise e di agent skill, e quindi disponibilità su GHE.com.
- Disponibilità su GHE.com di Copilot app, canvas, plugin, Spaces, hook in VS Code e Fusion (nessuna pagina specifica).

## Code review locale (Lab 06) – verificato il 9/12/2026

Fonte principale: <https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review>
CLI: <https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference>
VS Code smart actions: <https://code.visualstudio.com/docs/editing/copilot-smart-actions>

| Argomento | Fatti verificati | GitHub.com | GHE.com |
|---|---|---|---|
| VS Code – selezione | Selezionate il codice → tasto destro → **Review**. I commenti compaiono nel pannello Comments e inline nell'editor | ✓ | GA, nessuna pagina specifica |
| VS Code – modifiche non committate | Source Control nell'Activity Bar → mouse su CHANGES → **"Copilot Code Review - Uncommitted Changes"**, di solito in meno di 30 secondi. I commenti compaiono inline e nella scheda Problems. "Apply and Go To Next" applica, **senza** commit automatico; "Discard and Go to Next" scarta; feedback con pollice su/giù. Secondo la pagina smart actions serve l'accesso a Copilot code review | ✓ | GA, nessuna pagina specifica |
| Visual Studio 17.14+ | Finestra Git Changes → **"Review changes with Copilot"** (icona commento con sparkle) | ✓ | GA, nessuna pagina specifica |
| JetBrains | Tool window Commit → **"Copilot: Review Code Changes"** (lente con sparkle) | ✓ | GA, nessuna pagina specifica |
| Xcode | Estensione GitHub Copilot Chat 0.41.0+ → finestra chat → pulsante Code Review → "Review Staged Changes" o "Review Unstaged Changes" | ✓ | GA, nessuna pagina specifica |
| Copilot CLI | `/review [PROMPT]` esegue il code review agent sulle modifiche. `/diff` (sperimentale) mostra le modifiche nella directory corrente e permette commenti riga per riga: **c** commenta, **s** riepilogo, **Enter** invia. `/rubber-duck [PROMPT]` chiede un secondo parere su piani, codice e test | ✓ | GA, nessuna pagina specifica |
| Personalizzazione | `.github/copilot-instructions.md` (tutto il repo), `AGENTS.md` in root (contesto), `.github/instructions/**/*.instructions.md` (per percorso), `CLAUDE.md`, `GEMINI.md`, `REVIEW.md`. Le skill con un nome orientato alla review (es. `.github/skills/code-review`) hanno più probabilità di essere usate dalla code review su GitHub | ✓ | ✓ (regola GA) |
| Review su PR | Di tipo "Comment" di default, non conta come approvazione. Effort Lite / Balanced (default) / Max; Adaptive in public preview. Costo indicativo per review: circa 0,25 $ con Lite, 1,50 $ con Balanced, 10 $ con Max (consumano AI credits) | ✓ | ✓ GA (Adaptive: preview, solo al GA) |
| Costo della review locale in IDE | **Non documentato** nella pagina ufficiale | – | – |
| Disponibilità | Code review GA, supportata su GHE.com con data residency ([annuncio](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)) | ✓ | ✓ |
