# Lab 3 – Documentazione con Copilot (20')

⏱️ 16:55 – 17:15 · Modalità: Chat **Ask** / **Plan** / **Agent** in VS Code

`GitHub.com ✅ · GHE.com ✅ (GA)`: Chat e agent mode sono GA anche con data residency
([annuncio](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/) · [data residency](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency) · [Agents overview](https://code.visualstudio.com/docs/agents/overview))

**Obiettivo:** usare Copilot per capire codice ereditato e produrre documentazione **verificata**: spiegazioni, docstring, README del package, diagramma degli stati e bozza di ADR.
I moduli di `capacity_orders/` non hanno docstring e il package non ha un README: è voluto.

> 💡 Slash command: il [cheat sheet di Copilot Chat](https://docs.github.com/en/copilot/reference/chat-cheat-sheet) elenca per VS Code `/explain`, `/fix`, `/fixTestFailure`, `/tests` e `/new`; per Visual Studio anche `/doc` e `/optimize`.
> Se nell'harness Copilot un comando non è disponibile, **chiedete in linguaggio naturale**: il risultato è equivalente
> ([AI features cheat sheet](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet)).

---

## Passo A – Capire `legacy_billing.calc2` (6')

Aprite [capacity_orders/legacy_billing.py](../../capacity_orders/legacy_billing.py). La funzione `calc2(o, t, f=None)` ha nomi criptici e **numeri magici**.

1. Modalità **Ask**, con il file aperto:

   ```text
   Spiega passo per passo cosa calcola calc2(o, t, f=None). Per ogni numero magico
   (0.015, 2500, 12.5, 1.22, 0.03, 5000) indica l'ipotesi più probabile sul significato
   e quanto sei sicuro. Elenca le chiavi attese nel dizionario o.
   ```

2. Fate un **controllo con un esempio** calcolato a mano: `o = {"bw": 10, "p": 95, "c": "IT"}`, `t = 12`. Il risultato di Copilot coincide con `python -c "from capacity_orders.legacy_billing import calc2; print(calc2({'bw':10,'p':95,'c':'IT'},12))"`?
3. Modalità **Plan**: `Proponi un piano per rendere calc2 leggibile (nomi, costanti con nome, type hint) senza cambiarne il comportamento. Non modificare ancora il codice.`
   Discutete il piano: **cosa bisogna chiedere al team Billing** prima di toccare il codice?

---

## Passo B – Docstring in stile Google (5')

Modalità **Agent**:

```text
Aggiungi docstring in stile Google, in italiano, a tutte le classi e i metodi pubblici
di capacity_orders/pricing.py e capacity_orders/orders.py. Descrivi Args, Returns e Raises.
Non modificare la logica. Se un comportamento ti sembra incoerente con le regole di business,
non correggerlo: segnalalo in un elenco a fine risposta.
```

Rivedete il diff riga per riga. Eseguite `python -m pytest -q` (o `/test-changes` dal Lab 1) per confermare che nulla è cambiato.
**Conservate l'elenco delle incoerenze segnalate**: tornerà utile nel Lab 4.

---

## Passo C – README del package e diagramma degli stati (5')

1. ```text
   Crea capacity_orders/README.md: scopo del package, moduli e responsabilità, esempio d'uso
   di OrderService (creazione, invio, approvazione), regole di business principali.
   Basati solo sul codice e su data/network.json; non inventare funzionalità.
   ```

2. ```text
   Aggiungi al README un diagramma Mermaid stateDiagram-v2 del workflow dell'ordine,
   derivato da ALLOWED_TRANSITIONS in capacity_orders/models.py.
   ```

   Aprite l'anteprima Markdown di VS Code. Il diagramma corrisponde a `ALLOWED_TRANSITIONS`? Lo stato `ACTIVE` ha transizioni in uscita?
   (Riferimento: [Markdown in VS Code](https://code.visualstudio.com/docs/languages/markdown))

---

## Passo D – Bozza di ADR 0002 (4')

```text
Leggi docs/adr/0001-in-memory-repository.md e, con lo stesso formato e in italiano, scrivi
docs/adr/0002-decimal-per-importi.md: decisione di usare decimal.Decimal per tutti gli importi
(oggi il codice mescola float e Decimal). Includi contesto con riferimenti ai file reali,
decisione, conseguenze e un piano di migrazione. Stato: Proposto.
```

ADR di riferimento per il formato: [0001-in-memory-repository.md](../adr/0001-in-memory-repository.md).

---

## ✅ Checklist di revisione della documentazione generata

- [ ] **Allucinazioni:** ogni funzione, parametro, comando o file citato esiste davvero nel repository.
- [ ] **Numeri magici:** le ipotesi su `0.015`, `2500`, `12.5`, `1.22`, `0.03` e `5000` sono indicate come *ipotesi* da confermare con Billing, non come fatti.
- [ ] **Esempi verificati:** almeno un esempio numerico è stato eseguito e coincide.
- [ ] **Coerenza con il codice:** il diagramma Mermaid riflette `ALLOWED_TRANSITIONS`, non il comportamento "atteso".
- [ ] **Nessun cambio di logica:** `git diff` mostra solo docstring e commenti; i test passano.
- [ ] **Lingua e stile:** italiano, stile Google, coerente con le istruzioni del Lab 1.
- [ ] **ADR:** contiene contesto, decisione, conseguenze e stato, con riferimenti a file reali.

---

← [Lab 2 – MCP](02-mcp.md) · [Indice dei lab](README.md) · [Lab 4 – Test →](04-test.md)
