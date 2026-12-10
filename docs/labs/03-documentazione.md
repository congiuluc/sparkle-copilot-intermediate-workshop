# Lab 3 – Documentazione con Copilot (20')

⏱️ 16:55 – 17:15 · Modalità: Chat **Ask** / **Plan** / **Agent** in VS Code

`GitHub.com ✅ · GHE.com ✅ (GA)`: Chat e agent mode sono GA anche con data residency
([annuncio](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/) · [data residency](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency) · [Agents overview](https://code.visualstudio.com/docs/agents/overview))

**Obiettivo:** usare Copilot per capire codice ereditato e produrre documentazione **verificata**: spiegazioni, documentazione delle API, README del progetto, diagramma degli stati e bozza di ADR. La documentazione mancante è voluta.

> 💡 Slash command: il [cheat sheet di Copilot Chat](https://docs.github.com/en/copilot/reference/chat-cheat-sheet) elenca per VS Code `/explain`, `/fix`, `/fixTestFailure`, `/tests` e `/new`; per Visual Studio anche `/doc` e `/optimize`.
> Se nell'harness Copilot un comando non è disponibile, **chiedete in linguaggio naturale**: il risultato è equivalente
> ([AI features cheat sheet](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet)).

---

## Passo A – Capire la fatturazione legacy (6')

Aprite il file legacy e confrontate la spiegazione di Copilot con **10 Gbps a 95 EUR/Gbps per 12 mesi, in Italia**, senza opzioni aggiuntive:

=== "Python"

    File: [legacy_billing.py](../../src/python/capacity_orders/legacy_billing.py), funzione `calc2(o, t, f=None)`. Fatevi spiegare anche le chiavi del dizionario `o`.

    ```bash
    cd src/python
    python -c "from capacity_orders.legacy_billing import calc2; print(calc2({'bw':10,'p':95,'c':'IT'},12))"
    ```

=== "C#"

    File: [LegacyBilling.cs](../../src/csharp/CapacityOrders/LegacyBilling.cs), metodo `Calc2`. In `Program.cs` cercate i valori passati al metodo.

    ```bash
    dotnet run --project src/csharp/CapacityOrders -- billing-demo
    ```

=== "Java"

    File: [LegacyBilling.java](../../src/java/src/main/java/workshop/LegacyBilling.java), metodo `calc2`. In `App.java` cercate i valori passati al metodo.

    ```bash
    mvn -f src/java/pom.xml -q compile exec:java "-Dexec.args=billing-demo"
    ```

1. Modalità **Ask**, con il file aperto:

   ```text
   Spiega passo per passo cosa calcola il metodo di fatturazione. Per ogni numero magico
   (0.015, 2500, 12.5, 1.22, 0.03, 5000) indica l'ipotesi più probabile sul significato
   e quanto sei sicuro. Elenca gli input che attivano ciascuna regola.
   ```

2. Controllate il calcolo a mano: `10 × 95 × (1 − 0,015) × 12 × 1,22`. Il risultato coincide con quello della vostra app?
3. Modalità **Plan**: `Proponi un piano per rendere il metodo leggibile (nomi, costanti, tipi) senza cambiarne il comportamento. Non modificare ancora il codice.`
   Discutete il piano: **cosa bisogna chiedere al team Billing** prima di toccare il codice?

---

## Passo B – Documentare le API (5')

In modalità **Agent**, indicate i due file e il formato della vostra scheda.

=== "Python"

    Documentate `src/python/capacity_orders/pricing.py` e `src/python/capacity_orders/orders.py` con docstring in stile Google (`Args`, `Returns`, `Raises`). Eseguite `python -m pytest -q` da `src/python`. Per il passo C create `src/python/capacity_orders/README.md` e leggete `ALLOWED_TRANSITIONS` in `src/python/capacity_orders/models.py`.

=== "C#"

    Documentate `PricingService.cs` e `OrderService.cs` in `src/csharp/CapacityOrders/` con commenti XML (`summary`, `param`, `returns`, `exception`). Eseguite `dotnet test src/csharp/Tests`. Per il passo C create `src/csharp/README.md` e leggete `AllowedTransitions` in `OrderService.cs`.

=== "Java"

    Documentate `PricingService.java` e `OrderService.java` in `src/java/src/main/java/workshop/` con Javadoc (`@param`, `@return`, `@throws`). Eseguite `mvn -f src/java/pom.xml test`. Per il passo C create `src/java/README.md` e leggete `ALLOWED_TRANSITIONS` in `OrderService.java`.

```text
Aggiungi la documentazione nel formato indicato alle classi e ai metodi pubblici dei due file.
Descrivi parametri, risultati ed eccezioni in inglese.
Non modificare la logica. Se un comportamento ti sembra incoerente con le regole di business,
non correggerlo: segnalalo in un elenco a fine risposta.
```

Rivedete il diff riga per riga. Eseguite i test (o `/test-changes` dal Lab 1) per confermare che nulla è cambiato.
**Conservate l'elenco delle incoerenze segnalate**: tornerà utile nel Lab 4.

---

## Passo C – README del package e diagramma degli stati (5')

1. ```text
   Crea il README indicato nella scheda: scopo del progetto, moduli e responsabilità, esempio d'uso
   di OrderService (creazione, invio, approvazione), regole di business principali.
   Basati solo sul codice e su data/network.json; non inventare funzionalità.
   ```

2. ```text
   Aggiungi al README un diagramma Mermaid stateDiagram-v2 del workflow dell'ordine,
   derivato dalla tabella delle transizioni indicata nella scheda.
   ```

   Aprite l'anteprima Markdown di VS Code. Il diagramma corrisponde alla tabella? Lo stato attivo ha transizioni in uscita?
   (Riferimento: [Markdown in VS Code](https://code.visualstudio.com/docs/languages/markdown))

---

## Passo D – Bozza di ADR 0002 (4')

```text
Leggi docs/adr/0001-in-memory-repository.md e, con lo stesso formato e in italiano, scrivi
docs/adr/0002-decimal-per-importi.md: decisione di usare il tipo decimale del percorso scelto
per gli importi invece della virgola mobile binaria. Includi contesto con riferimenti ai file reali,
decisione, conseguenze e un piano di migrazione. Stato: Proposto.
```

ADR di riferimento per il formato: [0001-in-memory-repository.md](../adr/0001-in-memory-repository.md).

---

## ✅ Checklist di revisione della documentazione generata

- [ ] **Allucinazioni:** ogni funzione, parametro, comando o file citato esiste davvero nel repository.
- [ ] **Numeri magici:** le ipotesi su `0.015`, `2500`, `12.5`, `1.22`, `0.03` e `5000` sono indicate come *ipotesi* da confermare con Billing, non come fatti.
- [ ] **Esempi verificati:** almeno un esempio numerico è stato eseguito e coincide.
- [ ] **Coerenza con il codice:** il diagramma Mermaid riflette la tabella delle transizioni del percorso scelto.
- [ ] **Nessun cambio di logica:** il diff dei sorgenti mostra solo documentazione; i test passano.
- [ ] **Lingua e stile:** commenti in inglese nel formato del linguaggio scelto.
- [ ] **ADR:** contiene contesto, decisione, conseguenze e stato, con riferimenti a file reali.

---

← [Lab 2 – MCP](02-mcp.md) · [Indice dei lab](README.md) · [Lab 4 – Test →](04-test.md)
