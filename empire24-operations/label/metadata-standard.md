---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-10
---

# Metadata standard

## Campi obbligatori
catalog_id, title, version, primary_artist, featured_artists, producer, authors, composers, splits, master_owner, status, explicit, language, genre, bpm, key, responsible, last_modified.

## Regole
- Non usare abbreviazioni non spiegate.
- Ogni split deve sommare a 100%.
- ISRC e UPC non vanno inventati: lasciarli vuoti finche non sono assegnati.
- Explicit deve essere `yes`, `no` o `unknown`.
- Link asset devono puntare a cartelle protette, non pubbliche, quando contengono file riservati.

## Controlli qualita
- Titoli coerenti.
- Credits confermati.
- File master presente.
- Artwork presente.
- Contratti o autorizzazioni collegati se necessari.
