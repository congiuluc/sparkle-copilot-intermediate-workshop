# Laboratori

Guide passo passo del workshop **GitHub Copilot Intermediate**. Seguite l'ordine. Prima del workshop completate il setup.

Scegliete un solo percorso: sul sito la stessa scheda rimane selezionata nei lab successivi. Eseguite i comandi dalla radice del repository, salvo dove la scheda indica `cd src/python`.

=== "Python"

    Applicazione: [`src/python/capacity_orders/`](../../src/python/capacity_orders/). Test: `python -m pytest -q`, da `src/python`.

=== "C#"

    Applicazione: [`src/csharp/CapacityOrders/`](../../src/csharp/CapacityOrders/). Test: `dotnet test src/csharp/Tests`.

=== "Java"

    Applicazione: [`src/java/`](../../src/java/). Test: `mvn -f src/java/pom.xml test`.

| # | Lab | Orario (CET) | Durata | GitHub.com | GHE.com (data residency) |
|---|---|---|---|---|---|
| 00 | [Setup e prerequisiti](00-setup.md) | prima del workshop | ~10' | ✅ | ✅ (login con "Continue with GHE.com") |
| 1 | [Personalizzare GitHub Copilot](01-personalizzazione.md) | 15:35 | 40' | ✅ | istruzioni ✅ GA · agent e skill non documentati |
| 2 | [Integrazioni: MCP e connectors](02-mcp.md) | 16:25 | 30' | ✅ | GitHub MCP server ✅ · MCP in VS Code non documentato esplicitamente (policy MCP) |
| 3 | [Documentazione con Copilot](03-documentazione.md) | 16:55 | 20' | ✅ | ✅ GA |
| 4 | [Test con Copilot](04-test.md) | 17:15 | 25' | ✅ | ✅ GA |
| 05 | [Demo: Copilot CLI, cloud agent, code review](05-bonus-cli-cloud-agent-review.md) | 17:40 | 10' | ✅ | ✅ GA (cloud sandbox da verificare) |
| 06 | [Bonus: code review locale](06-code-review-locale.md) | in autonomia | ~15' | ✓ | GA, nessuna pagina specifica |

Le fonti di ogni riga sono nei singoli lab e in [fonti verificate](../materiali/fonti-verificate.md).

**Segnaposto:** `SUBDOMAIN` è il sottodominio GHE.com della vostra enterprise; `OWNER/REPO` è la vostra copia del repository su GHE.com. Il repository del workshop è [`congiuluc/sparkle-copilot-intermediate-workshop`](https://github.com/congiuluc/sparkle-copilot-intermediate-workshop).

**Materiali di supporto:** [cheat sheet](../materiali/cheat-sheet.md) · [glossario](../materiali/glossario.md) · [FAQ](../materiali/faq.md) · [risorse](../materiali/risorse.md) · [slide](../slide.md)

Avete trovato un errore in un lab? Aprite un'issue con il modello **Problema in un lab** ([CONTRIBUTING](../../CONTRIBUTING.md)).
