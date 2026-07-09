---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-10
---

# Schema dati - people

## Identificativo univoco
`person_id`

## Campi obbligatori
- `person_id`
- `name`
- `known_role`
- `proposed_role`
- `weekly_availability`
- `confidentiality`

## Relazioni
Da collegare agli schemi correlati quando i dati sono disponibili. Usare ID, non nomi liberi, quando possibile.

## Validazione
- ID unico.
- Owner obbligatorio.
- Stato da lista controllata.
- Date in formato YYYY-MM-DD.
- Dati sensibili fuori Git, con solo riferimento protetto.

## Proprietario dato
Owner operativo della funzione.

## Frequenza aggiornamento
Ogni evento o revisione settimanale/mensile secondo processo.

## Riservatezza
Classificare come pubblico, interno, riservato, finanziario, contrattuale o personale.
