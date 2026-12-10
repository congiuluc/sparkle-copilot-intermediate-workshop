# Lab 1 – Personalizzare GitHub Copilot (40')

⏱️ 15:35 – 16:15 · Modalità: VS Code, vista Chat (Ask / Plan / Agent) · Repository: la vostra copia (`OWNER/REPO`) con l'app `sparkle-capacity-orders`

`GitHub.com ✅ · GHE.com ✅ (GA)` per le custom instructions in VS Code. Lo stato GA/preview di custom agent e skill **non è documentato**: verificatelo sulle pagine VS Code collegate.
Regola: con data residency su GHE.com funzionano tutte le funzionalità GA ([fonte](https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/github-copilot-with-data-residency)).

**Obiettivo:** vedere come istruzioni, custom agent e skill cambiano in modo visibile il codice generato da Copilot.
Il repository ha convenzioni volutamente incoerenti: `float` e `Decimal` mescolati per gli importi, type hint solo in parte, messaggi d'errore in inglese.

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

3. **Osservate e annotate**, senza giudicare: il tipo usato per gli importi (`float` o `Decimal`?), la presenza dei type hint, la lingua dei messaggi d'errore ed eventuali test aggiunti.
4. Annullate le modifiche (`git restore .` oppure i comandi di annullamento della Chat) per ripartire puliti.

---

## Passo B – Istruzioni di repository: `.github/copilot-instructions.md` (8')

`GitHub.com ✅ · GHE.com ✅ (GA)` – [How-to](https://docs.github.com/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) · [VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)

1. Fatevi aiutare da Copilot a scrivere una bozza (modalità **Agent**):

   ```text
   Analizza il repository e crea .github/copilot-instructions.md con: breve contesto del dominio,
   comandi di build e test, e queste convenzioni obbligatorie:
   - importi monetari sempre decimal.Decimal (mai float), arrotondati a 2 decimali con ROUND_HALF_UP;
   - type hint su tutte le funzioni e i metodi, incluso il tipo di ritorno;
   - messaggi di errore in italiano, identificatori in inglese;
   - test con pytest, eseguiti con `python -m pytest -q`.
   Massimo 40 righe, frasi brevi e verificabili.
   ```

   > In alternativa la Copilot CLI ha il comando `/init` ([CLI command reference](https://docs.github.com/en/copilot/reference/cli-command-reference)): verificate cosa genera nella vostra versione.

2. **Rileggete** il file e togliete ciò che non è vero o non è verificabile. Deve contenere almeno le 4 regole sopra.
3. Ripetete **lo stesso prompt del Passo A** in una nuova sessione di chat.
4. Nella risposta controllate i riferimenti usati: il file di istruzioni deve comparire tra i riferimenti o nel contesto.

---

## Passo C – Istruzioni per percorso: `tests.instructions.md` (5')

`GitHub.com ✅ (solo cloud agent e code review) · GHE.com ✅ (GA)` – [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) · [VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)

Create `.github/instructions/tests.instructions.md`:

```markdown
---
applyTo: 'tests/**/*.py'
---
# Python tests
* Se esiste `tests/conftest.py`, riusa le sue fixture invece di duplicare il setup.
* Nomina i test `test_<behavior>_<condition>`.
* Usa `pytest.mark.parametrize` per i casi limite (soglie, valori di confine).
* Dopo aver modificato un test esegui `python -m pytest <test-file>`.
* Non cancellare né indebolire asserzioni, non saltare test e non cambiare i valori attesi solo per farli passare.
```

Facoltativo: `excludeAgent: "code-review"` oppure `excludeAgent: "cloud-agent"` nel frontmatter esclude uno dei due agent.

Prova: `Aggiungi un test per PricingService.term_discount con durata 24 mesi`. Il test segue le convenzioni?

---

## Passo D – Alternativa: `AGENTS.md` (3', lettura)

`GitHub.com ✅ · GHE.com ✅ (GA)` – [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support)

`AGENTS.md` può stare in qualunque cartella e vale il file **più vicino** al codice su cui si lavora. In alternativa è supportato **un solo** `CLAUDE.md` o `GEMINI.md` nella root.
È utile se il team usa più strumenti di AI. Esempio: un `capacity_orders/AGENTS.md` con regole specifiche del package.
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
- uso di Decimal per gli importi e arrotondamenti;
- confini degli scaglioni di sconto (volume e durata);
- transizioni di stato degli ordini rispetto a ALLOWED_TRANSITIONS in models.py;
- test mancanti per i casi limite.
Rispondi in italiano con una tabella: file, riga, problema, gravità, suggerimento.
```

Selezionate **Revisore Pricing** dal selettore degli agent e chiedete: `Rivedi capacity_orders/pricing.py`.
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
1. Run them using the test commands documented in this repository (`python -m pytest -q`).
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
| Type hint | | |
| Lingua dei messaggi d'errore | | |
| Test aggiunti / convenzioni dei test | | |
| Il file di istruzioni compare tra i riferimenti? | | |

## ✅ Checklist di verifica

- [ ] `.github/copilot-instructions.md` esiste, è breve e contiene le 4 regole.
- [ ] `.github/instructions/tests.instructions.md` ha `applyTo: 'tests/**/*.py'`.
- [ ] L'agent **Revisore Pricing** compare nel selettore e non modifica file.
- [ ] `/test-changes` esegue `python -m pytest` e riporta i risultati.
- [ ] Dopo le istruzioni il codice generato usa `Decimal`, type hint e messaggi in italiano.
- [ ] Nessun prompt file nuovo: gli eventuali `.prompt.md` sono stati convertiti in skill.
- [ ] Le personalizzazioni sono committate sulla vostra copia del repository su GHE.com: le userà anche il cloud agent nella demo finale.

---

← [00 – Setup](00-setup.md) · [Indice dei lab](README.md) · [Lab 2 – MCP →](02-mcp.md)
