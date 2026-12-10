# Contribuire

Grazie per aiutarci a migliorare il materiale del workshop **GitHub Copilot Intermediate**!

## Segnalare un errore in un lab

1. Controllate prima la [FAQ](docs/materiali/faq.md): alcuni problemi, come i test che falliscono nel Lab 4, sono **previsti**.
2. Aprite un'issue con il modello **Problema in un lab** e indicate:
   - lab e passo (es. *Lab 2, Passo C, punto 4*);
   - cosa vi aspettavate e cosa è successo (messaggio d'errore, output);
   - piattaforma (GHE.com o GitHub.com) e ambiente (sistema operativo, VS Code, Python, macchina ponte o devcontainer).
3. Per una domanda generica usate il modello **Domanda**.

⚠️ Non incollate **mai** token, password, URL interni riservati o dati dei clienti, né nelle issue né nelle PR.

## Proporre una modifica

1. Create un branch (`git switch -c fix/<descrizione-breve>`).
2. Modificate i file. Mantenete l'**italiano** e il formato Markdown.
3. Per ogni funzionalità o policy citata:
   - indicate la disponibilità su **GitHub.com** e **GHE.com** (data residency), oppure scrivete "non documentato";
   - mettete il link alla documentazione ufficiale (docs.github.com, code.visualstudio.com, learn.microsoft.com).
   Non aggiungete fatti che non trovate nelle [fonti verificate](docs/materiali/fonti-verificate.md) senza aggiornare anche quelle.
4. Per i link al repository usate quello corrente (`congiuluc/sparkle-copilot-intermediate-workshop`). Per la vostra enterprise usate il segnaposto `SUBDOMAIN`, e `OWNER/REPO` solo per la copia dei partecipanti su GHE.com: mai valori reali.
5. Eseguite le verifiche:

   ```bash
   ./scripts/check.sh              # Python >= 3.11 e test di src/python
   dotnet test src/csharp/Tests
   mvn -f src/java/pom.xml test
   python scripts/check_links.py   # link relativi nei Markdown
   ```

6. Aprite una PR e compilate la checklist del template.

## Cosa NON modificare

Il codice in `src/python/capacity_orders/`, `src/csharp/` e `src/java/` contiene **volutamente** lacune e comportamenti scorretti che i partecipanti devono scoprire nei lab (documentazione mancante, convenzioni incoerenti, regole di business non rispettate).
**Non correggeteli** nel branch principale di questo repository e non aggiungete test che li rivelano: rovinereste gli esercizi.
Se pensate di aver trovato un difetto **non** previsto, segnalatelo con un'issue senza pubblicare la correzione.

## Codice di condotta

Partecipando accettate il [codice di condotta](CODE_OF_CONDUCT.md).
