---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-11
---

# Payment control

## Scopo

Controllo interno di incassi, crediti, consegne e cassa. Non sostituisce contabilita fiscale ufficiale.

## Regole confermate

`CONFIRMED`: il pagamento e richiesto a fine sessione e prima della consegna dei file.

`CONFIRMED`: il contante e il metodo iniziale previsto.

`CONFIRMED`: ogni incasso deve essere registrato.

`EXTERNAL_REQUIRED`: gestione fiscale e documentazione seguono le indicazioni del commercialista. Non creare procedure fiscali definitive senza validazione professionale.

## Registro economico e cassa

Il registro economico deve essere separato dal registro operativo/commerciale, anche se entrambi sono in Google Sheets.

Campi minimi:
- data;
- cliente/artista;
- servizio;
- importo proposto;
- importo accettato;
- metodo pagamento;
- stato pagato/non pagato;
- file consegnati si/no;
- quota teorica fondo 25%;
- eventuale utilizzo fondo;
- saldo fondo;
- note;
- riferimento fiscale futuro.

## Controlli

- Santos e owner iniziale del registro economico.
- Flavio puo intervenire in urgenza.
- Il supporto AI puo aiutare a ordinare e analizzare, ma non sostituisce verifica manuale dei dati.
- Report settimanale: incassi, spese, fondo, lavori chiusi, lavori da incassare.
- Controllo mensile: prezzi, sconti, spese, compensi occasionali, priorita mese successivo.
