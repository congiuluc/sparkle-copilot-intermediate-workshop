# Cartella `.github/`

> Questo file si chiama `CONTENUTO.md` e non `README.md` di proposito: GitHub mostrerebbe un `.github/README.md` al posto del README principale nella home del repository.

In questo repository la cartella `.github/` contiene **solo** automazione e template:

| File | A cosa serve | GitHub.com | GHE.com |
|---|---|---|---|
| [workflows/ci.yml](workflows/ci.yml) | CI: test Python, C# e Java e controllo dei link nei Markdown. Di default esegue solo i test già presenti | ✓ | non documentato nelle fonti del workshop (runner da verificare con l'admin) |
| [workflows/pages.yml](workflows/pages.yml) | Sito GitHub Pages: build di `docs/` con MkDocs Material e pubblicazione a ogni push su `main` | ✓ | non documentato nelle fonti del workshop (Pages da verificare con l'admin) |
| [ISSUE_TEMPLATE/](ISSUE_TEMPLATE/) | Modelli di issue: **Domanda** e **Problema in un lab** | ✓ | non documentato nelle fonti del workshop |
| [PULL_REQUEST_TEMPLATE.md](PULL_REQUEST_TEMPLATE.md) | Checklist delle PR: test, istruzioni Copilot, review di Copilot | ✓ | non documentato nelle fonti del workshop |
| [dependabot.yml](dependabot.yml) | Aggiornamenti settimanali di pip e GitHub Actions | ✓ | non documentato nelle fonti del workshop |

## Cosa creerete voi durante i lab

Le **personalizzazioni di Copilot non sono incluse di proposito**: le scriverete voi, partendo da un repository "pulito", per vedere la differenza.

| File / cartella | Cosa contiene | Lab | GitHub.com | GHE.com | Fonte |
|---|---|---|---|---|---|
| `.github/copilot-instructions.md` | Istruzioni valide per tutto il repository | [Lab 1 – passo B](../docs/labs/01-personalizzazione.md) | ✓ | ✓ GA | [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `.github/instructions/tests.instructions.md` | Istruzioni per i file di test del linguaggio scelto (`applyTo`) | [Lab 1 – passo C](../docs/labs/01-personalizzazione.md) | ✓ (su GitHub.com solo cloud agent e code review) | ✓ GA | [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `AGENTS.md` (facoltativo) | Istruzioni per agent, alternativa per team con più strumenti | [Lab 1 – passo D](../docs/labs/01-personalizzazione.md) | ✓ | ✓ GA | [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `.github/agents/revisore-pricing.agent.md` | Custom agent read-only | [Lab 1 – passo E](../docs/labs/01-personalizzazione.md) | ✓ | non documentato | [GitHub](https://docs.github.com/en/copilot/reference/custom-agents-configuration) · [VS Code](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) |
| `.github/skills/test-changes/` | Skill che esegue i test pertinenti | [Lab 1 – passo F](../docs/labs/01-personalizzazione.md) | ✓ | non documentato | [VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) |
| `.github/hooks/*.json` | Hook (preview): solo citati, non creati | [Lab 1](../docs/labs/01-personalizzazione.md) | ✓ preview | non documentato | [hooks](https://docs.github.com/en/copilot/reference/hooks-reference) |
| `.mcp.json` (root) | Server MCP: GitHub MCP server e `sparkle-network` | [Lab 2](../docs/labs/02-mcp.md) | ✓ | non documentato esplicitamente (policy MCP) | [VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) |
| `.github/workflows/copilot-setup-steps.yml` | Ambiente del cloud agent (job `copilot-setup-steps`) | [05 – demo](../docs/labs/05-bonus-cli-cloud-agent-review.md) | ✓ | ✓ GA | [doc](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment) |
| `REVIEW.md` (root) | Linee guida per la Copilot code review | [Lab 06](../docs/labs/06-code-review-locale.md) | ✓ | ✓ GA | [doc](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) |

> Committate le personalizzazioni sulla **vostra copia** del repository: le useranno anche il cloud agent e la code review.
