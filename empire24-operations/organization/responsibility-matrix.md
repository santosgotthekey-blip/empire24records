---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-11
---

# Matrice responsabilita

Legenda RACI: R esegue, A approva, C consultato, I informato, B backup.

Stati ammessi:
- `CONFIRMED`: responsabilita confermata.
- `FOUNDER_OBSERVATION`: osservazione di Santos su una persona o possibilita, non validata direttamente.
- `PROPOSED`: proposta organizzativa ragionevole, non definitiva.
- `TO_VALIDATE`: richiede intervista, prova o decisione Santos/Flavio.
- `UNASSIGNED`: nessun owner credibile ancora individuato.
- `EXTERNAL_REQUIRED`: richiede professionista esterno.
- `AUTOMATION_CANDIDATE`: automatizzabile dopo stabilizzazione manuale.

## Processi P0

| Processo | Stato owner | R | A | C | I | B | Rischio principale | Azione necessaria | Nota validazione |
|---|---|---|---|---|---|---|---|---|---|
| Direzione strategica | CONFIRMED | Santos | Santos | Flavio | Team chiave | Flavio per continuita operativa | Santos collo di bottiglia | Separare decisioni strategiche da task operativi | Confermato per Santos; Flavio resta consultato/supporto |
| Decisioni economiche principali | CONFIRMED | Santos, Flavio | Santos, Flavio | Commercialista/consulenti se serve | Team interessato | Nessuno | Spese non coordinate | Applicare soglie e registri | Confermato solo per decisioni condivise gia indicate |
| Scelta artisti da seguire | CONFIRMED | Santos | Santos | Team artistico | Artista interessato | Nessuno | Troppe priorita artistiche | Criteri artista rilevante | Confermato per Santos |
| Approvazione release | CONFIRMED | Santos | Santos | Artisti, release support | Team label | Nessuno | Release incomplete | Checklist split, metadata, master | Confermato per Santos |
| Sconti e offerte fuori standard | CONFIRMED | Santos | Santos | Flavio se impatta budget | Booking/CRM | Nessuno | Margini erosi | Tracciare motivo sconto | Confermato per Santos |
| Acquisti attrezzatura | CONFIRMED | Santos, Flavio | Santos, Flavio | Chi propone acquisto | Team | Nessuno | Acquisti non sostenibili | Cash flow e priorita gear | Confermato come approvazione condivisa |
| Ads e spese importanti | CONFIRMED | Santos, Flavio | Santos, Flavio | Content/CRM support | Team marketing | Nessuno | Budget speso senza ritorno | Tranche settimanali e report performance | Confermato come approvazione condivisa |
| Piccole spese operative fino a 50 euro | CONFIRMED | Chi e presente | Santos, Flavio | Team interessato | Santos, Flavio | Nessuno | Spese non rendicontate | Foto ricevuta, stesso giorno, rimborso entro fine settimana | R e anticipo variabili; approvazione/rendiconto a Santos e Flavio |
| Completamento minimo studio | CONFIRMED | Santos | Santos | Collaboratori disponibili | Team | Nessuno definito | Apertura 1 agosto 2026 a rischio | Checklist minimo vendibile | Collaboratori solo supporto disponibile, non owner |
| Booking e CRM | TO_VALIDATE | Santos iniziale; Flavio/Gianchy possibili supporti | Santos | Flavio/Gianchy da intervistare | Team studio | Backup da definire | Lead dispersi e Santos sovraccarico | Registro lead, booking, sessioni e incassi | Funzione da delegare, non delega completata |
| Conferme e reminder | FOUNDER_OBSERVATION | Flavio possibile supporto | Santos | Cliente | Team studio | Automazione futura | No-show o messaggi non autorizzati | Script e prova operativa | Validazione richiesta tramite intervista diretta |
| Recording clienti | TO_VALIDATE | Santos iniziale; Gianchy possibile supporto | Santos | Cliente/artista | Booking owner | Supporto da validare | Qualita e salvataggio file | Test tecnico e SOP sessione | Funzione da delegare solo dopo validazione |
| Mix/master clienti | TO_VALIDATE | Santos iniziale; Gianchy assistente possibile | Santos | Cliente/artista | Booking owner | Supporto da validare | Revisioni e tempi consegna | Standard consegna 2-4 giorni | Funzione assistibile, non delega completata |
| File clienti e backup | TO_VALIDATE | Santos iniziale; Gianchy possibile supporto | Santos | Flavio se accessi | Team studio | Backup da definire | Perdita file | Aruba Drive candidato + backup secondario | Funzione da delegare, non delega completata |
| Archivio progetti attivi | CONFIRMED | Santos | Santos | Gianchy/Flavio da validare | Team label | Nessuno definito | File dispersi | Priorita 14 giorni su progetti attivi | Confermato esclusivamente per Santos |
| Catalogo, metadata e split | TO_VALIDATE | Santos iniziale | Santos | Artisti, supporto da validare | Team label | Backup da definire | Errori diritti/metadata | Catalog master e checklist | Funzione da delegare progressivamente |
| Registro economico e cassa | CONFIRMED | Santos | Santos | Flavio in urgenza; commercialista per fiscalita | Flavio | Backup da definire | Numeri non verificati | Registro separato, verifica manuale | Confermato esclusivamente per Santos come owner iniziale |
| Report settimanale operativo/economico | AUTOMATION_CANDIDATE | Santos iniziale; Flavio possibile backup | Santos | Flavio | Team chiave | Backup da definire | Dati incompleti | Template manuale prima di automazione | Flavio possibile backup da validare |
| Contenuti short-form ufficiali | TO_VALIDATE | Santos iniziale; Spleen/Gianchy possibili supporti | Santos | Artisti coinvolti | Team | Backup da definire | Incoerenza o contenuti non autorizzati | 7 contenuti verticali originali/settimana | Funzione da delegare, non delega completata |
| Pubblicazione canali personali artisti | TO_VALIDATE | Artista sul proprio canale | Artista; Santos per snippet/sensibili | Santos | Team | Nessuno | Snippet inediti non autorizzati | Regola Santos + artista | Da validare per ogni artista |
| Contratti, privacy, fiscalita, lavoro, copyright | EXTERNAL_REQUIRED | Professionisti qualificati | Santos, Flavio | Team interessato | Persone coinvolte | Nessuno | Rischio legale/fiscale | Validazione professionale | Non usare bozze come definitive |

## Casi da correggere

- `TO_VALIDATE`: se lo studio raggiunge 8-10 sessioni settimanali, Santos non puo gestire anche booking, CRM, backup, contenuti, catalogo e amministrazione.
- Flavio, Gianchy, Spleen, Ivory e Rigbo non hanno owner definitivi: le loro disponibilita e competenze sono solo `FOUNDER_OBSERVATION`.
- Rigbo, Ivory e Spleen sono artisti/collaboratori informali da formare: non assegnare ruoli stabili prima delle interviste.
- Le aree legali, fiscali, privacy, lavoro e copyright restano `EXTERNAL_REQUIRED`.
