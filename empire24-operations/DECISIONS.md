---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-11
---

# Decision log

Il campo `Tipo` distingue decisioni vere da policy operative, target, vincoli, rischi e proposte. Gli ID restano stabili per non rompere riferimenti.

| ID | Tipo | Elemento registrato | Data | Fonte | Impatto operativo |
|---|---|---|---:|---|---|
| DEC-001 | DECISION | L'unica sede operativa del piano attuale e lo studio di Ponte San Giovanni, Perugia. | 2026-07-10 | Mandato seconda iterazione | Tutti i processi studio, accessi, booking e attrezzatura si riferiscono solo a questa sede. |
| DEC-002 | DECISION | Lo studio di Sansepolcro non fa parte del piano operativo attuale. | 2026-07-10 | Mandato seconda iterazione | Nessuna risorsa, procedura o roadmap deve essere costruita su quella sede. |
| DEC-003 | DECISION | Kamilo non fa parte dell'attuale struttura organizzativa. | 2026-07-10 | Mandato seconda iterazione | Non deve comparire in ruoli, responsabilita, interviste o matrici. |
| DEC-004 | DECISION | Santos e socio operativo e fondatore. | 2026-07-10 | Mandato seconda iterazione | Mantiene responsabilita strategiche e qualita finale. |
| DEC-005 | DECISION | Flavio e socio operativo. | 2026-07-10 | Mandato seconda iterazione | Il suo potere operativo e decisionale va definito con intervista e decision rights. |
| DEC-006 | DECISION | Gianchy e una persona chiave. | 2026-07-10 | Mandato seconda iterazione | Deve essere intervistato prima di assegnare responsabilita. |
| DEC-007 | DECISION | Rigbo e artista e persona chiave. | 2026-07-10 | Mandato seconda iterazione | Va valutato sia come artista sia come possibile collaboratore operativo. |
| DEC-008 | DECISION | Ivory e artista e persona chiave. | 2026-07-10 | Mandato seconda iterazione | Va valutato sia come artista sia come possibile collaboratore operativo. |
| DEC-009 | DECISION | Spleen e una persona chiave. | 2026-07-10 | Mandato seconda iterazione | Deve essere intervistato prima di assegnare responsabilita. |
| DEC-010 | OPERATING_POLICY | Rigbo e Ivory non devono approvare direttamente il proprio lavoro senza controllo esterno quando sono coinvolti label, budget, metadata, diritti o release. | 2026-07-10 | Mandato seconda iterazione | Riduce conflitti fra ruolo artistico e operativo. |
| DEC-011 | DECISION | Non verra sviluppata una web app prima della validazione dei processi. | 2026-07-10 | Mandato seconda iterazione | Priorita a processi, dati, ruoli e strumenti no-code/minimi. |
| DEC-012 | OPERATING_POLICY | I ruoli non verranno assegnati definitivamente prima delle interviste individuali. | 2026-07-10 | Mandato seconda iterazione | Tutti gli owner non confermati restano `TO_VALIDATE`, `FOUNDER_OBSERVATION` o `PROPOSED`. |
| DEC-013 | OPERATING_POLICY | `tools/generate_docs.py` non deve essere eseguito per rigenerare la documentazione senza backup o commit preventivo. | 2026-07-10 | Audit seconda iterazione | Il generatore e disattivato di default per evitare sovrascritture. |
| DEC-014 | CAPACITY_CONSTRAINT | Capacita sessioni iniziale: sessione media 2h, massimo 2 sessioni/giorno, capacita teorica 10 sessioni/settimana. | 2026-07-11 | Intervista Santos | 10 sessioni e piena capacita, non obiettivo minimo. |
| DEC-015 | TARGET | Obiettivo sessioni: 5 sessioni/settimana iniziali, 8 sessioni/settimana sfidanti, 10 sessioni/settimana come piena capacita. | 2026-07-11 | Correzione Santos | Evita pianificazione al 100% della capacita fin dall'apertura. |
| DEC-016 | TARGET | Obiettivo economico settimanale iniziale: 500 euro di incasso complessivo, ottenibile attraverso registrazioni, mix/master, produzioni o servizi combinati. | 2026-07-11 | Intervista Santos | KPI economico separato dal numero sessioni. |
| DEC-017 | CAPACITY_CONSTRAINT | Santos ha 33h/settimana complessive sostenibili, almeno 5h protette per attivita artistica e necessita di delega quando lo studio arriva a 8-10 sessioni/settimana. | 2026-07-11 | Intervista Santos | La delega diventa P0 se cresce il carico clienti. |
| DEC-018 | OPERATING_POLICY | Almeno 5h/settimana restano protette per attivita artistica personale di Santos. | 2026-07-11 | Intervista Santos | Evita che l'operativita consumi completamente il ruolo artistico. |
| DEC-019 | TARGET | Target apertura minima vendibile: 1 agosto 2026. | 2026-07-11 | Correzione Santos | Target non garantito; lo stato a rischio e gestito nel risk register. |
| DEC-020 | OPERATING_POLICY | Minimo studio vendibile: main room funzionante, booth/regia utilizzabili per servizi offerti, audio/registrazione testati, sicurezza/accessi, ordine/pulizia, esperienza cliente, materiale foto/video, booking/incasso attivi. | 2026-07-11 | Correzione Santos | Se manca requisito critico, rinvio o soft opening limitato. |
| DEC-021 | OPERATING_POLICY | Prezzi iniziali: registrazione 2h 50 euro; mix/master 50-100 euro con 2-4 giorni consegna; produzione custom da 100 euro. | 2026-07-11 | Intervista Santos | Aggiorna pricing placeholder. |
| DEC-022 | OPERATING_POLICY | Pagamento completo a fine sessione e prima della consegna file; contanti come metodo iniziale; fiscalita secondo commercialista. | 2026-07-11 | Intervista Santos | Registro incassi obbligatorio, nessuna procedura fiscale definitiva senza professionista. |
| DEC-023 | OPERATING_POLICY | Google Sheets e lo strumento iniziale, con due aree distinte: operativo/commerciale ed economico/cassa. | 2026-07-11 | Correzione Santos | Evita confusione fra lead, sessioni, pagamenti e fondo. |
| DEC-024 | PROPOSAL | Aruba Drive e candidato archivio operativo P0; approvazione subordinata a verifica tecnica, permessi, recupero file, versionamento e backup secondario. | 2026-07-11 | Correzione Santos | Non trattare Aruba Drive come strumento definitivamente approvato. |
| DEC-025 | OPERATING_POLICY | Entro 14 giorni organizzare prima progetti attivi, brani in uscita, lavori clienti non consegnati, master e documenti artisti attivi. | 2026-07-11 | Correzione Santos | Il catalogo storico passa a fase successiva. |
| DEC-026 | TARGET | Obiettivi 90 giorni: 3.000 euro di cassa finale minima e 5.000 euro di cassa finale desiderata; verifica richiesta mediante cash flow. | 2026-07-11 | Correzione Santos | Non sono forecast garantiti; richiedono modello cash flow separato. |
| DEC-027 | OPERATING_POLICY | Fondo cassa: accantonamento gestionale iniziale 25% su ogni incasso, revisionato dopo il primo mese. | 2026-07-11 | Intervista Santos | Distinguere accantonamento teorico, utilizzi e saldo reale. |
| DEC-028 | OPERATING_POLICY | Il fondo cassa puo essere usato per emergenze o spese approvate da Santos e Flavio. | 2026-07-11 | Correzione Santos | Non trattarlo come sempre indisponibile. |
| DEC-029 | OPERATING_POLICY | Nessun compenso fisso collaboratori prima di liquidita stabile; possibili compensi occasionali caso per caso su lavori portati/eseguiti. | 2026-07-11 | Intervista Santos | Da registrare e approvare singolarmente. |
| DEC-030 | TARGET | Soglia di stabilita per valutare compensi fissi: 10.000 euro di fondo cassa minimo. | 2026-07-11 | Intervista Santos | Prima della soglia solo compensi occasionali. |
| DEC-031 | OPERATING_POLICY | Contenuti: 7 short/settimana significa 7 contenuti verticali originali principali, adattabili su piu piattaforme. | 2026-07-11 | Correzione Santos | Non contare ogni repost multipiattaforma come contenuto nuovo. |
| DEC-032 | OPERATING_POLICY | Priorita canali prima fase: Instagram, TikTok, YouTube Shorts; Twitch e Kick secondari dopo stabilizzazione short-form. | 2026-07-11 | Correzione Santos | Concentra lo sforzo su canali adatti all'acquisizione iniziale. |
| DEC-033 | OPERATING_POLICY | Budget ads primi 30 giorni: 100-200 euro, a tranche settimanali piccole, approvazione Santos + Flavio, target Perugia/Ponte San Giovanni e dintorni. | 2026-07-11 | Intervista Santos | Ads come supporto alla promozione organica. |
| DEC-034 | OPERATING_POLICY | Fase prezzi test per 90 giorni: offerta adattabile alla richiesta cliente; dopo 90 giorni listino pubblico e listino interno. | 2026-07-11 | Intervista Santos | Raccogliere dati prima di stabilizzare prezzi. |
