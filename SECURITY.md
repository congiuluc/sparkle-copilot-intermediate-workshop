# Sicurezza

Questo repository contiene **codice didattico** per un workshop: non è destinato alla produzione.
Le lacune e i comportamenti scorretti voluti (es. regole di business non rispettate) fanno parte degli esercizi e **non** sono vulnerabilità da segnalare.

## Segnalare un problema di sicurezza

Se trovate un vero problema di sicurezza, ad esempio un segreto committato per errore o uno script che espone dati:

1. **Non** aprite un'issue pubblica e non pubblicate dettagli nelle PR.
2. Contattate in privato il proprietario del repository o il facilitatore del workshop.
3. Indicate file, commit e una breve descrizione dell'impatto.

## Buone pratiche per i partecipanti

- Non committate token, password o file `.env`: sono già esclusi in [.gitignore](.gitignore).
- In `.mcp.json` e nelle impostazioni non inserite segreti in chiaro. Per il cloud agent usate i secret con prefisso `COPILOT_MCP_` ([doc](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers); GitHub.com ✓ · GHE.com ✓ GA).
- Leggete i parametri prima di approvare una chiamata a un tool MCP ([Lab 2](docs/labs/02-mcp.md)).
