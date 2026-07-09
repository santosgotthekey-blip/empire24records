# Google Forms - Interviste team Empire24

Questa cartella contiene uno script Google Apps Script per creare automaticamente il modulo:

`Empire24 Records — Intervista organizzativa del team`

Lo script usa come riferimento operativo:
- `organization/interviews/team-questionnaire-google-forms.md`
- `organization/interviews/team-interview-plan.md`

Non assegna ruoli, non invia il form automaticamente e non rende pubblico il foglio risposte.

## File

| File | Uso |
|---|---|
| `Config.gs` | Testi, opzioni, sezioni, scale, fogli, impostazioni privacy |
| `Code.gs` | Creazione form, ramificazioni, foglio risposte, idempotenza, log link |
| `response-analysis-model.md` | Modello indicativo per leggere le risposte |
| `README.md` | Istruzioni operative e collaudo |

## Funzioni disponibili

| Funzione | Cosa fa |
|---|---|
| `createEmpire24TeamQuestionnaire()` | Crea il form e il Google Sheet se non esistono ID salvati |
| `getEmpire24FormLinks()` | Mostra nei log URL modifica form, URL compilazione e URL foglio risposte |
| `resetEmpire24FormConfiguration()` | Cancella solo gli ID salvati nello script; non elimina form o fogli esistenti |

## Come creare il progetto Apps Script

1. Apri [Google Apps Script](https://script.google.com/).
2. Clicca `Nuovo progetto`.
3. Rinomina il progetto, ad esempio: `Empire24 - Questionario team`.
4. Nel file `Code.gs` già presente, incolla il contenuto di `Code.gs` di questa cartella.
5. Crea un nuovo file script con `+` > `Script`.
6. Chiamalo `Config`.
7. Incolla dentro il contenuto di `Config.gs`.
8. Salva il progetto.

## Prima esecuzione

1. Nel menu funzioni seleziona `createEmpire24TeamQuestionnaire`.
2. Clicca `Esegui`.
3. Autorizza lo script con l'account Google corretto.
4. Al termine apri `Visualizza` > `Log`.
5. Copia i tre link mostrati:
   - URL modifica form;
   - URL compilazione form;
   - URL foglio risposte.

## Come recuperare i link in seguito

1. Apri il progetto Apps Script.
2. Seleziona `getEmpire24FormLinks`.
3. Clicca `Esegui`.
4. Leggi i link nei log.

## Come evitare duplicati

Lo script salva gli ID del form e del foglio con `PropertiesService`.

Se `createEmpire24TeamQuestionnaire()` viene eseguita una seconda volta:
- non crea un nuovo form;
- non crea un nuovo foglio;
- mostra i link della configurazione già salvata.

Usa `resetEmpire24FormConfiguration()` solo se vuoi scollegare lo script dagli ID salvati. Questa funzione non elimina dati.

## Come modificare il form senza rigenerarlo

Per modifiche piccole:
1. apri l'URL modifica form;
2. modifica domande, testi o obbligatorietà direttamente in Google Forms;
3. non rieseguire la funzione di creazione.

Per modifiche strutturali:
1. aggiorna prima `Config.gs`;
2. verifica cosa cambierà;
3. valuta se creare un nuovo form;
4. usa `resetEmpire24FormConfiguration()` solo dopo aver salvato i link del form e del foglio esistenti.

## Struttura del form

Percorso generale:
1. domanda iniziale `Nome`;
2. sezione specifica in base al nome;
3. sezioni comuni;
4. sezione finale sui prossimi 90 giorni;
5. invio risposta.

Ramificazioni:

| Nome | Sezione specifica | Sezioni comuni | Finale 90 giorni |
|---|---|---|---|
| Flavio | Domande socio/operatività | Sì | Sì |
| Gianchy | Domande studio/supporto tecnico | Sì | Sì |
| Rigbo | Domande artistico-operative | Sì | Sì |
| Ivory | Domande artistico-operative | Sì | Sì |
| Spleen | Domande artistico-operative + contenuti/tecnica | Sì | Sì |
| Santos | Sezione test interna | Sì | Sì |

Nota tecnica: Google Forms gestisce la navigazione condizionale dalla pagina in cui si trova la domanda a scelta multipla. Per evitare loop e duplicazioni, il modulo parte dal nome, porta alla sezione specifica e poi porta tutti alle sezioni comuni e al finale.

## Fogli creati

Il Google Sheet collegato si chiama:

`Empire24 — Risposte interviste team`

Fogli previsti:
- `Risposte modulo`
- `Sintesi persone`
- `Matrice competenze`
- `Disponibilità`
- `Proposte ruoli`
- `Piano prove`
- `Note colloqui`

Lo script prepara intestazioni e validazioni base, ma non assegna automaticamente ruoli.

## Stati ammessi in Sintesi persone

- `QUESTIONNAIRE_PENDING`
- `QUESTIONNAIRE_COMPLETED`
- `INTERVIEW_PENDING`
- `INTERVIEW_COMPLETED`
- `TRIAL_PROPOSED`
- `TRIAL_ACTIVE`
- `TRIAL_COMPLETED`
- `ROLE_PROPOSED`
- `ROLE_CONFIRMED`
- `NOT_ASSIGNED`

## Checklist collaudo

Prima di inviare il form al team, fare almeno sei compilazioni simulate.

### Test Flavio

1. Apri URL compilazione form.
2. Seleziona `Flavio`.
3. Verifica che compaia la sezione specifica Flavio.
4. Verifica che non compaiano le sezioni specifiche di Gianchy, Rigbo, Ivory o Spleen.
5. Completa sezioni comuni e finale.
6. Invia e controlla che la risposta appaia nel foglio.

### Test Gianchy

1. Seleziona `Gianchy`.
2. Verifica sezione specifica Gianchy.
3. Verifica assenza sezioni specifiche degli altri.
4. Completa sezioni comuni e finale.
5. Invia e controlla il foglio.

### Test Rigbo

1. Seleziona `Rigbo`.
2. Verifica sezione artistico-operativa.
3. Verifica assenza sezioni specifiche Flavio, Gianchy, Ivory e Spleen.
4. Completa sezioni comuni e finale.
5. Invia e controlla il foglio.

### Test Ivory

1. Seleziona `Ivory`.
2. Verifica sezione artistico-operativa.
3. Verifica assenza sezioni specifiche degli altri.
4. Completa sezioni comuni e finale.
5. Invia e controlla il foglio.

### Test Spleen

1. Seleziona `Spleen`.
2. Verifica sezione artistico-operativa.
3. Verifica domande aggiuntive su contenuti/tecnica.
4. Verifica assenza sezioni specifiche Flavio, Gianchy, Rigbo e Ivory.
5. Completa sezioni comuni e finale.
6. Invia e controlla il foglio.

### Test Santos

1. Seleziona `Santos`.
2. Verifica sezione test interna.
3. Completa sezioni comuni e finale.
4. Invia e controlla il foglio.

## Controlli per ogni test

Per ogni percorso verificare:
- sezioni mostrate;
- sezioni nascoste;
- sezione finale raggiunta;
- salvataggio della risposta;
- colonne generate nel foglio `Risposte modulo`;
- assenza di errori nei log Apps Script.

## Controllo mobile

Prima dell'invio reale:
1. apri il form da smartphone;
2. verifica leggibilità delle domande;
3. verifica usabilità delle griglie;
4. misura il tempo medio di compilazione;
5. controlla che i campi obbligatori non blocchino domande sensibili o non applicabili;
6. riduci manualmente testi troppo lunghi se il modulo risulta pesante.

## Privacy e sicurezza

Impostazioni predefinite:
- raccolta email disattivata;
- limite a una risposta disattivato;
- riepilogo risposte non pubblicato;
- link per compilare di nuovo disattivato;
- modifica risposte disattivata.

Queste impostazioni sono modificabili in `Config.gs`.

Non inserire credenziali, ID reali o link privati direttamente nei file.

## Primo invio reale

1. Esegui tutti i test.
2. Cancella o marca chiaramente le risposte di test nel foglio.
3. Apri Google Forms.
4. Controlla manualmente titolo, descrizione e ramificazioni.
5. Invia il link di compilazione prima a Flavio, Gianchy e Spleen.
6. Dopo le prime risposte, aggiorna i file intervista individuali e solo dopo valuta prove operative.
