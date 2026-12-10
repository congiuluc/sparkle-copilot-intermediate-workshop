---
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

<span class="hero-badge">:octicons-calendar-16: 10 dicembre 2026 · 15:00–18:00 CET · Microsoft Teams</span>

# Workshop GitHub Copilot Intermediate

Personalizzate GitHub Copilot con istruzioni, custom agent e skill, collegatelo a server MCP, fategli scrivere documentazione e test e provate la code review su **`sparkle-capacity-orders`**, l'app per gli ordini di capacità internazionale di un carrier wholesale.

[:octicons-checklist-16: Prerequisiti](materiali/prerequisiti.md){ .md-button .md-button--primary }
[:octicons-beaker-16: Vai ai lab](labs/README.md){ .md-button }

</div>

## Scegliete il linguaggio del workshop

Selezionate una scheda: il sito ricorda la scelta in questo browser, anche passando al lab successivo o ricaricando la pagina. Potete cambiarla in qualsiasi lab.

=== "Python"

    Lavorerete in [`src/python/capacity_orders/`](../src/python/capacity_orders/) con Python 3.11+ e pytest.

=== "C#"

    Lavorerete in [`src/csharp/`](../src/csharp/) con .NET 10 e xUnit.

=== "Java"

    Lavorerete in [`src/java/`](../src/java/) con JDK 17+, Maven e JUnit.

## :material-rocket-launch: Prima di iniziare

<div class="grid cards" markdown>

-   :octicons-checklist-24:{ .lg .middle } **Prerequisiti**

    ---

    10 minuti di setup da completare **entro mercoledì sera**: VS Code, Copilot Chat, git, accesso a GHE.com e gli strumenti del percorso scelto.

    [:octicons-arrow-right-24: Prerequisiti](materiali/prerequisiti.md)

-   :octicons-tools-24:{ .lg .middle } **00 · Setup**

    ---

    Checklist completa, login a GHE.com da VS Code, ambiente di sviluppo, test e piano B con devcontainer.

    [:octicons-arrow-right-24: Setup](labs/00-setup.md)

</div>

## :material-flask: Laboratori

<div class="grid cards" markdown>

-   :octicons-paintbrush-24:{ .lg .middle } **Lab 1 · Personalizzazione** · 40'

    ---

    `copilot-instructions.md`, istruzioni per percorso, `AGENTS.md`, custom agent e skill.

    [:octicons-arrow-right-24: Inizia il Lab 1](labs/01-personalizzazione.md)

-   :octicons-plug-24:{ .lg .middle } **Lab 2 · MCP** · 30'

    ---

    GitHub MCP server su GHE.com e un server MCP locale in Python.

    [:octicons-arrow-right-24: Inizia il Lab 2](labs/02-mcp.md)

-   :octicons-book-24:{ .lg .middle } **Lab 3 · Documentazione** · 20'

    ---

    Codice legacy, docstring, README, diagramma Mermaid e ADR.

    [:octicons-arrow-right-24: Inizia il Lab 3](labs/03-documentazione.md)

-   :octicons-beaker-24:{ .lg .middle } **Lab 4 · Test** · 25'

    ---

    Test di comportamento e analisi dei fallimenti: scoprite i difetti nascosti.

    [:octicons-arrow-right-24: Inizia il Lab 4](labs/04-test.md)

-   :octicons-terminal-24:{ .lg .middle } **05 · Demo CLI e cloud agent** · 10'

    ---

    Copilot CLI, cloud agent e code review su pull request.

    [:octicons-arrow-right-24: Vai alla demo](labs/05-bonus-cli-cloud-agent-review.md)

-   :octicons-code-review-24:{ .lg .middle } **06 · Bonus code review** · ~15'

    ---

    Review in IDE e con `/review` nella CLI, file `REVIEW.md`. Da fare in autonomia.

    [:octicons-arrow-right-24: Vai al bonus](labs/06-code-review-locale.md)

</div>

## :material-clock-outline: Agenda (CET)

<div class="timeline" markdown>

| Ora | Durata | Sessione |
|---|---|---|
| 15:00 | 15' | Introduzione: GitHub Copilot oggi |
| 15:15 | 20' | Modelli: scelta, capacità e consumi |
| 15:35 | 40' | [Lab 1 – Personalizzazione](labs/01-personalizzazione.md) |
| 16:15 | 10' | Pausa |
| 16:25 | 30' | [Lab 2 – MCP](labs/02-mcp.md) |
| 16:55 | 20' | [Lab 3 – Documentazione](labs/03-documentazione.md) |
| 17:15 | 25' | [Lab 4 – Test](labs/04-test.md) |
| 17:40 | 10' | [Demo: Copilot CLI, cloud agent, code review](labs/05-bonus-cli-cloud-agent-review.md) |
| 17:50 | 10' | Domande e prossimi passi |

</div>

## :material-bookshelf: Materiali

<div class="grid cards" markdown>

-   :octicons-file-code-24:{ .lg .middle } [**Cheat sheet**](materiali/cheat-sheet.md)

    File di personalizzazione, comandi, MCP, billing, permessi.

-   :octicons-question-24:{ .lg .middle } [**FAQ**](materiali/faq.md)

    GHE.com, policy MCP, macchina ponte, Python, test che falliscono.

-   :octicons-book-24:{ .lg .middle } [**Glossario**](materiali/glossario.md)

    Harness, custom agent, skill, hook, MCP, AI credits.

-   :octicons-link-24:{ .lg .middle } [**Risorse**](materiali/risorse.md) · [**Fonti verificate**](materiali/fonti-verificate.md)

    Documentazione ufficiale e fatti di prodotto verificati.

</div>

!!! warning "Codice didattico"
    Mancano volutamente documentazione e test e le convenzioni sono incoerenti. Qualche comportamento **non rispetta** le regole di business: lo scoprirete nel Lab 4. **Non correggete** questi difetti prima del lab.
