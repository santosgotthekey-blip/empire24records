---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-10
---

# Matrice responsabilita

Legenda RACI: R esegue, A approva, C consultato, I informato, B backup.

Stati ammessi:
- `CONFIRMED`: responsabilita confermata dal mandato.
- `PROPOSED`: proposta organizzativa ragionevole, non definitiva.
- `TO_VALIDATE`: richiede intervista, prova o decisione Santos/Flavio.
- `UNASSIGNED`: nessun owner credibile ancora individuato.
- `EXTERNAL_REQUIRED`: richiede professionista esterno.
- `AUTOMATION_CANDIDATE`: automatizzabile dopo stabilizzazione manuale.

## Processi principali

| Processo | Stato owner | R | A | C | I | B | Rischio principale | Azione necessaria |
|---|---|---|---|---|---|---|---|---|
| Direzione strategica | CONFIRMED | Santos | Santos | Flavio | Team chiave | Flavio per continuita operativa | Santos resta collo di bottiglia su troppe decisioni | Definire quali decisioni puo gestire Flavio |
| Decisioni societarie ed economiche principali | CONFIRMED | Santos, Flavio | Santos, Flavio | Consulente esterno se serve | Team interessato | Nessuno | Confini societari non scritti | Stabilire soglie e decision rights |
| Gestione richieste e lead | TO_VALIDATE | Booking/CRM owner da scegliere | Santos o Flavio | Gianchy da intervistare | Santos | Backup da definire | Lead dispersi in chat | Attivare CRM minimo e intervista candidati |
| Prenotazione sessioni | TO_VALIDATE | Booking owner da scegliere | Santos | Flavio | Cliente | Backup da definire | Calendario non aggiornato o doppie prenotazioni | Definire regole booking e calendario unico |
| Conferma sessione e reminder | AUTOMATION_CANDIDATE | Booking owner da scegliere | Santos | Cliente | Team studio | Automazione futura | No-show o promesse non autorizzate | Script conferma e reminder manuale |
| Apertura e chiusura studio | TO_VALIDATE | Studio manager formato | Santos/Flavio | Spleen/Gianchy da intervistare | Persone autorizzate | Backup da definire | Accessi informali e danni | Applicare access policy prima di uso senza Santos |
| Accoglienza cliente | TO_VALIDATE | Studio/booking owner | Santos | Gianchy da intervistare | Cliente | Backup da definire | Esperienza incoerente | Checklist accoglienza e regole pagamento |
| Gestione sessione recording | PROPOSED | Santos o engineer formato | Santos | Artista/cliente | Booking owner | Spleen da validare | Qualita audio e file non salvati | Validare competenze tecniche prima di delega |
| Salvataggio, naming e backup | TO_VALIDATE | Engineer/session owner | Santos | Studio manager | Catalog/release owner | Backup tecnico da definire | Perdita file | Naming standard e doppio backup obbligatorio |
| Pagamento e controllo incassi | TO_VALIDATE | Admin/booking owner | Santos/Flavio | Contabile esterno | Cliente | Flavio da validare | Crediti non tracciati | Definire anticipo, saldo e registro incassi |
| Aggiornamento CRM | TO_VALIDATE | CRM owner | Santos/Flavio | Booking owner | Team commerciale | Backup da definire | Dati incompleti | Stabilire campi minimi e review settimanale |
| Gestione catalogo master | TO_VALIDATE | Catalog manager da scegliere | Santos | Release manager, artisti | Team label | Backup da definire | Metadata e asset dispersi | Compilare catalogo reale con campi obbligatori |
| Metadata e split | TO_VALIDATE | Release/catalog owner | Santos | Artisti, producer, consulente legale se serve | Persone coinvolte | Backup da definire | Errori diritti e percentuali | Nessuna release senza split verificati |
| Release pipeline | TO_VALIDATE | Release manager da scegliere | Santos | Catalog/content owner | Artisti interessati | Backup da definire | Ritardi e upload incompleti | Applicare timeline standard alle prossime release |
| Produzione contenuti | TO_VALIDATE | Content owner da scegliere | Santos | Rigbo/Ivory/Gianchy da intervistare | Team | Backup da definire | Contenuti non costanti o non autorizzati | Separare contenuti personali e label |
| Controllo attrezzatura | TO_VALIDATE | Studio manager o tecnico formato | Santos/Flavio | Spleen/Gianchy da intervistare | Team autorizzato | Backup tecnico | Danni non attribuibili | Inventario e registro manutenzioni |
| Manutenzione tecnica | EXTERNAL_REQUIRED | Tecnico esterno quando necessario | Santos/Flavio | Studio manager | Team | Backup fornitore | Riparazioni improvvisate | Elenco fornitori e soglie intervento |
| Contratti, privacy, fiscalita, lavoro, copyright | EXTERNAL_REQUIRED | Professionisti qualificati | Santos/Flavio | Team interessato | Persone coinvolte | Nessuno | Rischio legale/fiscale | Non usare bozze come documenti definitivi |
| Assegnazione e monitoraggio task | TO_VALIDATE | Operations owner da scegliere | Santos/Flavio | Team | Team | Backup da definire | Tutto torna a Santos | Task board e meeting settimanale |
| Report settimanale operativo | AUTOMATION_CANDIDATE | Operations/Admin owner | Santos/Flavio | Booking, studio, release | Team | Backup da definire | Dati non aggiornati | Report manuale prima di automazione |

## Casi da correggere
- Santos e ancora approvatore o backup di troppi processi P0: e inevitabile nella fase iniziale, ma va ridotto dopo le interviste.
- Owner mancanti o da validare: booking/CRM, studio operations, catalogo, release, contenuti, controllo economico.
- Rigbo e Ivory possono contribuire, ma non devono approvare direttamente il proprio lavoro quando sono coinvolti standard label, budget, metadata o diritti.
- Le aree legali, fiscali, privacy, lavoro e copyright richiedono professionisti esterni.
