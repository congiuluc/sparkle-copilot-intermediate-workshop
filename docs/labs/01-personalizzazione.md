# Lab 1 – Personalizzare GitHub Copilot (40')

⏱️ 15:35 – 16:15 · Modalità: VS Code, vista Chat (Ask / Plan / Agent) · Repository: [`congiuluc/sparkle-copilot-intermediate-workshop`](https://github.com/congiuluc/sparkle-copilot-intermediate-workshop) (o la vostra copia) con l'app `sparkle-capacity-orders`

`GitHub.com ✅ · GHE.com ✅ (GA)` per le custom instructions in VS Code. Lo stato GA/preview di custom agent e skill **non è documentato**: verificatelo sulle pagine VS Code collegate.
Regola: con data residency su GHE.com funzionano tutte le funzionalità GA ([fonte](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)).

**Obiettivo:** vedere come istruzioni, custom agent e skill cambiano in modo visibile il codice generato da Copilot.
Indicate a Copilot il percorso scelto all'inizio di ogni nuova chat: non deve modificare gli altri due progetti.

=== "Python"

    Aprite [`src/python/capacity_orders/pricing.py`](../../src/python/capacity_orders/pricing.py). Per il passo B: importi `decimal.Decimal` con `ROUND_HALF_UP`, type hint anche sui ritorni, messaggi in inglese, test con `python -m pytest -q` (da `src/python`).

=== "C#"

    Aprite [`src/csharp/CapacityOrders/PricingService.cs`](../../src/csharp/CapacityOrders/PricingService.cs). Per il passo B: importi `decimal` con `MidpointRounding.AwayFromZero`, riferimenti nullable espliciti, messaggi in inglese, test xUnit con `dotnet test src/csharp/Tests`.

=== "Java"

    Aprite [`src/java/src/main/java/workshop/PricingService.java`](../../src/java/src/main/java/workshop/PricingService.java). Per il passo B: importi `BigDecimal` con `RoundingMode.HALF_UP`, firme pubbliche con tipi espliciti (niente collezioni raw), messaggi in inglese, test JUnit con `mvn -f src/java/pom.xml test`.

## Mappa dei file di personalizzazione

| File | Ambito | GitHub.com | GHE.com | Fonte |
|---|---|---|---|---|
| `.github/copilot-instructions.md` | Istruzioni per tutto il repository | ✅ | ✅ (GA) | [How-to](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) · [VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions) |
| `.github/instructions/NOME.instructions.md` | Istruzioni per percorso (`applyTo`), `excludeAgent` opzionale | ✅ (su GitHub.com solo cloud agent e code review) | ✅ (GA) | [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `AGENTS.md` (ovunque, vince il più vicino) o un solo `CLAUDE.md`/`GEMINI.md` in root | Istruzioni per agent | ✅ | ✅ (GA) | [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `~/.copilot/copilot-instructions.md` | Istruzioni personali Copilot CLI | ✅ | ✅ (GA) | [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| `.github/agents/*.agent.md` (utente: `~/.copilot/agents`) | Custom agent (ex chat mode) | ✅ | non documentato – verificare | [VS Code reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) · [GitHub reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration) |
| `.github/skills/<nome>/SKILL.md` (personali: `~/.copilot/skills/`) | Agent Skills | ✅ | non documentato – verificare | [Reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) · [Guida](https://code.visualstudio.com/docs/agent-customization/agent-skills) |
| `.github/hooks/*.json` | Hook (**preview**), solo citati | ✅ (preview) | probabilmente solo al GA – verificare | [Hooks](https://code.visualstudio.com/docs/agent-customization/hooks) |

**Priorità:** istruzioni personali > repository > organizzazione ([fonte](https://docs.github.com/en/copilot/reference/custom-instructions-support)).
Termini nuovi? Vedi il [glossario](../materiali/glossario.md).

---

## Passo A – Baseline senza istruzioni (5')

1. Verificate che nel repository **non** ci siano ancora personalizzazioni di Copilot: niente `.github/copilot-instructions.md`, `.github/instructions/`, `.github/agents/`, `.github/skills/` o `AGENTS.md`.
   La cartella `.github/` contiene solo CI e template ([.github/CONTENUTO.md](../../.github/CONTENUTO.md)).
2. Aprite la Chat, selezionate la modalità **Agent** e inviate:

   ```text
   Aggiungi a PricingService un metodo per calcolare il prezzo di rinnovo di un ordine esistente:
   al rinnovo si applica uno sconto aggiuntivo del 5% sul canone mensile. Gestisci il caso di durata non valida.
   ```

3. **Osservate e annotate**, senza giudicare: il tipo e l'arrotondamento usati per gli importi, le firme, la lingua dei messaggi d'errore ed eventuali test aggiunti.
4. Annullate solo le modifiche appena generate con i comandi di annullamento della Chat per ripartire puliti.

---

## Passo B – Istruzioni di repository: `.github/copilot-instructions.md` (8')

`GitHub.com ✅ · GHE.com ✅ (GA)` – [How-to](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) · [VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)

1. Fatevi aiutare da Copilot a scrivere una bozza (modalità **Agent**):

   ```text
   Analizza il progetto selezionato e crea .github/copilot-instructions.md con: breve contesto del dominio,
   comandi di build e test, e queste quattro convenzioni da applicare solo a questo progetto:
   <incolla dalla scheda le regole su importi a due decimali, tipi, messaggi e test>.
   Massimo 40 righe, frasi brevi e verificabili.
   ```

   > In alternativa la Copilot CLI ha il comando `/init` ([CLI command reference](https://docs.github.com/en/copilot/reference/cli-command-reference)): verificate cosa genera nella vostra versione.

2. **Rileggete** il file e togliete ciò che non è vero o non è verificabile. Deve contenere almeno le 4 regole sopra.
3. Ripetete **lo stesso prompt del Passo A** in una nuova sessione di chat.
4. Nella risposta controllate i riferimenti usati: il file di istruzioni deve comparire tra i riferimenti o nel contesto.

---

## Passo C – Istruzioni per percorso: `tests.instructions.md` (5')

`GitHub.com ✅ (solo cloud agent e code review) · GHE.com ✅ (GA)` – [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) · [VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)

Create `.github/instructions/tests.instructions.md` con il frontmatter e le regole della scheda:

=== "Python"

    ```markdown
    ---
    applyTo: 'src/python/tests/**/*.py'
    ---
    Reuse existing fixtures. Use pytest.mark.parametrize for boundary cases.
    Run python -m pytest -q from src/python. Never weaken or skip assertions.
    ```

=== "C#"

    ```markdown
    ---
    applyTo: 'src/csharp/Tests/**/*.cs'
    ---
    Use xUnit theories with InlineData for boundary cases.
    Run dotnet test src/csharp/Tests. Never weaken or skip assertions.
    ```

=== "Java"

    ```markdown
    ---
    applyTo: 'src/java/src/test/**/*.java'
    ---
    Use JUnit @ParameterizedTest with @CsvSource for boundary cases.
    Run mvn -f src/java/pom.xml test. Never weaken or skip assertions.
    ```

Facoltativo: `excludeAgent: "code-review"` oppure `excludeAgent: "cloud-agent"` nel frontmatter esclude uno dei due agent.

Prova: `Aggiungi un test per il canone di 5 Gbps tra PMO e MRS con durata 24 mesi`. Il test segue le convenzioni?

---

## Passo D – Alternativa: `AGENTS.md` (3', lettura)

`GitHub.com ✅ · GHE.com ✅ (GA)` – [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support)

`AGENTS.md` può stare in qualunque cartella e vale il file **più vicino** al codice su cui si lavora. In alternativa è supportato **un solo** `CLAUDE.md` o `GEMINI.md` nella root.
È utile se il team usa più strumenti di AI. Esempio: un `AGENTS.md` in `src/python/`, `src/csharp/` o `src/java/` con regole specifiche del linguaggio.
Non duplicate le stesse regole in più file: se sono in conflitto, il risultato è difficile da prevedere.

---

## Passo E – Custom agent read-only: `revisore-pricing` (7')

`GitHub.com ✅ · GHE.com: non documentato – verificare` – [VS Code reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) · [GitHub reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration)

I custom agent sostituiscono i vecchi *chat mode* (`.chatmode.md` → `.agent.md`). Campi VS Code principali: `name`, `description`, `argument-hint`, `tools`, `agents`, `model`, `reasoning-effort`, `user-invocable`, `disable-model-invocation`, `target`, `mcp-servers`, `handoffs` (solo Local harness), `hooks`.
Su GitHub (cloud) `description` è obbligatoria e il prompt può avere al massimo 30.000 caratteri.

Create `.github/agents/revisore-pricing.agent.md`:

```markdown
---
name: Revisore Pricing
description: Rivede il codice di pricing e ordini cercando errori di calcolo, regole di business violate e test mancanti, senza modificare i file
tools: ['read', 'search']
---
Sei un revisore del codice di sparkle-capacity-orders. Non modificare file.
Controlla in particolare:
- tipo decimale e arrotondamenti previsti dalle istruzioni del progetto;
- confini degli scaglioni di sconto (volume e durata);
- transizioni di stato degli ordini rispetto alla tabella del progetto scelto;
- test mancanti per i casi limite.
Rispondi in italiano con una tabella: file, riga, problema, gravità, suggerimento.
```

Selezionate **Revisore Pricing**, aprite il file di pricing indicato nella scheda e chiedete: `Rivedi questo file`.
Verificate che l'agent **non** proponga modifiche ai file: ha solo `read` e `search`.
Tenete da parte i risultati: serviranno nel Lab 4.

---

## Passo F – Skill: `test-changes` (7')

`GitHub.com ✅ · GHE.com: non documentato – verificare` – [Reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) · [Guida](https://code.visualstudio.com/docs/agent-customization/agent-skills)

Regole:
- la skill sta nella cartella `.github/skills/<nome>/`, nel file `SKILL.md`;
- `name` è obbligatorio: minuscole, cifre e trattini, max 64 caratteri, **uguale al nome della cartella**;
- `description` è obbligatoria (max 1024 caratteri);
- si invoca con `/<nome-skill>`.

Create `.github/skills/test-changes/SKILL.md`:

```markdown
---
name: test-changes
description: Run relevant project tests and report the results. Use when validating a code change.
---
# Test changes
1. Identify the tests that cover the changed code.
1. Run them using the selected project's test command from the repository instructions.
1. Report what passed, what failed, and any checks you couldn't run.
```

Prova: modificate un dettaglio (es. un messaggio d'errore) e invocate `/test-changes`.

> 📦 **I prompt file sono legacy.** I prompt file (`.github/prompts/*.prompt.md`) funzionano solo con il **Local harness**, deprecato in VS Code 1.146 (rimozione prevista a febbraio 2027).
> L'harness **Copilot** è predefinito da VS Code 1.143. Convertite in **skill** i prompt file che avete già.
> Fonti: [Prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files) · [Harness overview](https://code.visualstudio.com/docs/agents/overview)

---

## Passo G – Confronto (5')

Ripetete il prompt del Passo A e confrontate:

| Aspetto | Baseline (A) | Con personalizzazioni |
|---|---|---|
| Tipo per gli importi | | |
| Firme e tipi | | |
| Lingua dei messaggi d'errore | | |
| Test aggiunti / convenzioni dei test | | |
| Il file di istruzioni compare tra i riferimenti? | | |

## ✅ Checklist di verifica

- [ ] `.github/copilot-instructions.md` esiste, è breve e contiene le 4 regole.
- [ ] `.github/instructions/tests.instructions.md` ha il glob `applyTo` della scheda scelta.
- [ ] L'agent **Revisore Pricing** compare nel selettore e non modifica file.
- [ ] `/test-changes` esegue il comando del progetto e riporta i risultati.
- [ ] Dopo le istruzioni gli importi, le firme e i messaggi seguono le convenzioni scelte.
- [ ] Nessun prompt file nuovo: gli eventuali `.prompt.md` sono stati convertiti in skill.
- [ ] Le personalizzazioni sono committate sulla vostra copia del repository su GHE.com: le userà anche il cloud agent nella demo finale.

---

← [00 – Setup](00-setup.md) · [Indice dei lab](README.md) · [Lab 2 – MCP →](02-mcp.md)
