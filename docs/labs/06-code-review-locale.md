# Lab 06 (bonus) – Code review locale con Copilot (~15')

⏱️ circa 15 minuti, in autonomia dopo il workshop o se avanza tempo · Strumenti: VS Code (Source Control), Copilot CLI (facoltativa)

Disponibilità:
- **Copilot code review:** GA, supportata su GHE.com con data residency ([annuncio 13/04/2026](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)).
- **Review locale in IDE e CLI:** `GitHub.com ✓ · GHE.com: GA, nessuna pagina specifica`.

Fonti: [Use code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) · [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) · [VS Code smart actions](https://code.visualstudio.com/docs/editing/copilot-smart-actions)

**Obiettivo:** chiedere a Copilot una review delle modifiche **prima del commit**, in VS Code e nella CLI, e vedere come una regola in `REVIEW.md` cambia i commenti.

> 💳 **Costi.** Per la review locale in IDE il costo **non è documentato** nella pagina ufficiale.
> Il costo per review su **pull request** è nella [sezione E](#passo-e--e-sulle-pull-request-cenni).

---

## Passo A – Preparare una modifica "sbagliata" (3')

1. Partite da un working tree pulito (`git status` senza modifiche).
2. Introducete **volutamente** una conversione in virgola mobile e un arrotondamento diverso nel calcolo del canone:

=== "Python"

    In [pricing.py](../../src/python/capacity_orders/pricing.py), sostituite solo il `return` finale di `monthly_price` con:

    ```python
    return round(float(price), 2)
    ```

    Eseguite `python -m pytest -q` da `src/python`.

=== "C#"

    In [PricingService.cs](../../src/csharp/CapacityOrders/PricingService.cs), sostituite solo il `return` finale di `MonthlyPrice` con:

    ```csharp
    return (decimal)Math.Round((double)price, 2);
    ```

    Eseguite `dotnet test src/csharp/Tests`.

=== "Java"

    In [PricingService.java](../../src/java/src/main/java/workshop/PricingService.java), assegnate il prodotto di `monthlyPrice` a `BigDecimal price` invece di restituirlo. Togliete `.setScale(...)` e terminate con:

    ```java
    return BigDecimal.valueOf(Math.rint(price.doubleValue() * 100) / 100);
    ```

    Eseguite `mvn -f src/java/pom.xml test`.

**Non fate commit.** Se i test passano, la review rileva comunque il problema?

---

## Passo B – Review in VS Code (5')

`GitHub.com ✓ · GHE.com: GA, nessuna pagina specifica` – [Use code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) · [Smart actions](https://code.visualstudio.com/docs/editing/copilot-smart-actions)

**1. Review di una selezione**
- Selezionate il metodo appena modificato, poi tasto destro → **Review**.
- I commenti compaiono nel pannello **Comments** e inline nell'editor.

**2. Review delle modifiche non committate**
- Aprite **Source Control** nell'Activity Bar.
- Passate il mouse su **CHANGES** e premete il pulsante **"Copilot Code Review - Uncommitted Changes"**. Di solito ci vogliono meno di 30 secondi.
- I commenti compaiono inline e nella scheda **Problems**.
- Per ogni commento:
  - **"Apply and Go To Next"** applica il suggerimento. Le modifiche **non** vengono committate automaticamente.
  - **"Discard and Go to Next"** scarta il suggerimento.
  - Con il pollice su/giù lasciate un feedback.
- Secondo la pagina smart actions, la review delle modifiche non committate **richiede l'accesso a Copilot code review**: se il pulsante non c'è, chiedete all'amministratore.

Annotate i commenti ricevuti nella tabella del [Passo D](#passo-d--aggiungere-una-regola-e-ripetere-4).

<details><summary>Altri IDE</summary>

| IDE | Dove | GitHub.com | GHE.com |
|---|---|---|---|
| Visual Studio 17.14+ | finestra **Git Changes** → **"Review changes with Copilot"** (icona commento con sparkle) | ✓ | GA, nessuna pagina specifica |
| JetBrains | tool window **Commit** → **"Copilot: Review Code Changes"** (lente con sparkle) | ✓ | GA, nessuna pagina specifica |
| Xcode | estensione GitHub Copilot Chat 0.41.0+ → finestra chat → pulsante **Code Review** → **"Review Staged Changes"** o **"Review Unstaged Changes"** | ✓ | GA, nessuna pagina specifica |

Fonte: [Use code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)
</details>

---

## Passo C – Review nella Copilot CLI (3', facoltativo)

`GitHub.com ✓ · GHE.com: GA, nessuna pagina specifica` – [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)

Login su GHE.com: `copilot login --host https://SUBDOMAIN.ghe.com` ([fonte](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom)).

```text
copilot
> /review Concentrati su importi monetari e arrotondamenti nel file di pricing modificato
> /diff
> /rubber-duck Il mio piano è mantenere il tipo decimale fino all'arrotondamento finale: cosa mi sfugge?
```

| Comando | Cosa fa |
|---|---|
| `/review [PROMPT]` | esegue il code review agent sulle modifiche |
| `/diff` | mostra le modifiche nella directory corrente (**sperimentale**) e permette commenti riga per riga: **c** commenta, **s** riepilogo, **Enter** invia |
| `/rubber-duck [PROMPT]` | chiede un secondo parere su piani, codice e test |

---

## Passo D – Aggiungere una regola e ripetere (4')

Questi file personalizzano la review ([fonte](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)):

- `.github/copilot-instructions.md`, con regole valide per tutto il repository;
- `AGENTS.md` in root, per il contesto;
- `.github/instructions/**/*.instructions.md`, per percorso;
- `CLAUDE.md`, `GEMINI.md` e **`REVIEW.md`**.

Le skill con un nome orientato alla review (es. `.github/skills/code-review`) hanno più probabilità di essere usate dalla code review su GitHub.

1. Create `REVIEW.md` nella root, oppure aggiungete la regola al `.github/copilot-instructions.md` del Lab 1:

   ```markdown
   # Linee guida di review – sparkle-capacity-orders
   - Segnala ogni conversione da decimale a virgola mobile binaria per importi in EUR.
   ```

2. Ripetete la review delle modifiche non committate in VS Code e, se l'avete, `/review` nella CLI.
3. Confrontate i risultati:

| Aspetto | Prima della regola | Dopo la regola |
|---|---|---|
| Copilot segnala la conversione in virgola mobile? | | |
| Segnala l'arrotondamento dei valori a metà verso il pari anziché lontano dallo zero? | | |
| Distingue il tipo restituito dalla precisione persa durante il calcolo? | | |
| Cita la regola di `REVIEW.md` o delle istruzioni? | | |
| Segnala anche i valori in virgola mobile già presenti nel file? | | |

> La pagina ufficiale elenca `REVIEW.md` tra i file di personalizzazione della code review. Non dice esplicitamente se **ogni** client locale lo legge: verificatelo con questo esperimento.

---

## Passo E – E sulle pull request? (cenni)

`GitHub.com ✓ · GHE.com ✓ (GA)` – [Use code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) · [annuncio data residency](https://github.blog/changelog/2026-04-13-copilot-data-residency-in-us-eu-and-fedramp-compliance-now-available/)

- Di default la review è di tipo **"Comment"** e **non** conta come approvazione.
- Livelli di effort: **Lite**, **Balanced** (predefinito) e **Max**. **Adaptive** è in public preview, quindi su GHE.com potrebbe arrivare solo al GA.
- Costo indicativo per review su PR, in AI credits: circa **0,25 $** con Lite, **1,50 $** con Balanced e **10 $** con Max.
- Per la review **locale** in IDE il costo è **non documentato**.

Demo con PR: [05 – sezione 3](05-bonus-cli-cloud-agent-review.md#3-copilot-code-review).

---

## Passo F – Pulizia (1')

Annullate solo la modifica sperimentale, poi rilanciate i test:

=== "Python"

    ```bash
    git restore src/python/capacity_orders/pricing.py
    cd src/python
    python -m pytest -q
    ```

=== "C#"

    ```bash
    git restore src/csharp/CapacityOrders/PricingService.cs
    dotnet test src/csharp/Tests
    ```

=== "Java"

    ```bash
    git restore src/java/src/main/java/workshop/PricingService.java
    mvn -f src/java/pom.xml test
    ```

Decidete se tenere `REVIEW.md`: se lo committate, verrà usato anche dalla code review sulle PR.

## ✅ Checklist

- [ ] Review di una selezione eseguita (tasto destro → Review).
- [ ] Review delle modifiche non committate eseguita da Source Control.
- [ ] (Facoltativo) `/review` e `/diff` provati nella Copilot CLI.
- [ ] Regola sugli importi in EUR aggiunta e review ripetuta.
- [ ] Tabella di confronto compilata.
- [ ] File di pricing ripristinato e test di nuovo verdi.

---

← [05 – Demo CLI, cloud agent, code review](05-bonus-cli-cloud-agent-review.md) · [Indice dei lab](README.md)
