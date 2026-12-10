# Cheat sheet – GitHub Copilot Intermediate (TI Sparkle, 10/12/2026)

Legenda: ✅ supportato · ❌ non supportato · ❓ non documentato – verificare.
GHE.com = data residency: funzionano le funzionalità **GA**, mentre le preview possono arrivare solo al GA ([fonte](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)).
Lab collegati: [indice dei lab](../labs/README.md) · Termini: [glossario](glossario.md)

## File di personalizzazione

Lab: [Lab 1](../labs/01-personalizzazione.md) · MCP: [Lab 2](../labs/02-mcp.md) · `REVIEW.md`: [Lab 06](../labs/06-code-review-locale.md)

| File | VS Code | CLI | Cloud agent | Code review | GitHub.com | GHE.com | Fonte |
|---|---|---|---|---|---|---|---|
| `.github/copilot-instructions.md` | ✅ | ❓ | ✅ | ✅ | ✅ | ✅ GA | [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `.github/instructions/*.instructions.md` (`applyTo`, `excludeAgent`) | ✅ | ❓ | ✅ | ✅ | ✅ solo cloud agent e code review | ✅ GA | [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `AGENTS.md` (vince il più vicino) / `CLAUDE.md` / `GEMINI.md` | ✅ | ❓ | ❓ | ❓ | ✅ | ✅ GA | [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `~/.copilot/copilot-instructions.md` | – | ✅ | – | – | ✅ | ✅ GA | [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `.github/agents/*.agent.md` · `~/.copilot/agents` | ✅ | ✅ (`/agent`) | ✅ (`description` obbligatoria, ≤ 30.000 caratteri) | ❓ | ✅ | ❓ | [VS Code](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) · [GitHub](https://docs.github.com/en/copilot/reference/custom-agents-configuration) |
| `.github/skills/<nome>/SKILL.md` · `~/.copilot/skills/` | ✅ (`/<nome>`) | ✅ (`/skills`) | ❓ | ❓ (nomi orientati alla review, es. `code-review`, più probabilmente usati) | ✅ | ❓ | [reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) · [code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) |
| `.github/prompts/*.prompt.md` | ⚠️ solo Local harness (legacy) → convertire in skill | – | – | – | ✅ legacy | ❓ | [prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files) |
| `.github/hooks/*.json` (preview) | ✅ preview | ❓ | ❓ | ❓ | ✅ preview | ❓ (preview) | [hooks](https://code.visualstudio.com/docs/agent-customization/hooks) |
| `.mcp.json` (`mcpServers`) · `~/.copilot/mcp-config.json` | ✅ | ✅ (`~/.copilot/mcp-config.json`, `--additional-mcp-config`) | repo settings `mcpServers`, secret `COPILOT_MCP_` | idem | ✅ | ❓ (policy MCP) | [VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) · [GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers) |
| `.github/workflows/copilot-setup-steps.yml` (job `copilot-setup-steps`) | – | – | ✅ | – | ✅ | ✅ GA | [doc](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment) |
| `REVIEW.md` | – | – | – | ✅ | ✅ | ✅ GA | [doc](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) |

Priorità delle istruzioni: **personali > repository > organizzazione**.

## Modalità e comandi

- **VS Code – modalità agent:** Ask · Plan · Agent. L'harness **Copilot** è predefinito da 1.143; il Local harness è deprecato in 1.146 (rimozione a febbraio 2027). [overview](https://code.visualstudio.com/docs/agents/overview)
- **Slash command dell'harness Copilot:** `/plan` `/compact` `/clear` `/fork` `/automate` `/<skill-name>` – [AI features cheat sheet](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet)
- **Slash command (cheat sheet GitHub):** VS Code `/explain` `/fix` `/fixTestFailure` `/tests` `/new` · Visual Studio `/doc` `/explain` `/fix` `/optimize` `/tests` – [chat cheat sheet](https://docs.github.com/en/copilot/reference/chat-cheat-sheet). Se non sono disponibili, chiedete in linguaggio naturale.
- **Copilot CLI** (GA 25/02/2026, `GitHub.com ✅ · GHE.com ✅`):
  - installazione: `npm install -g @github/copilot` (Node 22+) · `winget install GitHub.Copilot` · `brew install --cask copilot-cli`
  - login su GHE.com: `copilot login --host https://SUBDOMAIN.ghe.com`
  - comandi: `/model` `/agent` `/mcp` `/delegate` `/resume` `/plan` `/review` `/skills` `/usage` `/permissions` `/init` `/context` `/diff`
  - **Shift+Tab** alterna standard/plan/autopilot
  - permessi: `--allow-tool` / `--deny-tool` (deny vince) / `--allow-all-tools`
  - fonte: [command reference](https://docs.github.com/en/copilot/reference/cli-command-reference)
- **Cloud agent:** assegnare un'issue a Copilot · CLI `/delegate` o prefisso `&` · policy "Copilot in the cloud" – [doc](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment)
- **Code review su PR:** Reviewers → Copilot · `gh pr edit N --add-reviewer @copilot` · review "Comment" (non approva) · effort Lite/Balanced/Max · rulesets "Review new pushes" – [doc](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)

## Code review locale (Lab 06)

`GitHub.com ✓ · GHE.com: GA, nessuna pagina specifica` – [Use code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) · [smart actions](https://code.visualstudio.com/docs/editing/copilot-smart-actions) · [CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)

| Dove | Come |
|---|---|
| VS Code – selezione | selezionate il codice → tasto destro → **Review** → commenti nel pannello Comments e inline |
| VS Code – modifiche non committate | Source Control → mouse su CHANGES → **"Copilot Code Review - Uncommitted Changes"** → "Apply and Go To Next" (nessun commit automatico) / "Discard and Go to Next" |
| Visual Studio 17.14+ | Git Changes → **"Review changes with Copilot"** |
| JetBrains | tool window Commit → **"Copilot: Review Code Changes"** |
| Xcode (Copilot Chat 0.41.0+) | chat → Code Review → "Review Staged Changes" / "Review Unstaged Changes" |
| Copilot CLI | `/review [PROMPT]` · `/diff` (sperimentale; **c** commento, **s** riepilogo, **Enter** invia) · `/rubber-duck [PROMPT]` |

Costi: review su PR circa 0,25 $ (Lite), 1,50 $ (Balanced), 10 $ (Max) in AI credits; per la review locale in IDE il costo è **non documentato**.

## MCP in 30 secondi

```json
{
  "mcpServers": {
    "github": { "type": "http", "url": "https://copilot-api.SUBDOMAIN.ghe.com/mcp" },
    "sparkle-network": { "type": "stdio", "command": "python", "args": ["src/python/tools/network_mcp_server.py"], "tools": ["*"] }
  }
}
```

- GitHub MCP server: GitHub.com `https://api.githubcopilot.com/mcp/` · GHE.com `https://copilot-api.SUBDOMAIN.ghe.com/mcp` (in locale: `GITHUB_HOST=https://SUBDOMAIN.ghe.com`) – [repo](https://github.com/github/github-mcp-server).
- La policy enterprise **"MCP servers in Copilot"** è obbligatoria; allowlist con `allowedMcpServers` / `deniedMcpServers` – [doc](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-enterprise-allowlist).
- Formato legacy: `.vscode/mcp.json` (`servers`/`inputs`).

## Billing in 5 punti

Fonti: [billing](https://docs.github.com/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing) · [prezzi](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

1. Dal 1/6/2026 la fatturazione è in **GitHub AI Credits**, con prezzo per token per modello; 1 credito = 0,01 $.
2. Consumano crediti Chat, CLI, cloud agent, Spaces e agent di terze parti. **Gratis e illimitati:** completamenti inline e next edit suggestions.
3. Pool: Business 1.900 e Enterprise 3.900 crediti/utente/mese, condivisi. L'overage è attivo per default (policy "AI credits paid usage").
4. **Auto** dà −10% ([doc](https://docs.github.com/copilot/concepts/models/auto-model-selection)); **Copilot Fusion** dà −30% fino al 31/12/2026 ([doc](https://docs.github.com/copilot/concepts/models/copilot-fusion)).
5. Data residency: con la policy "Restrict Copilot to data residency compliant models" ogni richiesta costa **+10%** di crediti ([doc](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)). Le premium request sono legacy.

## Permessi, plugin, hook e canvas

- **VS Code** · `GitHub.com ✓ · GHE.com ✓` – [approvals](https://code.visualstudio.com/docs/agents/run/approvals)
  - livelli Manual (default) / Assisted (sperimentale) / Allow all
  - `chat.tools.terminal.autoApprove` nei settings User
  - `chat.agent.sandbox.enabled`
- **CLI** · `GitHub.com ✓ · GHE.com ✓` – [reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
  - `--allow-tool='shell(git:*)'` `--deny-tool='shell(git push)'` (deny vince)
  - `/permissions default|assisted|allow-all`
  - `/add-dir`
- **Cloud agent** · `GitHub.com ✓ · GHE.com ✓` – [doc](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/risks-and-mitigations)
  - branch `copilot/`, PR in bozza
  - "Approve and run workflows"
  - firewall
- **Hook** · `GitHub.com ✓ · GHE.com non documentato` – [reference](https://docs.github.com/en/copilot/reference/hooks-reference)
  - `.github/hooks/*.json`
  - eventi `preToolUse`, `postToolUse`, `sessionEnd`…
- **Plugin** · `GitHub.com ✓ · GHE.com non documentato` – [doc](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)
  - `copilot plugin marketplace add OWNER/REPO`
  - `copilot plugin install NOME@MARKETPLACE`
  - `/plugin`
- **Canvas (preview)** · `GitHub.com ✓ · GHE.com solo dal GA` – [doc](https://code.visualstudio.com/docs/agents/run/canvases)
  - `chat.canvases.enabled`
  - `/create-canvas`
  - solo Copilot harness
- **Copilot Fusion** · `GitHub.com ✓ · GHE.com: regola GA, nessuna pagina specifica` – [doc](https://docs.github.com/en/copilot/concepts/models/copilot-fusion)
  - schemi Single / Cascade / Critique
  - livelli Standard, High, Max
  - −30% fino al 31/12/2026

## Link

[Copilot docs](https://docs.github.com/en/copilot) · [Supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models) · [Autenticazione GHE.com](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom) · [Custom instructions VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions) · [Test con AI](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai) · Altri link: [risorse](risorse.md)
