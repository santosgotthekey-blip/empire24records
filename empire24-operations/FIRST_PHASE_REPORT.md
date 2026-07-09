---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-11
---

# Report sintetico prima esecuzione

## File creati
Creata la struttura `empire24-operations/` con documentazione, registri, SOP, schemi dati, CSV dimostrativi, roadmap e analisi tecnologica.

## Struttura organizzativa proposta
Santos resta su strategia, direzione artistica e decisioni chiave. Flavio e socio operativo con responsabilita da validare. Gianchy, Rigbo, Ivory e Spleen sono persone chiave da intervistare e testare su micro-responsabilita.

## Analisi iniziale persone
- Santos: asset centrale e collo di bottiglia; delegare attivita ripetitive.
- Flavio: socio operativo; possibile controllo operativo/amministrativo da validare.
- Gianchy: candidato da validare per studio operations, booking, CRM o contenuti.
- Rigbo: artista e persona chiave; possibile community/scouting/contenuti, separato dal ruolo artistico.
- Ivory: artista e persona chiave; possibile contenuti/campagne/creativita, separato da KPI personali.
- Spleen: persona chiave; possibile supporto tecnico, produzione, sessioni o qualita da validare.

## Cinque colli di bottiglia
1. Santos owner di troppe attivita.
2. Ruoli non formalizzati.
3. CRM e catalogo non centralizzati.
4. Accesso studio informale.
5. Prezzi non validati su margine e ore.

## Cinque deleghe prioritarie
1. Conferme e reminder sessioni.
2. CRM lead/clienti.
3. Raccolta file e metadata.
4. Report settimanale.
5. Checklist studio e release.

## Primi ruoli da formalizzare
Booking/CRM owner, Studio manager, Release manager, Catalog manager, Admin/finance support.

## Ruoli ancora mancanti
Responsabile legale/fiscale esterno, tecnico audio backup, editor video, content owner stabile.

## Processi P0
Booking, accesso studio, session workflow, backup, incasso, catalogo, release checklist, controllo economico.

## Processi P0 da attivare

| Processo P0 | Scopo | Owner proposto | Backup | Input | Output | Checklist minima | Strumento | KPI | Rischio principale | Stato implementazione |
|---|---|---|---|---|---|---|---|---|---|---|
| Gestione richieste e lead | Non perdere richieste da Instagram, WhatsApp o contatti diretti | Booking/CRM owner `TO_VALIDATE` | Flavio `TO_VALIDATE` | Nome, contatto, servizio richiesto, canale | Lead registrato con prossima azione | Contatto, bisogno, budget, data, owner | CRM minimo | Lead aggiornati, tempo risposta | Richieste disperse | Da attivare |
| Prenotazione | Trasformare lead qualificato in sessione confermata | Booking owner `TO_VALIDATE` | Santos temporaneo | Lead qualificato, disponibilita studio | Slot prenotato | Data, orario, servizio, prezzo, pagamento | Calendario condiviso | Sessioni confermate | Doppie prenotazioni | Da attivare |
| Conferma sessione | Ridurre no-show e fraintendimenti | Booking owner `TO_VALIDATE`, automazione futura | Santos temporaneo | Slot prenotato | Conferma inviata | Data, orario, indirizzo, regole, pagamento | WhatsApp/CRM | No-show, conferme puntuali | Cliente non si presenta | Da attivare manualmente |
| Apertura e chiusura studio | Rendere sicuro l'uso dello studio | Studio owner `TO_VALIDATE` | Santos/Flavio | Sessione o accesso autorizzato | Studio pronto e richiuso | Luci, porte, gear, pulizia, registro | Checklist | Anomalie accesso | Danni o accessi informali | Da attivare prima di uso senza Santos |
| Accoglienza cliente | Dare esperienza coerente e professionale | Studio/booking owner `TO_VALIDATE` | Santos | Cliente in arrivo | Cliente accolto e brief confermato | Saluto, obiettivo, tempi, pagamento, regole | SOP accoglienza | Soddisfazione, ritardi | Esperienza incoerente | Da attivare |
| Gestione sessione | Registrare o produrre senza perdita di qualita | Santos `CONFIRMED`, engineer formato `TO_VALIDATE` | Spleen/Gianchy solo dopo validazione | Brief, file, cliente/artista | Sessione completata | Setup, take, note, salvataggio | DAW + session brief | Sessioni senza rilavorazioni | Errori tecnici | Parziale |
| Salvataggio e backup | Evitare perdita file | Session owner `TO_VALIDATE` | Tecnico backup `TO_VALIDATE` | File sessione | File nominati e salvati | Naming, cartella, backup, link | Drive/storage | Zero file persi | Perdita master/stems | Da standardizzare |
| Pagamento e incassi | Tracciare ricavi e crediti | Admin/booking `TO_VALIDATE` | Flavio `TO_VALIDATE` | Preventivo/sessione | Stato pagamento aggiornato | Importo, metodo, saldo, ricevuta/fattura da verificare | Registro incassi | Incassi tracciati | Crediti non controllati | Da attivare |
| Aggiornamento CRM | Rendere visibile stato cliente | CRM owner `TO_VALIDATE` | Booking backup | Esito contatto/sessione | Record aggiornato | Stato, prossima azione, note, owner | CRM minimo | Record aggiornati | Dati incompleti | Da attivare |
| Gestione catalogo | Centralizzare brani e asset | Catalog manager `TO_VALIDATE` | Santos temporaneo | Brano, file, credits | Catalog record completo | ID, titolo, artisti, stato, link file | Catalog CSV/DB | Campi completi | Asset dispersi | Parziale |
| Metadata e split | Evitare errori di release e diritti | Release/catalog `TO_VALIDATE` | Santos | Credits, split, master | Metadata verificati | Credits, split 100%, explicit, ISRC/UPC se disponibili | Metadata standard | Errori metadata | Dispute diritti | Da attivare |
| Release pipeline | Portare brani fuori con scadenze | Release manager `TO_VALIDATE` | Santos temporaneo | Brano pronto | Release programmata e monitorata | Timeline, audio, artwork, distributor, contenuti | Release checklist | Release puntuali | Ritardi upload | Parziale |
| Gestione accessi | Evitare uso informale dello studio | Santos/Flavio `CONFIRMED` per approvazione | Studio owner `TO_VALIDATE` | Richiesta accesso | Accesso autorizzato o negato | Livello, orario, chiavi, ospiti, responsabilita | Registro accessi | Accessi registrati | Danni o accessi non autorizzati | Da attivare |
| Controllo attrezzatura | Proteggere gear e operativita | Studio/tech owner `TO_VALIDATE` | Spleen/Gianchy solo se validati | Inventario | Stato gear aggiornato | Presenza, stato, guasti, manutenzione | Registro attrezzatura | Incidenti gear | Guasti non segnalati | Da completare |
| Assegnazione e monitoraggio task | Evitare che tutto torni a Santos | Operations owner `TO_VALIDATE` | Flavio `TO_VALIDATE` | Task e priorita | Task assegnato e seguito | Owner, scadenza, stato, blocchi | Task board | Task chiusi | Responsabilita vaghe | Da attivare |

## Strumenti consigliati provvisoriamente
Stack minimo aggiornato: Google Sheets per registri operativi/economici, Aruba Drive candidato per archivio file dopo verifica permessi e backup secondario, Trello o Notion solo se serve task board, calendario condiviso, WhatsApp Business. Automazioni solo dopo 2-4 settimane di uso manuale stabile.

## Informazioni mancanti
Disponibilita persone validate direttamente, competenze confermate, inventario attrezzatura prioritario, verifica Aruba Drive, backup secondario, modello cash flow 90 giorni, regole fiscali da commercialista.

## Fattibilita economica aggiornata
Il target di 500 euro/settimana e un obiettivo commerciale iniziale, non una previsione sufficiente per garantire 3.000-5.000 euro di cassa finale entro 90 giorni. La cassa finale minima da 3.000 euro e classificata `STRETCH`; la cassa finale desiderata da 5.000 euro e classificata `NOT_CURRENTLY_SUPPORTED` finche non viene definito uno scenario commerciale piu alto.

## Decisioni richieste a Santos e Flavio
1. Soglie economiche e decision rights.
2. Owner provvisori P0.
3. Regole accesso studio.
4. Tool minimo da usare.
5. Calendario meeting e report.

## Prossimo task consigliato
Compilare le interviste interne e confermare owner provvisori per booking, CRM, studio, catalogo e release entro 7 giorni.
