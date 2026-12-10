# Lab 4 – Test con Copilot (25')

⏱️ 17:15 – 17:40 · Modalità: Chat **Ask** → **Agent** in VS Code · Test Explorer di VS Code

`GitHub.com ✅ · GHE.com ✅ (GA)`: Chat e agent mode sono GA con data residency
([annuncio](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)).
Guida di riferimento: [Test code with AI (VS Code)](https://code.visualstudio.com/docs/agents/guides/test-code-with-ai)

**Obiettivo:** portare la copertura di `PricingService` e `OrderService` dagli "smoke test" ai test di comportamento, e lasciare che i test **trovino problemi reali**.
I test iniziali coprono solo alcuni casi semplici; i [test MCP](../../src/python/tests/test_mcp_server.py) coprono il server condiviso, non gli altri progetti. Forse il codice non rispetta tutte le regole di business documentate… scopritelo voi.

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

=== "Python"

    Aprite [test_smoke.py](../../src/python/tests/test_smoke.py) e `src/python/pyproject.toml`. Per i nuovi casi create `src/python/tests/test_pricing.py` e `src/python/tests/test_orders.py`; usate `pytest.mark.parametrize` e `Decimal`. Comando, da `src/python`: `python -m pytest -q`.

=== "C#"

    Aprite [SmokeTests.cs](../../src/csharp/Tests/SmokeTests.cs) e `src/csharp/Tests/Tests.csproj`. Per i nuovi casi create `PricingTests.cs` e `OrderTests.cs` nella stessa directory; usate `[Theory]`, `[InlineData]` e `decimal` per gli importi attesi. Comando: `dotnet test src/csharp/Tests`.

=== "Java"

    Aprite [SmokeTest.java](../../src/java/src/test/java/workshop/SmokeTest.java) e `src/java/pom.xml`. Per i nuovi casi create `PricingTest.java` e `OrderTest.java` nello stesso package di test; usate `@ParameterizedTest`, `@CsvSource` e `BigDecimal`. Comando: `mvn -f src/java/pom.xml test`.

```text
Analizza i test e la configurazione del progetto selezionato: come sono organizzati, come si eseguono,
quali comportamenti di PricingService e OrderService NON sono coperti?
```

---

## Passo B – Definire il comportamento atteso (4')

Prima di generare i test, fate scrivere le regole **dalla fonte**, non dal codice che le implementa:

```text
Elenca le regole di business di pricing e del workflow degli ordini come sono dichiarate
nei commenti e nelle regole del progetto: soglie di volume, sconti per durata, banda massima,
fido del cliente e tabella delle transizioni. Per ogni regola proponi i valori di confine da testare.
```

🔎 **Suggerimenti:** provate i **limiti esatti** dei tier di sconto (sotto, sopra ed *esattamente* sulla soglia). Provate anche **tutte** le transizioni di stato, comprese quelle che **non** devono essere permesse.

---

## Passo C – Generare i test senza toccare l'implementazione (8')

Modalità **Agent**. Le istruzioni `tests.instructions.md` del Lab 1 si applicano ai file che corrispondono al glob del vostro percorso.

```text
Crea i due file di test indicati nella scheda con test di comportamento basati sulle regole
del passo precedente: parametrizza le soglie, verifica gli importi con il tipo decimale del progetto,
copri ogni transizione ammessa e non ammessa (inclusa la cancellazione da ogni stato).
NON modificare l'implementazione. Esegui i test del progetto e riporta i risultati.
```

Rivedete i test generati: i **valori attesi** derivano dalle regole, calcolati a mano, e non dall'output del codice?

---

## Passo D – Investigare i fallimenti (5')

1. Eseguite il comando della scheda oppure usate il **Test Explorer** di VS Code.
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
Correggi l'implementazione del solo progetto selezionato per far passare i test falliti.
Regola: non cancellare né indebolire asserzioni, non saltare test, non cambiare i valori attesi.
Poi esegui /test-changes.
```

- Controllate il diff: in questo passo devono cambiare **solo** i sorgenti del progetto scelto.
- Ripetete il preventivo da terminale della vostra scheda del [Lab 2](02-mcp.md) e confrontatelo con quello annotato. Chiedete di nuovo il preventivo via MCP: il server usa l'implementazione Python, quindi non vedrà le correzioni C# o Java. Se avete modificato Python, riavviate il server prima del confronto.

## Passo F (facoltativo) – Tracciare i bug con il GitHub MCP server

```text
Usando il GitHub MCP server, aggiorna l'issue "Lab 4 – bug trovati dai test" nel repository
congiuluc/sparkle-copilot-intermediate-workshop (o nella vostra copia; oppure crea un'issue per ciascun bug) con: descrizione,
regola violata, test che lo dimostra, correzione proposta.
```

`GitHub.com ✅ · GHE.com ✅` – [GitHub MCP server](https://github.com/github/github-mcp-server)

---

## ✅ Checklist

- [ ] Due nuovi file di test per pricing e ordini con casi parametrizzati sulle soglie.
- [ ] Tutte le transizioni ammesse e non ammesse sono coperte.
- [ ] Almeno un test fallito è stato **investigato**: sbagliava il test o il codice?
- [ ] La correzione è nel codice e il diff dei test non indebolisce alcuna asserzione.
- [ ] Tutti i test del progetto scelto sono verdi.

---

← [Lab 3 – Documentazione](03-documentazione.md) · [Indice dei lab](README.md) · [05 – Demo CLI, cloud agent, code review →](05-bonus-cli-cloud-agent-review.md)
