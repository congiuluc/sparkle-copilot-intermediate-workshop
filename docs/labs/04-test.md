# Lab 4 – Test con Copilot (25')

⏱️ 17:15 – 17:40 · Modalità: Chat **Ask** → **Agent** in VS Code · Test Explorer di VS Code

`GitHub.com ✅ · GHE.com ✅ (GA)`: Chat e agent mode sono GA con data residency
([annuncio](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)).
Guida di riferimento: [Test code with AI (VS Code)](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai)

**Obiettivo:** portare la copertura di `PricingService` e `OrderService` dagli "smoke test" ai test di comportamento, e lasciare che i test **trovino problemi reali**.
Oggi gli unici test sull'app sono i 3 di [tests/test_smoke.py](../../tests/test_smoke.py); [tests/test_mcp_server.py](../../tests/test_mcp_server.py) copre solo il server MCP. Forse il codice non rispetta tutte le regole di business documentate… scopritelo voi.

> 🔴 **Test che falliscono di proposito.** In questo lab è **normale** che alcuni test nuovi falliscano: è il loro scopo.
> La CI ([ci.yml](../../.github/workflows/ci.yml)) esegue di default solo i test già esistenti e resta verde. Per far girare in CI anche i vostri test, avviate il workflow a mano (*Run workflow*) con l'opzione *tutti i test*.
> Vedi anche la [FAQ](../materiali/faq.md#i-test-falliscono-è-un-errore).

Flusso consigliato dalla guida VS Code:
1. capire la struttura dei test;
2. definire il comportamento atteso;
3. aggiungere test senza modificare l'implementazione;
4. eseguire i test e investigare i fallimenti.

> 💡 Il [cheat sheet](https://docs.github.com/en/copilot/reference/chat-cheat-sheet) elenca per VS Code `/tests` e `/fixTestFailure`.
> Se nell'harness Copilot non sono disponibili, chiedete in linguaggio naturale
> ([AI features cheat sheet](https://code.visualstudio.com/docs/agents/reference/ai-features-cheat-sheet)).

---

## Passo A – Capire il layout dei test (3')

Modalità **Ask**:

```text
Analizza tests/ e pyproject.toml: come sono organizzati e configurati i test, come si eseguono,
quali comportamenti di PricingService e OrderService NON sono coperti?
```

---

## Passo B – Definire il comportamento atteso (4')

Prima di generare i test, fate scrivere le regole **dalla fonte**, non dal codice che le implementa:

```text
Elenca le regole di business di pricing e del workflow degli ordini come sono dichiarate
nei commenti, nelle costanti (VOLUME_TIERS, TERM_DISCOUNTS, ALLOWED_TRANSITIONS, ALLOWED_TERMS,
MAX_BANDWIDTH_GBPS) e in docs/adr. Per ogni regola proponi i valori di confine da testare.
```

🔎 **Suggerimenti:** provate i **limiti esatti** dei tier di sconto (sotto, sopra ed *esattamente* sulla soglia). Provate anche **tutte** le transizioni di stato, comprese quelle che **non** devono essere permesse.

---

## Passo C – Generare i test senza toccare l'implementazione (8')

Modalità **Agent**. Le istruzioni `tests.instructions.md` del Lab 1 si applicano automaticamente ai file in `tests/`.

```text
Crea tests/test_pricing.py e tests/test_orders.py con test di comportamento basati sulle regole
del passo precedente: usa pytest.mark.parametrize per le soglie, verifica gli importi con Decimal,
copri ogni transizione ammessa e non ammessa (inclusa la cancellazione da ogni stato).
NON modificare i file in capacity_orders/. Esegui i test e riporta i risultati.
```

Rivedete i test generati: i **valori attesi** derivano dalle regole, calcolati a mano, e non dall'output del codice?

---

## Passo D – Investigare i fallimenti (5')

1. Eseguite `python -m pytest -q` oppure il **Test Explorer** di VS Code.
2. Per ogni test fallito chiedetevi: **sbaglia il test o sbaglia il codice?** Chiedetelo anche a Copilot (Ask):

   ```text
   Il test <nome> fallisce. Confronta il valore atteso con la regola di business e con
   l'implementazione: il difetto è nel test o nel codice? Motiva citando file e righe.
   ```

3. Dal Test Explorer potete usare l'azione **"Fix Test Failure"** ([guida](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai)).
4. Confrontate il risultato con quanto segnalato dall'agent **Revisore Pricing** (Lab 1) e dalle docstring (Lab 3).

---

## Passo E – Correggere il codice, non i test (4')

Modalità **Agent**:

```text
Correggi l'implementazione in capacity_orders/ per far passare i test falliti.
Regola: non cancellare né indebolire asserzioni, non saltare test, non cambiare i valori attesi.
Poi esegui /test-changes.
```

- Controllate il diff: devono cambiare **solo** i file in `capacity_orders/`.
- Rilanciate la domanda del Lab 2 *"Quanto costa un circuito 10 Gbps Palermo–Marseille per 36 mesi?"*. Il canone è cambiato rispetto a quello annotato? Perché?

## Passo F (facoltativo) – Tracciare i bug con il GitHub MCP server

```text
Usando il GitHub MCP server, aggiorna l'issue "Lab 4 – bug trovati dai test" nel repository
OWNER/REPO (oppure crea un'issue per ciascun bug) con: descrizione,
regola violata, test che lo dimostra, correzione proposta.
```

`GitHub.com ✅ · GHE.com ✅` – [GitHub MCP server](https://github.com/github/github-mcp-server)

---

## ✅ Checklist

- [ ] Nuovi file `tests/test_pricing.py` e `tests/test_orders.py` con test parametrizzati sulle soglie.
- [ ] Tutte le transizioni ammesse e non ammesse sono coperte.
- [ ] Almeno un test fallito è stato **investigato**: sbagliava il test o il codice?
- [ ] La correzione è nel codice e nessuna asserzione è stata indebolita (`git diff tests/` mostra solo aggiunte).
- [ ] `python -m pytest -q` è tutto verde.

---

← [Lab 3 – Documentazione](03-documentazione.md) · [Indice dei lab](README.md) · [05 – Demo CLI, cloud agent, code review →](05-bonus-cli-cloud-agent-review.md)
