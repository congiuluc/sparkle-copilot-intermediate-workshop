# ADR 0001 – Repository in memoria per gli ordini di capacità

- **Stato:** Accettato
- **Data:** 2026-11-20
- **Decisori:** Team Capacity Orders

## Contesto

Il servizio `sparkle-capacity-orders` gestisce il ciclo di vita degli ordini di capacità
internazionale (DRAFT → SUBMITTED → APPROVED → PROVISIONING → ACTIVE, oppure CANCELLED).
In questa fase serve un prototipo eseguibile senza dipendenze esterne (nessun database,
nessun broker), facile da avviare in laboratorio e nei test automatici.

## Decisione

Nel progetto Python usiamo un repository **in memoria** (`InMemoryOrderRepository`) basato su dizionari.
Clienti, PoP e rotte vengono caricati all'avvio da `data/network.json`.
L'accesso ai dati passa sempre dal repository, così da poterlo sostituire in futuro
con un'implementazione persistente (es. PostgreSQL) senza modificare `OrderService`.

Anche i progetti didattici C# e Java conservano gli ordini in memoria, ma la mappa appartiene direttamente a `OrderService`. Entrambi leggono clienti e rotte dallo stesso `data/network.json`.

## Conseguenze

- ✅ Nessun database da installare; l'app Python usa solo la standard library.
- ✅ Test veloci e deterministici.
- ❌ I dati si perdono al riavvio del processo.
- ❌ Nessuna gestione della concorrenza tra più istanze del servizio.
- ➡️ Prima di andare in produzione serve un nuovo ADR per lo storage persistente.
