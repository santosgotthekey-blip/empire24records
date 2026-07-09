import os
from pathlib import Path
import csv

BASE = Path(__file__).resolve().parents[1]
TODAY = "2026-07-11"

# Il generatore non e una fonte canonica e puo sovrascrivere contenuti manuali.
# Usare esclusivamente dopo backup o commit e revisione del diff.

def write(rel, content):
    path = BASE / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


def write_csv(rel, rows):
    path = BASE / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


HEADER = f"""---
owner: Santos
status: bozza-operativa
ultima_revisione: {TODAY}
---
"""


people = {
    "santos": {
        "name": "Santos",
        "known": "Fondatore, socio operativo, producer, recording engineer, mix engineer, artista, DJ, direzione creativa, sviluppo commerciale, supervisione release e gestione operativa.",
        "artist": "Artista e DJ con obiettivi di circa 24 release annue come artista e attivita DJ.",
        "company": "Fondatore e riferimento strategico principale.",
        "confirmed": "Direzione strategica, produzione musicale, recording, mix, creativita, commerciale, release supervision.",
        "verify": "Ore disponibili, priorita settimanali, attivita che accetta di delegare, soglie economiche, accessi che puo concedere.",
        "recommended": "Concentrarsi su strategia, direzione artistica, relazioni ad alto valore, approvazioni economiche, produzione musicale ad alto impatto.",
        "avoid": "Tenere in prima persona promemoria, raccolta file, metadata, CRM, calendario operativo, report ripetitivi.",
    },
    "flavio": {
        "name": "Flavio",
        "known": "Socio operativo. Competenze, disponibilita, autonomia e responsabilita definitive da confermare.",
        "artist": "Non confermato.",
        "company": "Socio operativo confermato; autorita operativa da definire con Santos.",
        "confirmed": "Coinvolgimento operativo e societario.",
        "verify": "Competenze gestionali, amministrative, commerciali, tecniche, disponibilita settimanale, autonomia decisionale.",
        "recommended": "Possibile co-owner di controllo operativo, amministrazione leggera, decisioni economiche ricorrenti e priorita studio, solo dopo validazione.",
        "avoid": "Attribuire ruolo manageriale definitivo senza chiarire tempo, competenze e confini decisionali.",
    },
    "gianchy": {
        "name": "Gianchy",
        "known": "Persona chiave del progetto. Ruolo attuale, competenze e disponibilita da mappare.",
        "artist": "Non confermato.",
        "company": "Nessuna responsabilita societaria confermata.",
        "confirmed": "Presenza come persona chiave.",
        "verify": "Studio operations, organizzazione, contenuti, commerciale, assistenza artisti, sessioni, supporto tecnico.",
        "recommended": "Candidato da validare per coordinamento sessioni, accoglienza, CRM base, checklist studio e supporto contenuti.",
        "avoid": "Accesso autonomo allo studio o gestione clienti senza formazione, regole e registro accessi.",
    },
    "rigbo": {
        "name": "Rigbo",
        "known": "Artista collegato e persona chiave; possibile collaboratore operativo o creativo.",
        "artist": "Artista collegato al progetto.",
        "company": "Nessuna responsabilita societaria confermata.",
        "confirmed": "Ruolo artistico e presenza come persona chiave.",
        "verify": "Interesse per A&R, scouting, contenuti, community, supporto release, sessioni creative.",
        "recommended": "Candidato da validare per community, scouting leggero, contenuti e feedback artistico, separando i suoi progetti personali dalle attivita label.",
        "avoid": "Approvare direttamente le proprie release senza controllo esterno su qualita, metadata e budget.",
    },
    "ivory": {
        "name": "Ivory",
        "known": "Artista collegato e persona chiave; possibile collaboratore operativo o creativo.",
        "artist": "Artista collegato al progetto.",
        "company": "Nessuna responsabilita societaria confermata.",
        "confirmed": "Ruolo artistico e presenza come persona chiave.",
        "verify": "Direzione creativa, contenuti, campagne, scouting, community, supporto progetti label.",
        "recommended": "Candidato da validare per contenuti, supporto campagne e feedback creativo, con KPI separati dai risultati artistici personali.",
        "avoid": "Confondere popolarita artistica o gusto creativo con responsabilita manageriale non validata.",
    },
    "spleen": {
        "name": "Spleen",
        "known": "Persona chiave. Competenze, disponibilita e possibile contributo creativo o operativo da definire.",
        "artist": "Da verificare.",
        "company": "Nessuna responsabilita societaria confermata.",
        "confirmed": "Presenza come persona chiave.",
        "verify": "Produzione, engineering, songwriting, artist development, contenuti, organizzazione, supporto tecnico.",
        "recommended": "Candidato da validare per supporto tecnico, sessioni, produzione e controllo qualita creativo.",
        "avoid": "Affidare responsabilita tecniche senza standard di salvataggio, backup, naming e controllo qualita.",
    },
}


def sop(title, owner, kpi):
    slug = title.lower().replace(" ", "-")
    return f"""{HEADER}
# SOP - {title}

## Scopo
Standardizzare {title.lower()} nello studio di Ponte San Giovanni.

## Campo di applicazione
Studio, sessioni, clienti, artisti e persone chiave autorizzate.

## Responsabile
Owner provvisorio: {owner}. Backup: da validare.

## Prerequisiti
- Prenotazione o attivita registrata.
- Accesso autorizzato.
- Checklist disponibile.
- Eventuali pagamenti, file e asset richiesti verificati.

## Procedura
1. Verificare input e autorizzazioni.
2. Registrare l'attivita nel registro corretto.
3. Eseguire la checklist operativa.
4. Segnalare eccezioni o problemi entro la stessa giornata.
5. Aggiornare output, file, pagamenti o note.
6. Informare Santos solo se serve approvazione creativa, economica o societaria.

## Checklist
- [ ] Input ricevuto.
- [ ] Responsabile assegnato.
- [ ] Output salvato o consegnato.
- [ ] Registro aggiornato.
- [ ] Eventuali rischi o anomalie comunicati.

## Output
Attivita completata, tracciata e verificabile.

## Eccezioni
Ritardi, mancati pagamenti, danni, accessi non autorizzati e problemi tecnici vanno escalati.

## Escalation
1. Owner operativo.
2. Flavio, se il tema e organizzativo o economico ricorrente.
3. Santos, se il tema e strategico, creativo, societario o urgente.

## KPI
{kpi}
"""


def main():
    if os.environ.get("EMPIRE24_ALLOW_DOC_REGEN") != "1":
        raise SystemExit(
            "Generatore documentale disattivato: per evitare sovrascritture, "
            "impostare EMPIRE24_ALLOW_DOC_REGEN=1 solo dopo backup o commit."
        )

    dirs = [
        "context", "strategy", "organization/people", "organization/role-scorecards",
        "label/templates", "studio", "operations/sops", "operations/checklists",
        "commercial", "marketing", "finance", "data/schemas", "data/seed",
        "data/catalog", "data/artists", "data/clients", "data/sessions",
        "data/releases", "data/team", "data/finance", "dashboards",
        "templates/briefs", "templates/reports", "templates/meetings",
        "templates/onboarding", "templates/forms", "templates/scorecards",
        "templates/agreements-draft", "automation", "tools"
    ]
    for d in dirs:
        (BASE / d).mkdir(parents=True, exist_ok=True)

    write("AGENTS.md", f"""{HEADER}
# Istruzioni operative per Empire24 Operations

Questa cartella documenta il sistema operativo di Empire24 Records e dello studio di Ponte San Giovanni.

## Regole
- Scrivere documenti in italiano.
- Distinguere sempre fatti confermati, proposte, ipotesi e decisioni.
- Registrare ipotesi in `ASSUMPTIONS.md`, domande in `QUESTIONS.md`, decisioni in `DECISIONS.md`.
- Non inserire dati sensibili reali, contratti firmati, documenti fiscali, password o chiavi API nel repository.
- Contratti, privacy, lavoro, fiscalita, copyright e diritti devono essere validati da professionisti qualificati.
- Non includere persone o sedi fuori dal perimetro iniziale confermato.
- Le persone chiave considerate sono solo Santos, Flavio, Gianchy, Rigbo, Ivory e Spleen.

## Metodo di aggiornamento
1. Aggiornare il file operativo specifico.
2. Se nasce una nuova ipotesi, aggiornare `ASSUMPTIONS.md`.
3. Se manca un dato, aggiornare `QUESTIONS.md`.
4. Se Santos e Flavio confermano una scelta, aggiornare `DECISIONS.md`.
5. Aggiornare `CHANGELOG.md` e, se impatta le priorita, `ROADMAP.md`.
""")

    write("README.md", f"""{HEADER}
# Empire24 Operations

Base operativa per trasformare Empire24 Records e lo studio di Ponte San Giovanni in un'organizzazione replicabile, misurabile e delegabile.

## Stato della prima iterazione
Questa versione crea il sistema minimo funzionante: contesto, strategia, organizzazione, workflow, registri, KPI, roadmap e schema tecnologico. Non sviluppa una web app e non sostituisce contabilita, consulenza legale, fiscale o del lavoro.

## Mappa centrale
- Contesto aziendale: `context/`
- Strategia e rischi: `strategy/`
- Ruoli, persone, responsabilita: `organization/`
- Label, catalogo e release: `label/`
- Studio di registrazione: `studio/`
- SOP e operazioni ricorrenti: `operations/`
- CRM, prezzi e commerciale: `commercial/`
- Marketing e contenuti: `marketing/`
- Controllo di gestione: `finance/`
- Schemi dati e registri: `data/`
- Dashboard e KPI: `dashboards/`
- Template operativi: `templates/`
- Automazioni e architettura tecnica: `automation/`

## Registri centrali
- Ipotesi: `ASSUMPTIONS.md`
- Domande aperte: `QUESTIONS.md`
- Decisioni confermate: `DECISIONS.md`
- Roadmap: `ROADMAP.md`
- Changelog: `CHANGELOG.md`

## Prime priorita P0
1. Confermare responsabilita minime di Santos e Flavio.
2. Mappare disponibilita e competenze di Gianchy, Rigbo, Ivory e Spleen.
3. Attivare CRM minimo e registro sessioni.
4. Applicare catalog ID, metadata standard e release checklist.
5. Definire regole di accesso allo studio prima dell'uso senza Santos.

## Come usare questa base
1. Leggere `context/current-state.md`.
2. Rispondere alle domande in `QUESTIONS.md`.
3. Confermare o correggere le ipotesi in `ASSUMPTIONS.md`.
4. Validare la matrice responsabilita in `organization/responsibility-matrix.md`.
5. Avviare le SOP P0 da `operations/sop-index.md`.
""")

    write("CHANGELOG.md", f"""{HEADER}
# Changelog

## {TODAY} - Prima iterazione operativa
- Creata struttura `empire24-operations/`.
- Documentati contesto, persone chiave, organigrammi, responsabilita, processi P0, catalogo, release pipeline, CRM, studio operations, accessi, KPI, controllo economico e analisi tecnologica.
- Aggiunti registri centrali `ASSUMPTIONS.md`, `QUESTIONS.md`, `DECISIONS.md` e `ROADMAP.md`.
- Creati schemi dati iniziali, CSV dimostrativi e SOP operative.
""")

    write("DECISIONS.md", f"""{HEADER}
# Decisioni confermate

| ID | Decisione | Data | Fonte | Impatto |
|---|---|---:|---|---|
| DEC-001 | Il modello operativo iniziale riguarda Empire24 Records e lo studio di Ponte San Giovanni, Perugia. | {TODAY} | Mandato iniziale | Limita il perimetro operativo. |
| DEC-002 | Non includere altre sedi operative nella prima iterazione. | {TODAY} | Mandato iniziale | Evita dispersione e duplicazioni. |
| DEC-003 | Persone chiave considerate: Santos, Flavio, Gianchy, Rigbo, Ivory, Spleen. | {TODAY} | Mandato iniziale | Definisce perimetro team. |
| DEC-004 | Non sviluppare una web app nella prima fase. | {TODAY} | Mandato iniziale | Priorita a processi, dati e responsabilita. |
""")

    write("ASSUMPTIONS.md", f"""{HEADER}
# Assunzioni organizzative

| ID | Assunzione | Motivo | Rischio | Come validarla |
|---|---|---|---|---|
| ASM-001 | Il team iniziale opera con disponibilita parziali e non full-time. | Ricavi iniziali limitati e realta indipendente. | Sovraccarico o aspettative irrealistiche. | Interviste individuali e calendario ore. |
| ASM-002 | Aruba Drive e candidato come archivio operativo P0, non ancora approvato definitivamente. | Santos ha spazio disponibile e necessita archivio centralizzato. | Permessi, versionamento, recupero file o backup secondario non adeguati. | Verificare account individuali, cartelle, recupero file, versionamento e backup secondario. |
| ASM-003 | Il CRM minimo puo partire con foglio di calcolo o Notion/Airtable prima di software custom. | Riduce costi e tempi. | Dati non aggiornati se manca owner. | Revisione settimanale CRM. |
| ASM-004 | Flavio puo essere candidato a responsabilita operative o di controllo, ma non definitive. | Socio operativo confermato. | Ruolo sovrastimato o confini poco chiari. | Colloquio con Santos e Flavio. |
| ASM-005 | Gianchy puo essere candidato a sessioni, accoglienza, CRM o contenuti. | Persona chiave da mappare. | Accessi e responsabilita prematuri. | Prova di 30 giorni con checklist. |
| ASM-006 | Rigbo e Ivory possono contribuire a contenuti, community e scouting, separando ruolo artistico e operativo. | Artisti e persone chiave. | Conflitto fra interessi personali e label. | Definire KPI e approvazioni esterne. |
| ASM-007 | Spleen puo essere candidato a supporto tecnico o creativo. | Persona chiave da mappare. | Qualita non standardizzata. | Test operativo e formazione su SOP. |
| ASM-008 | I prezzi attuali sono indicativi e non ancora validati sui margini. | Mandato iniziale. | Prezzi sotto costo. | Compilare modello unit economics per 30 giorni. |
""")

    write("QUESTIONS.md", f"""{HEADER}
# Domande aperte

## Santos e Flavio
1. Quali decisioni devono essere approvate da entrambi?
2. Quali spese puo approvare Flavio senza Santos e con quale soglia?
3. Quante ore settimanali puo dedicare ciascuno alla gestione operativa?
4. Quali attivita Santos vuole smettere di gestire entro 30 giorni?
5. Quali accessi digitali e fisici esistono oggi?

## Persone chiave
1. Disponibilita settimanale di Gianchy, Rigbo, Ivory e Spleen.
2. Competenze tecniche, creative, commerciali e organizzative confermate.
3. Attivita desiderate e attivita non desiderate.
4. Aspettative economiche o di scambio valore.
5. Disponibilita a usare strumenti condivisi, scadenze e KPI.

## Studio
1. Data reale di apertura al pubblico.
2. Orari disponibili e regole condominiali/locali.
3. Elenco attrezzatura, seriali, valore e stato.
4. Procedura assicurativa e responsabilita per danni.
5. Regole fiscali per incasso, ricevute e fatture.

## Label e catalogo
1. Distributore attuale o previsto.
2. Esistenza di split sheet, contratti o accordi gia firmati.
3. Proprieta master dei brani esistenti.
4. Archivio attuale di master, stems, artwork e documenti.
5. Convenzione ISRC/UPC e accessi distributor.

## Compliance
1. Privacy e trattamento dati clienti/artisti.
2. Modelli contrattuali da validare legalmente.
3. Regime fiscale e modalita corretta per compensi, rimborsi, royalty e revenue share.
""")

    write("ROADMAP.md", f"""{HEADER}
# Roadmap operativa

## Giorni 1-30
| Priorita | Iniziativa | Impatto | Urgenza | Sforzo | Costo | Owner proposto | Collaboratori | Dipendenze | Risultato misurabile |
|---|---|---|---|---|---|---|---|---|---|
| P0 | Confermare ruoli minimi Santos/Flavio | Alto | Alta | Medio | Basso | Santos | Flavio | Colloquio | Decision rights approvati |
| P0 | Interviste persone chiave | Alto | Alta | Medio | Basso | Santos | Tutti | Template intervista | 6 schede completate |
| P0 | CRM minimo lead/clienti/sessioni | Alto | Alta | Medio | Basso | Flavio da validare | Gianchy da validare | Tool scelto | Registro aggiornato settimanalmente |
| P0 | Registro catalogo master | Alto | Alta | Medio | Basso | Catalog manager proposto | Santos | Asset disponibili | CSV catalogo con campi obbligatori |
| P0 | Regole accesso studio | Alto | Alta | Basso | Basso | Studio manager proposto | Santos/Flavio | Chiavi/credenziali | Registro accessi attivo |

## Giorni 31-60
- P1: applicare release timeline standard alle prossime uscite.
- P1: usare booking workflow e session workflow su ogni cliente.
- P1: compilare unit economics reali per almeno 10 sessioni.
- P1: creare calendario contenuti mensile.

## Giorni 61-90
- P1: delegare follow-up, raccolta file, metadata, report e CRM.
- P1: revisione prezzi e pacchetti sulla base di margine e saturazione.
- P2: prima automazione notifiche booking e checklist release.

## 6 mesi
- P1: studio con operativita parzialmente gestibile senza Santos.
- P1: pipeline release con puntualita almeno 80%.
- P2: dashboard mensile economica e operativa stabile.

## 12 mesi
- P1: 20.000 euro annui come obiettivo minimo validato da budget e funnel.
- P2: ruoli di catalog/release/studio/content formalizzati.
- P3: valutazione applicazione interna solo se no-code/fogli non bastano piu.
""")

    write("context/company-profile.md", f"""{HEADER}
# Company profile

Empire24 Records e una label indipendente e studio di registrazione con sede operativa iniziale a Ponte San Giovanni, Perugia.

## Attivita confermate
- Etichetta discografica indipendente.
- Studio di registrazione.
- Produzione musicale.
- Registrazione, mix e mastering.
- Gestione artisti e release.
- Produzione contenuti.
- Attivita di Santos come producer, artista e DJ.

## Stato obiettivo
Diventare un sistema operativo piccolo, sostenibile, replicabile e delegabile, capace di gestire artisti, clienti, catalogo, release, studio, contenuti, finanza e responsabilita senza dipendere da memoria informale.
""")

    write("context/current-state.md", f"""{HEADER}
# Executive assessment dello stato attuale

## Punti di forza
- Brand gia identificato.
- Fondatore con competenze creative, tecniche, commerciali e operative.
- Studio fisico in apertura a Ponte San Giovanni.
- Persone chiave gia collegate al progetto.
- Prezzi iniziali semplici e servizi chiari.

## Debolezze
- Troppe responsabilita concentrate su Santos.
- Ruoli non formalizzati.
- Dati, file, lead, sessioni e release non ancora centralizzati.
- Prezzi non ancora validati su tempo, costo e margine.
- Mancano owner per catalogo, CRM, booking, controllo economico e contenuti.

## Colli di bottiglia principali
1. Santos approva, produce, vende, organizza, registra, mixa e decide.
2. Lo studio non ha ancora una gestione accessi formalizzata.
3. Release e catalogo dipendono da memoria e file sparsi.
4. Lead e clienti possono arrivare da Instagram/WhatsApp senza CRM.
5. Controllo economico separato per studio, label, DJ e artista non ancora attivo.

## Rischi
- Operativi: sessioni perse, file mancanti, ritardi, pagamenti non tracciati.
- Societari: confini poco chiari fra soci, collaboratori, artisti e amici.
- Relazionali: aspettative economiche o creative non formalizzate.
- Compliance: contratti, privacy, fiscalita, lavoro e copyright da validare con professionisti.

## Opportunita immediate
- Formalizzare 5 deleghe semplici: booking, reminder, raccolta file, CRM, report settimanale.
- Trasformare lo studio in punto di acquisizione clienti e contenuti.
- Creare catalogo centralizzato prima di aumentare il volume release.
- Usare strumenti economici gia disponibili prima di sviluppare software custom.

## Priorita dei prossimi 90 giorni
1. Chiarire ruoli e disponibilita.
2. Attivare registri minimi.
3. Applicare workflow studio e release.
4. Misurare margini e ore.
5. Ridurre le ore operative dipendenti da Santos.
""")

    write("context/founder-profile.md", f"""{HEADER}
# Profilo fondatore - Santos

Santos e il principale asset creativo e operativo, ma anche il principale collo di bottiglia.

## Responsabilita concentrate oggi
- Strategia.
- Direzione creativa.
- Produzione musicale.
- Recording e mix.
- Commerciale.
- Release management.
- Gestione studio.
- Customer care.
- Controllo economico iniziale.

## Stato obiettivo
Santos deve restare su strategia, direzione artistica, relazioni ad alto valore, produzione musicale, decisioni economiche principali e supervisione brand.

## Attivita da rimuovere progressivamente
Promemoria, raccolta file, metadata, caricamenti, aggiornamento registri, follow-up base, conferme sessioni, reportistica, pulizia checklist, customer care di primo livello.
""")

    write("context/team-current.md", f"""{HEADER}
# Team attuale

| Persona | Stato confermato | Ruolo proposto da validare | Nota critica |
|---|---|---|---|
| Santos | Fondatore e socio operativo | Direzione strategica e artistica | Non deve rimanere owner di tutto |
| Flavio | Socio operativo | Co-controllo operativo/amministrativo | Responsabilita da validare |
| Gianchy | Persona chiave | Studio operations/supporto clienti/contenuti | Competenze da mappare |
| Rigbo | Artista e persona chiave | Community/scouting/contenuti | Separare artista da ruolo operativo |
| Ivory | Artista e persona chiave | Contenuti/campagne/direzione creativa supporto | Separare KPI personali e label |
| Spleen | Persona chiave | Supporto tecnico/produzione/sessioni | Formazione e standard da validare |
""")

    write("context/studio-current.md", f"""{HEADER}
# Studio Ponte San Giovanni

## Stato attuale
Lo studio e in fase di apertura e deve diventare sede centrale della label, centro operativo, acquisizione clienti, produzione musicale e contenuti.

## Spazi
- Vocal booth.
- Regia.
- Main room.
- Postazioni e infrastrutture audio.

## Servizi potenziali
Registrazione, produzione, mix, mastering, consulenza artistica, pacchetti per artisti, live session, short-form content, format YouTube, podcast, listening session, songwriting session e noleggio controllato spazi.

## Condizione obbligatoria
Prima di uso senza Santos servono access policy, registro accessi, responsabilita danni, checklist apertura/chiusura e permessi su attrezzatura.
""")

    write("context/artists-current.md", f"""{HEADER}
# Artisti e persone artistiche

## Confermati nel perimetro
- Santos: artista e DJ.
- Rigbo: artista collegato e persona chiave.
- Ivory: artista collegato e persona chiave.

## Regola operativa
Un artista non approva da solo il proprio lavoro quando ci sono budget, standard qualita, metadata, artwork, split o diritti della label coinvolti.

## Dati mancanti
Contratti, split, master ownership, calendario release, priorita artistiche e aspettative economiche.
""")

    write("context/services-current.md", f"""{HEADER}
# Servizi e prezzi attuali

## Prezzi indicativi da non modificare arbitrariamente
| Servizio | Prezzo indicativo |
|---|---:|
| Registrazione | 50 euro per 2h |
| Mix/master | 50-100 euro |
| Produzione custom | da 100 euro |
| DJ set Santos | circa 100 euro a serata |

## Analisi necessaria
Ogni prezzo va confrontato con ore impiegate, costi variabili, costi fissi allocati, margine, qualita percepita, valore per il cliente, saturazione e possibilita di upsell.
""")

    write("context/objectives.md", f"""{HEADER}
# Obiettivi dichiarati

## Economici e produttivi
- Aprire e sviluppare lo studio di Ponte San Giovanni.
- Raggiungere inizialmente almeno 20.000 euro di fatturato annuo.
- Pubblicare circa 50 brani annui come producer.
- Pubblicare circa 24 release annue come artista.

## Organizzativi
- Creare team operativo.
- Delegare responsabilita precise.
- Ridurre carico operativo di Santos.
- Centralizzare dati, catalogo, CRM, finanza, sessioni e release.

## Marketing e contenuti
- Acquisire nuovi artisti e clienti.
- Sviluppare short-form content, YouTube e format legati allo studio.
""")

    write("strategy/operating-model.md", f"""{HEADER}
# Operating model e mappa aree aziendali

## Principio
Ogni funzione deve avere owner, input, output, frequenza, KPI, escalation e dati minimi.

| Funzione | Obiettivo | Attivita | Frequenza | Owner attuale | Owner futuro proposto | Collaboratori | Approvatore | Strumenti | KPI | Dipendenze | Priorita | Delega | Automazione | Competenze |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Direzione | Priorita e decisioni | Roadmap, budget, scelte strategiche | Mensile | Santos | Santos + Flavio | Team consultato | Santos/Flavio | README, dashboard | Decisioni chiuse | Report | P0 | Bassa | Bassa | Strategia, numeri |
| Amministrazione | Tenere ordine documentale | Incassi, pagamenti, ricevute, scadenze | Settimanale | Santos | Flavio da validare | Esterno contabile | Santos/Flavio | Foglio finance | Scadenze rispettate | Dati fiscali | P0 | Media | Media | Amministrazione |
| Finanza | Controllo gestione | Margini, cassa, budget | Mensile | Santos | Flavio + Santos | Contabile | Santos/Flavio | Sheets | Margine lordo | Registri | P0 | Media | Media | Controllo gestione |
| Vendite | Generare clienti studio | Lead, follow-up, preventivi | Giornaliera | Santos | Commercial owner da validare | Gianchy | Santos | CRM | Conversione | Canali social | P0 | Alta | Alta | Vendita base |
| Marketing | Aumentare domanda | Contenuti, campagne, format | Settimanale | Santos | Content owner da validare | Rigbo/Ivory | Santos | Calendar | Contenuti pubblicati | Asset | P1 | Alta | Media | Social, copy |
| Produzione musicale | Creare brani | Beat, sessioni, direzione | Per progetto | Santos | Santos | Spleen da validare | Santos | DAW/Drive | Brani completati | Sessioni | P0 | Bassa | Bassa | Produzione |
| Registrazione | Eseguire sessioni | Setup, recording, salvataggio | Per sessione | Santos | Engineer da formare | Gianchy/Spleen | Santos | DAW/checklist | Sessioni senza errori | Booking | P0 | Media | Media | Audio |
| Mix e mastering | Finalizzare audio | Mix, revisioni, master | Per progetto | Santos | Santos + tecnico formato | Spleen | Santos | DAW | Tempi consegna | File completi | P1 | Bassa | Bassa | Audio avanzato |
| Catalogo | Centralizzare master | Metadata, asset, stati | Settimanale | Santos | Catalog manager da validare | Release owner | Santos | Catalog CSV/DB | Campi completi | File | P0 | Alta | Media | Metadata |
| Metadata | Evitare errori release | ISRC, UPC, credits, explicit | Per release | Santos | Release manager da validare | Catalog manager | Santos | Template | Errori metadata | Split | P0 | Alta | Alta | Precisione |
| Distribuzione | Pubblicare release | Upload, date, territori | Per release | Santos | Release manager | Santos | Santos | Distributor | Puntualita release | Metadata | P0 | Media | Media | Distributor |
| Royalty | Tracciare ricavi | Report, splits, pagamenti | Mensile/trimestrale | Santos | Admin + catalog | Contabile | Santos/Flavio | Sheets | Royalty allocate | Contratti | P1 | Media | Media | Diritti |
| Gestione artisti | Sviluppare progetti | Obiettivi, piani, feedback | Mensile | Santos | Artist development owner | Rigbo/Ivory consultati | Santos | Scorecard | Brani/progetti | Team | P1 | Media | Bassa | A&R |
| Release PM | Portare brani fuori | Timeline, checklist, asset | Settimanale | Santos | Release manager | Content/catalog | Santos | Kanban | Release puntuali | Asset | P0 | Alta | Alta | PM |
| Contenuti | Pubblicare contenuti | Riprese, editing, posting | Settimanale | Santos | Content owner | Rigbo/Ivory/Gianchy | Santos | Calendar | Output pubblicati | Sessioni | P1 | Alta | Media | Social |
| Booking | Saturare studio | Richieste, calendario, conferme | Giornaliera | Santos | Booking owner | Gianchy | Santos | CRM/Calendar | Sessioni prenotate | Prezzi | P0 | Alta | Alta | Organizzazione |
| Customer care | Gestire clienti | Risposte, reminder, follow-up | Giornaliera | Santos | Booking owner | Gianchy | Santos | WhatsApp/CRM | Tempo risposta | CRM | P0 | Alta | Alta | Comunicazione |
| Manutenzione studio | Evitare blocchi | Check attrezzatura, pulizia | Settimanale | Santos | Studio manager | Spleen/Gianchy | Santos/Flavio | Registro | Incidenti | Accessi | P0 | Media | Media | Tecnica |
| Attrezzatura | Proteggere asset | Inventario, stato, prestiti | Mensile | Santos | Studio manager | Spleen | Santos | Registro | Asset tracciati | Inventario | P0 | Media | Bassa | Tecnica |
| Team | Coordinare persone | Meeting, incarichi, KPI | Settimanale | Santos | Operations owner | Flavio | Santos | Task board | Task chiusi | Ruoli | P0 | Media | Media | Management |
| Recruiting | Coprire gap | Freelance/partner | Trimestrale | Santos | Santos/Flavio | Team | Santos/Flavio | Pipeline | Ruoli coperti | Budget | P2 | Media | Bassa | Valutazione |
| Contratti/compliance | Ridurre rischio | Bozze, revisioni pro | Per necessita | Santos | Esterno legale/fiscale | Flavio | Santos/Flavio | Archivio protetto | Rischi chiusi | Professionisti | P0 | Esterna | Bassa | Legale/fiscale |
| Analisi dati | Decidere su numeri | Dashboard, report | Mensile | Santos | Admin/ops | Flavio | Santos | Sheets | Report puntuali | Dati | P1 | Alta | Alta | Data basic |
| Scouting/A&R | Trovare artisti | Segnalazioni, ascolti | Mensile | Santos | A&R leggero da validare | Rigbo/Ivory | Santos | CRM artisti | Lead artisti | Community | P2 | Media | Bassa | Musica/relazioni |
| Partnership | Opportunita locali | Videomaker, eventi, producer | Mensile | Santos | Santos + supporto | Team | Santos | CRM partner | Partner attivi | Offerta | P2 | Media | Bassa | Networking |
| Eventi | Attivare community | Listening, showcase, DJ | Trimestrale | Santos | Event owner futuro | Team | Santos/Flavio | Checklist | Eventi profittevoli | Budget | P3 | Media | Media | Produzione eventi |
| Community | Fidelizzare pubblico | DM, commenti, gruppi | Settimanale | Santos | Content/community owner | Rigbo/Ivory | Santos | Social/CRM | Interazioni qualificate | Contenuti | P2 | Alta | Media | Relazioni |
""")

    write("strategy/vision-and-positioning.md", f"""{HEADER}
# Vision e positioning

Empire24 Records deve posizionarsi come hub indipendente per artisti urbani e creativi, con uno studio reale, processi chiari e una pipeline capace di trasformare idee, sessioni e relazioni in brani, contenuti, release e ricavi.

## Non e
- Una struttura corporate pesante.
- Un archivio caotico di file e chat.
- Un sistema dipendente solo dalla memoria di Santos.

## Deve diventare
- Studio sostenibile.
- Label organizzata.
- Team piccolo con responsabilita misurabili.
- Catalogo tracciato.
- Pipeline commerciale e creativa controllabile.
""")

    write("strategy/business-model.md", f"""{HEADER}
# Business model

## Linee di ricavo
- Studio: registrazione, produzione, mix, mastering, pacchetti, consulenza.
- Label: royalty, servizi artistici, accordi di distribuzione/produzione.
- Santos producer: produzioni, beat, pacchetti completi.
- Santos artista/DJ: release, serate, contenuti.
- Contenuti e format: sponsorizzazioni o servizi futuri, solo dopo validazione.

## Obiettivo minimo
20.000 euro annui iniziali richiedono controllo di lead, conversione, prezzo medio, ricavo orario e saturazione.

## Regola economica
Nessun prezzo va alzato o abbassato senza modello margine/ore/costi.
""")

    write("strategy/delegation-strategy.md", f"""{HEADER}
# Strategia di delega

| Fase | Attivita da delegare | Persona interna potenziale | Alternativa esterna | Formazione | Procedura | Accesso | KPI | Controllo | Rischio | Automazione |
|---|---|---|---|---|---|---|---|---|---|---|
| Subito | Conferme e promemoria sessioni | Gianchy da validare | Assistente virtuale | CRM + script | Booking workflow | Calendar/CRM limitato | No-show, tempo risposta | Review settimanale | Messaggi errati | Reminder automatici |
| Subito | Raccolta file e metadata base | Catalog/release owner da validare | Freelance metadata | Metadata standard | Release checklist | Drive cartella progetto | Campi completi | Santos approva | Errori credits | Form obbligatori |
| Subito | Aggiornamento CRM | Gianchy/Flavio da validare | VA | Pipeline commerciale | CRM model | CRM editor | Lead aggiornati | Report settimanale | Dati incompleti | Moduli lead |
| 30 giorni | Report settimanale operazioni | Flavio da validare | Consulente ops | Dashboard | Weekly ops | Dashboard | Report puntuale | Santos/Flavio | Numeri falsati | Template report |
| 30 giorni | Customer care primo livello | Booking owner | VA | Script e FAQ | Sales process | WhatsApp Business/CRM | Tempo risposta | Campionamento chat | Promesse non autorizzate | Risposte salvate |
| 90 giorni | Gestione operativa studio | Studio manager da validare | Studio assistant | SOP apertura/chiusura | Studio workflows | Chiavi controllate | Sessioni senza Santos | Registro accessi | Danni/accessi | Checklists digitali |
| 90 giorni | Release management standard | Release manager da validare | Freelance label services | Timeline release | Release pipeline | Distributor limitato | Puntualita release | Santos approva | Errori pubblicazione | Task ricorrenti |
| 6 mesi | Manutenzione ordinaria | Spleen/Gianchy da validare | Tecnico audio | Equipment register | Maintenance SOP | Studio tecnico | Incidenti ridotti | Audit mensile | Guasti | Promemoria |
| Non completa | Strategia, direzione artistica, accordi chiave | Santos | Consulenti | N/A | Decision rights | Completo | Qualita decisioni | Flavio consultato | Perdita controllo | Bassa |
""")

    write("strategy/growth-strategy.md", f"""{HEADER}
# Growth strategy

## Prima crescita
1. Riempire calendario studio con servizi base.
2. Convertire clienti studio in pacchetti ricorrenti.
3. Usare sessioni e risultati come contenuti, con consenso.
4. Sviluppare release con workflow ripetibile.
5. Attivare referral da artisti, videomaker, producer e organizzatori locali.

## Vincoli
La crescita non deve aumentare il carico operativo di Santos senza delega o automazione.
""")

    write("strategy/team-development-roadmap.md", f"""{HEADER}
# Team development roadmap

## Step 1 - Mappatura
Interviste individuali, disponibilita, competenze, preferenze, aspettative economiche.

## Step 2 - Prova controllata
Assegnare micro-responsabilita con checklist, owner e KPI per 30 giorni.

## Step 3 - Formalizzazione
Solo dopo risultati misurabili: ruolo, accessi, compenso, responsabilita, backup.

## Step 4 - Revisione trimestrale
Confermare, ridurre o cambiare responsabilita in base a output e sostenibilita.
""")

    write("strategy/hiring-roadmap.md", f"""{HEADER}
# Hiring roadmap

## Non assumere subito full-time
La struttura iniziale deve usare persone chiave, freelance mirati e automazioni leggere.

## Ruoli da valutare prima come freelance/part-time
- Assistente booking/CRM.
- Tecnico audio backup.
- Editor video short-form.
- Consulente contabile/fiscale.
- Legale musica/contratti/privacy.
- Freelance release/metadata.

## Trigger per assumere
- Attivita ricorrente almeno 10 ore/settimana.
- Margine che copre il costo.
- SOP gia documentata.
- KPI chiari.
""")

    write("strategy/risk-register.md", f"""{HEADER}
# Risk register

| Rischio | Area | Probabilita | Impatto | Owner | Mitigazione |
|---|---|---:|---:|---|---|
| Santos rimane owner di tutto | Organizzazione | Alta | Alto | Santos/Flavio | Deleghe 30/90 giorni |
| Accesso studio informale | Studio | Alta | Alto | Studio manager proposto | Access policy e registro |
| Prezzi sotto costo | Finanza | Media | Alto | Santos/Flavio | Unit economics |
| Metadata errati | Label | Media | Alto | Release manager | Checklist e approvazione |
| Conflitti artista/operatore | Team | Media | Medio | Santos | RACI e decision rights |
| Dati sensibili in Git | Sicurezza | Media | Alto | Admin | Matrice permessi e archivi protetti |
| Contratti non validati | Compliance | Alta | Alto | Santos/Flavio | Professionisti qualificati |
""")

    write("strategy/12-month-plan.md", f"""{HEADER}
# Piano a 12 mesi

## Trimestre 1
Sistema minimo: ruoli, CRM, catalogo, studio workflow, accessi, dashboard base.

## Trimestre 2
Deleghe stabili: booking, CRM, release checklist, contenuti, manutenzione ordinaria.

## Trimestre 3
Ottimizzazione economica: prezzi, pacchetti, referral, partnership, calendario release.

## Trimestre 4
Scala controllata: piu sessioni gestibili senza Santos, catalogo pulito, dashboard affidabile, valutazione no-code/app custom.
""")

    write("organization/org-chart-current.md", f"""{HEADER}
# Organigramma attuale

```text
Santos
|- Direzione strategica
|- Direzione creativa
|- Studio operations
|- Produzione musicale / recording / mix
|- Release management
|- Commerciale / customer care
|- Controllo economico

Flavio - socio operativo, responsabilita da validare
Gianchy - persona chiave, ruolo da validare
Rigbo - artista + persona chiave, ruolo operativo da validare
Ivory - artista + persona chiave, ruolo operativo da validare
Spleen - persona chiave, ruolo da validare
```

## Criticita
L'organigramma attuale e troppo centrato su Santos e non distingue ancora proprieta societaria, ruolo artistico e responsabilita operativa.
""")

    write("organization/org-chart-target.md", f"""{HEADER}
# Organigrammi target

## Minimo prossimi 6 mesi
```text
Santos - Fondatore / Direzione artistica / Strategia
Flavio - Socio operativo / controllo operativo da validare
|- Booking + CRM owner da validare
|- Studio operations owner da validare
|- Release/catalog owner da validare
|- Content/community contributors da validare
```

## Obiettivo 12-24 mesi
```text
Santos + Flavio - Direzione e decisioni economiche principali
|- Studio Manager
|- Release & Catalog Manager
|- Content / Marketing Coordinator
|- Admin & Finance Support
|- Artist Development / A&R leggero
|- Freelance: legal, fiscal, video, tech audio
```

## Regola
Una persona puo coprire piu ruoli nella fase iniziale, ma ogni ruolo deve avere ore, KPI, accessi e limiti distinti.
""")

    write("organization/responsibility-matrix.md", f"""{HEADER}
# Matrice RACI

Legenda: R esegue, A approva, C consultato, I informato, B backup.

| Processo | R | A | C | I | B | Note rischio |
|---|---|---|---|---|---|---|
| Strategia e budget | Santos/Flavio | Santos/Flavio | Team | Team | Nessuno | Decisione societaria |
| Booking sessione | Booking owner da validare | Santos | Flavio | Cliente | Gianchy da validare | Santos coinvolto solo eccezioni |
| Sessione recording | Santos o engineer formato | Santos | Cliente/artista | Booking owner | Spleen da validare | Qualita e backup obbligatori |
| Incasso sessione | Booking/Admin | Flavio da validare | Santos | Cliente | Santos | Mai consegnare senza stato pagamento |
| Catalogo brano | Catalog manager da validare | Santos | Artista/producer | Release owner | Release owner | Metadata incompleti bloccano release |
| Release upload | Release manager | Santos | Catalog/content | Artisti | Catalog manager | Artista non approva da solo la propria release |
| Campagna contenuti | Content owner | Santos | Rigbo/Ivory/Gianchy | Team | Content backup | Separare contenuti personali/label |
| Accesso studio | Studio manager | Santos/Flavio | Owner sessione | Team autorizzato | Flavio | Registro accessi obbligatorio |
| Manutenzione attrezzatura | Studio manager/Spleen da validare | Santos | Tecnico esterno | Team | Gianchy | Danni e guasti vanno registrati |
| Royalty e splits | Admin/catalog | Santos/Flavio | Contabile/legale | Artisti interessati | Flavio | Da validare legalmente/fiscalmente |

## Casi da correggere
- Santos e coinvolto inutilmente in reminder, raccolta file, CRM e report base.
- Owner mancanti: booking, catalog, release, content, finance support, studio manager.
- Potenziale conflitto: artisti coinvolti in approvazione dei propri asset senza controllo esterno.
""")

    write("organization/decision-rights.md", f"""{HEADER}
# Decision rights

| Decisione | Owner proposta | Richiede Santos | Richiede Flavio | Note |
|---|---|---|---|---|
| Prezzi e sconti fuori listino | Santos/Flavio | Si | Si | Da definire soglia |
| Conferma sessione standard | Booking owner | No, se regole rispettate | No | Dopo formazione |
| Accesso autonomo allo studio | Santos/Flavio | Si | Si | Registro obbligatorio |
| Pubblicazione release | Santos | Si | No, salvo budget | Checklist completa |
| Spesa attrezzatura | Santos/Flavio | Si | Si | Soglia da definire |
| Contenuto social standard | Content owner | Solo campagne sensibili | No | Linee guida brand |
| Contratti, privacy, lavoro, fiscalita | Santos/Flavio + professionista | Si | Si | Non decidere senza consulenza |
""")

    write("organization/meeting-system.md", f"""{HEADER}
# Sistema riunioni leggero

| Riunione | Partecipanti | Durata | Frequenza | Agenda | Input | Decisioni attese | Verbale | Follow-up |
|---|---|---:|---|---|---|---|---|---|
| Briefing operativo | Santos, Flavio, owner P0 | 30 min | Settimanale | Priorita, blocchi, KPI | Dashboard | Task settimana | Template meeting | Task board |
| Label/release | Santos, release/catalog, artisti interessati | 30 min | Settimanale o per release | Stato brani, asset, deadline | Release checklist | Go/no-go | Note release | Timeline |
| Studio | Studio/booking owner, Santos o Flavio | 20 min | Settimanale | Prenotazioni, problemi, manutenzione | Registro sessioni | Azioni studio | Log studio | Checklist |
| Contenuti | Santos, content owner, contributor | 30 min | Settimanale | Calendario, asset, pubblicazioni | Content calendar | Contenuti da produrre | Content brief | Kanban |
| Economica | Santos, Flavio, admin/contabile se serve | 45 min | Mensile | Ricavi, costi, cassa, margini | Finance dashboard | Correzioni | Report mensile | Roadmap |
| Strategica | Santos, Flavio | 60 min | Trimestrale | Direzione, team, investimenti | KPI trimestre | Priorita 90 giorni | Decision log | ROADMAP |
""")

    write("organization/onboarding.md", f"""{HEADER}
# Onboarding collaboratori

1. Leggere README e AGENTS.
2. Firmare o validare documenti necessari con professionisti qualificati.
3. Ricevere solo gli accessi necessari.
4. Leggere SOP del ruolo.
5. Completare una prova con supervisione.
6. Accettare KPI, scadenze e modalita di rendicontazione.
7. Registrare backup e procedura di escalation.
""")

    write("organization/compensation-models.md", f"""{HEADER}
# Modelli collaborazione e compenso

Documento non contrattuale. Ogni modello va validato da consulente fiscale, legale e del lavoro.

| Modello | Quando usarlo | Criteri | Rischi | Validazione |
|---|---|---|---|---|
| Socio operativo | Responsabilita societaria reale | Quote, decisioni, tempo, rischio | Conflitti governance | Legale/societaria |
| Artista | Progetti musicali | Master, royalty, obblighi promo | Diritti non chiari | Legale musica |
| Occasionale | Task singolo | Output, compenso, tempi | Continuita mascherata | Fiscale/lavoro |
| Continuativo | Attivita ricorrente | Ore, KPI, responsabilita | Rapporto non corretto | Consulente lavoro |
| Freelance | Competenza specifica | Deliverable, prezzo, licenza | Qualita/copyright | Contratto |
| Revenue share | Ricavi condivisi | Fonte ricavo, percentuali, durata | Calcoli opachi | Legale/fiscale |
| Royalty | Brani/release | Splits, master, publishing | Dispute | Legale musica |
| Rimborso spese | Costi documentati | Ricevute, autorizzazione | Abusi | Fiscale |
| Collaborazione gratuita limitata | Test o community | Durata breve, confini chiari | Aspettative non pagate | Legale/lavoro |
""")

    write("organization/conflict-management.md", f"""{HEADER}
# Gestione conflitti

## Principi
- Separare amicizia, collaborazione artistica, responsabilita operativa e proprieta societaria.
- Gli artisti non approvano da soli budget, metadata, qualita o contenuti che li riguardano.
- Ogni conflitto economico o sui diritti va sospeso e validato con documenti.

## Procedura
1. Registrare il problema.
2. Identificare ruoli coinvolti.
3. Verificare decision rights.
4. Proporre soluzione scritta.
5. Se riguarda soldi, diritti o societa: Santos + Flavio + professionista se necessario.
""")

    write("organization/performance-management.md", f"""{HEADER}
# Performance management

## Regola
Valutare persone e ruoli su output misurabili, non su intenzioni o vicinanza personale.

## Criteri
- Puntualita.
- Qualita.
- Aggiornamento registri.
- Capacita di lavorare con checklist.
- Riduzione carico Santos.
- Rispetto accessi e confini.

## Cadenza
Revisione breve mensile per ruoli P0, revisione trimestrale per responsabilita piu ampie.
""")

    for key, p in people.items():
        write(f"organization/people/{key}.md", f"""{HEADER}
# {p['name']}

## Fotografia del ruolo attuale
{p['known']}

## Ruolo artistico
{p['artist']}

## Eventuale ruolo societario
{p['company']}

## Attivita gia svolte
Da confermare tramite intervista interna.

## Competenze confermate
{p['confirmed']}

## Competenze da verificare
{p['verify']}

## Disponibilita settimanale da verificare
Non disponibile. Inserire ore realistiche, giorni, fasce orarie e vincoli.

## Obiettivi personali
Da raccogliere in intervista.

## Attivita preferite
Da raccogliere in intervista.

## Attivita non desiderate
Da raccogliere in intervista.

## Livello responsabilita consigliato iniziale
Micro-responsabilita con prova di 30 giorni, salvo Santos che mantiene direzione e Flavio che e socio operativo ma con responsabilita da validare.

## Livello autonomia consigliato
Limitato finche non sono confermati competenze, disponibilita, accessi, KPI e procedure.

## Responsabilita possibili
Vedere `organization/responsibility-matrix.md` e `strategy/delegation-strategy.md`.

## Responsabilita consigliate
{p['recommended']}

## Responsabilita da evitare
{p['avoid']}

## KPI possibili
- Task completati entro scadenza.
- Registri aggiornati senza solleciti.
- Errori o rilavorazioni.
- Ore operative sottratte a Santos.
- Output specifici del ruolo assegnato.

## Formazione necessaria
SOP di ruolo, strumenti condivisi, privacy base, gestione file, standard qualita, escalation.

## Rischi di sovrapposizione
Confondere contributo artistico, operativo, societario e personale.

## Domande da sottoporre
1. Quante ore reali puoi dedicare ogni settimana?
2. Quali attivita sai gia fare senza supervisione?
3. Quali attivita vuoi imparare?
4. Quali responsabilita non vuoi?
5. Sei disponibile a scadenze, KPI e strumenti condivisi?
6. Quali aspettative economiche hai?
""")

    scorecards = {
        "founder-strategy-director": ("Founder / Strategy Director", "Definire priorita, direzione artistica, investimenti e relazioni ad alto valore.", "Santos", "5-10 ore gestione, escluse ore creative"),
        "operations-coordinator": ("Operations Coordinator", "Far avanzare task, registri, checklist e meeting senza dipendere da Santos.", "Flavio o persona da validare", "4-8 ore"),
        "studio-manager": ("Studio Manager", "Mantenere lo studio prenotabile, sicuro, ordinato e operativo.", "Gianchy/Spleen da validare", "4-10 ore"),
        "booking-crm-owner": ("Booking & CRM Owner", "Trasformare richieste in sessioni pagate e tracciate.", "Gianchy o supporto esterno da validare", "3-6 ore"),
        "release-manager": ("Release Manager", "Portare release dalla selezione al post-release rispettando timeline e asset.", "Da validare", "3-6 ore"),
        "catalog-manager": ("Catalog Manager", "Tenere master, metadata, asset, split e stati sempre aggiornati.", "Da validare", "2-5 ore"),
        "content-manager": ("Content Manager", "Pianificare e pubblicare contenuti utili a studio, label e artisti.", "Ivory/Rigbo/Gianchy da validare", "4-8 ore"),
        "admin-finance-support": ("Admin & Finance Support", "Tenere sotto controllo incassi, costi, margini e documenti interni.", "Flavio o esterno", "2-4 ore"),
        "artist-development-support": ("Artist Development Support", "Supportare crescita artisti, scouting e sessioni creative.", "Rigbo/Ivory/Spleen da validare", "2-5 ore"),
    }
    for slug, (title, mission, owner, hours) in scorecards.items():
        write(f"organization/role-scorecards/{slug}.md", f"""{HEADER}
# Role scorecard - {title}

## Missione
{mission}

## Owner proposto
{owner}. Da validare prima di formalizzare.

## Risultati attesi
- Output completati secondo checklist.
- Registri aggiornati.
- Riduzione lavoro operativo di Santos.
- Comunicazione chiara su ritardi e blocchi.

## Attivita ricorrenti
Task di ruolo, aggiornamento dati, report breve, escalation.

## KPI
- Puntualita task.
- Errori o rilavorazioni.
- Registro aggiornato.
- Output settimanali.

## Competenze
Organizzazione, affidabilita, uso strumenti condivisi, comunicazione, rispetto confini.

## Autonomia decisionale
Bassa all'inizio; cresce solo dopo prova e decision rights confermati.

## Accessi necessari
Solo strumenti e cartelle necessari al ruolo.

## Attivita vietate senza autorizzazione
Sconti fuori policy, contratti, accessi a dati finanziari/contrattuali, pubblicazioni finali, uso studio fuori registro.

## Compenso ipotizzato
Da definire: rimborso, fisso leggero, per sessione, per risultato o revenue share. Richiede validazione fiscale/legale.

## Ore settimanali richieste
{hours}.

## Periodo di prova
30 giorni con checklist e revisione.

## Criteri valutazione
Output, affidabilita, precisione dati, autonomia, comunicazione.

## Possibili conflitti
Ruolo artistico personale, rapporti di amicizia, interessi economici, approvazione del proprio lavoro.

## Backup
Da indicare prima di rendere il ruolo critico.
""")

    write("organization/internal-interview-template.md", f"""{HEADER}
# Intervista interna persone chiave

1. Quali sono i tuoi obiettivi personali nei prossimi 12 mesi?
2. Quante ore puoi dedicare a Empire24 ogni settimana?
3. In quali giorni/fasce orarie sei disponibile?
4. Quali competenze puoi usare subito?
5. Quali competenze vuoi sviluppare?
6. Quali attivita preferisci?
7. Quali attivita non vuoi fare?
8. Quali responsabilita desideri?
9. Quali responsabilita non vuoi assumere?
10. Quali aspettative economiche hai?
11. Accetti scadenze, KPI e rendicontazione?
12. Accetti strumenti condivisi e registri obbligatori?
13. Hai conflitti di interesse da dichiarare?
14. Quali accessi ti servirebbero e perche?
15. Quale contributo concreto puoi dare nei prossimi 30 giorni?
""")

    write("label/catalog-management.md", f"""{HEADER}
# Catalog management

## Obiettivo
Creare un catalog master centralizzato per ogni brano, evitando file dispersi, metadata incompleti e diritti non tracciati.

## Stati standard
idea, demo, registrato, editing, mix, master, metadata incomplete, pronto, programmato, pubblicato, in promozione, catalogo, sospeso, archiviato.

## Procedura aggiornamento
1. Creare catalog ID.
2. Compilare campi obbligatori.
3. Collegare master, instrumental, stems, artwork e documenti.
4. Verificare split, proprieta master e autorizzazioni.
5. Aggiornare stato.
6. Far approvare a Santos prima di release o archiviazione.

## Owner
Catalog manager da validare. Santos approva campi critici.
""")

    write("label/metadata-standard.md", f"""{HEADER}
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
""")

    write("label/release-pipeline.md", f"""{HEADER}
# Release pipeline

## Timeline standard a ritroso
| Quando | Passaggio | Owner | Approvatore | Dipendenze | Criterio completamento | Ritardo | Backup |
|---|---|---|---|---|---|---|---|
| T-8 settimane | Selezione brano | Santos | Santos | Demo/master | Brano scelto | Spostare release | Nessuno |
| T-7 | Split sheet e autorizzazioni | Release manager | Santos | Credits | Split completi | Blocco upload | Catalog manager |
| T-6 | Finalizzazione audio | Santos/engineer | Santos | Sessioni | Master approvato | Nuova data | Spleen da validare |
| T-5 | Metadata e artwork brief | Catalog/release | Santos | Credits/audio | Campi completi | Escalation Santos | Content owner |
| T-4 | Upload distributore | Release manager | Santos | UPC/ISRC/artwork | Release programmata | Shift date | Catalog manager |
| T-3 | Pitch e piano marketing | Content/release | Santos | Link/pre-save | Piano approvato | Ridurre campagna | Content backup |
| T-2 | Produzione contenuti | Content owner | Santos | Asset | Contenuti pronti | Priorita short | Contributor |
| T-1 | Pre-save e reminder | Release manager | Santos | Link | Checklist pronta | Push manuale | Booking/CRM |
| Release day | Pubblicazione e controllo link | Release manager | Santos | Distributor | Link verificati | Ticket distributor | Catalog manager |
| T+1 settimana | Monitoraggio e report | Release manager | Santos/Flavio | Dati piattaforme | Report completato | Review mensile | Admin |
| T+4 settimane | Archiviazione | Catalog manager | Santos | Asset/report | Cartella completa | Escalation | Release manager |

## Tipologie release
- Santos artista: Santos approva creativamente, release manager gestisce timeline.
- Rigbo/Ivory: artista consultato, Santos approva release label.
- Altri futuri: non pubblicare senza scheda artista, accordo e split.
- Collaborazioni: chiarire master, credits, autorizzazioni e budget prima del caricamento.
- Produzioni senza contratto artistico completo: separare servizio pagato da responsabilita label.
""")

    for rel, title in {
        "artist-management.md": "Artist management",
        "artist-development.md": "Artist development",
        "rights-and-splits.md": "Rights and splits",
        "royalty-workflow.md": "Royalty workflow",
        "distributor-workflow.md": "Distributor workflow",
        "release-calendar.md": "Release calendar",
        "asset-management.md": "Asset management",
    }.items():
        write(f"label/{rel}", f"""{HEADER}
# {title}

## Obiettivo
Gestire questa area con dati tracciati, owner chiaro e checklist.

## Owner provvisorio
Da validare. Santos approva decisioni artistiche, economiche, diritti e pubblicazioni finali.

## Processo minimo
1. Registrare input.
2. Verificare dati obbligatori.
3. Collegare asset/documenti.
4. Aggiornare stato.
5. Escalare rischi o mancanze.

## KPI
- Completezza dati.
- Puntualita.
- Errori evitati.
- Ore operative non dipendenti da Santos.
""")

    write("studio/operating-model.md", f"""{HEADER}
# Operating model studio

## Flusso cliente completo
1. Acquisizione contatto.
2. Qualificazione.
3. Preventivo.
4. Prenotazione.
5. Conferma.
6. Preparazione sessione.
7. Accoglienza.
8. Registrazione.
9. Salvataggio e backup.
10. Pagamento.
11. Consegna.
12. Richiesta recensione.
13. Proposta servizi successivi.
14. Aggiornamento CRM.
15. Follow-up.

## Owner
Santos oggi. Obiettivo: booking/studio owner da validare per le parti standard.
""")

    write("studio/access-management.md", f"""{HEADER}
# Sistema accesso studio

## Livelli accesso
| Livello | Chi | Permessi | Limiti |
|---|---|---|---|
| L0 Nessun accesso | Ospiti/clienti | Solo con accompagnamento | Mai soli |
| L1 Artista accompagnato | Artisti autorizzati | Presenza in sessione | No chiavi, no attrezzatura senza owner |
| L2 Collaboratore operativo | Persona formata | Apertura limitata, checklist | Solo orari autorizzati |
| L3 Tecnico/engineer | Persona formata | Sessioni e attrezzatura assegnata | Backup obbligatorio |
| L4 Direzione | Santos/Flavio | Accesso completo | Registro comunque consigliato |

## Regole
- Divieto di condividere chiavi o credenziali.
- Ospiti registrati prima dell'ingresso.
- Danni registrati entro la giornata.
- Chiusura con checklist e foto se richiesto.
- Revoca immediata in caso di uso non autorizzato.
- Smarrimento chiavi: avviso immediato a Santos/Flavio, valutazione cambio serratura.
""")

    write("studio/booking-workflow.md", sop("Booking sessione", "Booking owner da validare", "Sessioni prenotate, no-show, conversione lead"))
    write("studio/session-workflow.md", sop("Gestione sessione", "Santos o engineer formato", "Sessioni concluse senza errori di file, pagamento o qualita"))
    write("studio/opening-plan.md", f"""{HEADER}
# Opening plan studio

## P0 prima apertura
- Inventario attrezzatura.
- Access policy.
- Booking workflow.
- Prezzi e pacchetti provvisori.
- Registro incassi.
- Backup file.
- Pulizia e sicurezza.
- Privacy e liberatorie da validare.

## P1 entro 30 giorni
- CRM attivo.
- Calendario prenotazioni condiviso.
- Recensioni e referral.
- Content capture con consenso.
""")

    write("studio/opening-checklist.md", f"""{HEADER}
# Opening checklist

- [ ] Regia pronta.
- [ ] Vocal booth pronta.
- [ ] Main room ordinata.
- [ ] Computer, interfaccia, microfoni e cuffie testati.
- [ ] Template sessione pronto.
- [ ] Storage e backup disponibili.
- [ ] Registro accessi pronto.
- [ ] Metodo pagamento confermato.
- [ ] Pulizia completata.
- [ ] Emergenze e contatti visibili.
""")

    for rel, title in {
        "services.md": "Servizi studio",
        "capacity-plan.md": "Capacity plan",
        "responsibilities.md": "Responsabilita studio",
        "client-experience.md": "Client experience",
        "equipment-register.md": "Equipment register",
        "maintenance-register.md": "Maintenance register",
        "incident-management.md": "Incident management",
        "studio-kpis.md": "Studio KPI",
    }.items():
        write(f"studio/{rel}", f"""{HEADER}
# {title}

## Obiettivo
Rendere lo studio economicamente sostenibile, ordinato e progressivamente meno dipendente dalla presenza continua di Santos.

## Campi/azioni minime
- Owner.
- Registro aggiornato.
- Frequenza controllo.
- KPI.
- Escalation.

## Note
Le assegnazioni a Gianchy, Spleen, Rigbo o Ivory sono proposte da validare, non responsabilita definitive.
""")

    sop_map = {
        "apertura-studio": ("Apertura studio", "Studio manager da validare", "Aperture senza anomalie"),
        "chiusura-studio": ("Chiusura studio", "Studio manager da validare", "Chiusure complete"),
        "preparazione-sala": ("Preparazione sala", "Studio manager da validare", "Tempo setup"),
        "controllo-attrezzatura": ("Controllo attrezzatura", "Spleen/Gianchy da validare", "Guasti registrati"),
        "accoglienza-cliente": ("Accoglienza cliente", "Booking owner da validare", "Soddisfazione cliente"),
        "naming-file": ("Naming dei file", "Engineer/session owner", "File trovabili"),
        "backup-sessione": ("Backup sessione", "Engineer/session owner", "Zero file persi"),
        "incasso": ("Incasso", "Booking/Admin", "Pagamenti tracciati"),
        "mancato-pagamento": ("Mancato pagamento", "Booking/Admin", "Crediti risolti"),
        "cancellazione": ("Cancellazione", "Booking owner", "No-show ridotti"),
        "ritardo": ("Ritardo", "Booking owner", "Ritardi gestiti"),
        "danno-attrezzatura": ("Danno attrezzatura", "Studio manager", "Danni registrati"),
        "emergenza": ("Emergenza", "Persona presente", "Incidenti gestiti"),
        "manutenzione": ("Manutenzione", "Studio manager", "Controlli puntuali"),
        "pulizia": ("Pulizia", "Studio manager", "Studio pronto"),
        "passaggio-consegne": ("Passaggio di consegne", "Owner uscente", "Task senza perdita dati"),
        "accesso-autonomo": ("Accesso autonomo al locale", "Santos/Flavio", "Accessi autorizzati"),
        "uso-persone-chiave": ("Utilizzo studio da persone chiave", "Studio manager", "Uso tracciato"),
        "uso-artisti": ("Utilizzo studio da artisti", "Studio manager", "Uso accompagnato"),
        "uso-senza-santos": ("Utilizzo studio senza Santos", "Studio manager formato", "Sessioni senza Santos sicure"),
        "controllo-qualita": ("Controllo qualita", "Santos o tecnico formato", "Revisioni ridotte"),
    }
    for slug, args in sop_map.items():
        write(f"operations/sops/{slug}.md", sop(*args))

    write("operations/process-map.md", f"""{HEADER}
# Process map

## Processi P0
- Booking e sessioni studio.
- Accesso studio.
- Catalogo master.
- Release pipeline.
- CRM lead/clienti.
- Incassi e pagamenti.
- Backup e naming file.

## Processi P1
- Contenuti.
- Report mensile.
- Referral.
- Manutenzione programmata.
""")

    write("operations/sop-index.md", f"""{HEADER}
# SOP index

Le SOP operative sono in `operations/sops/`.

## P0
- apertura-studio
- chiusura-studio
- accoglienza-cliente
- naming-file
- backup-sessione
- incasso
- mancato-pagamento
- cancellazione
- accesso-autonomo
- uso-senza-santos
- controllo-qualita

## P1
- manutenzione
- pulizia
- passaggio-consegne
- ritardo
- danno-attrezzatura
""")

    write("operations/weekly-operations.md", f"""{HEADER}
# Weekly operations

## Input
CRM, calendario sessioni, release checklist, contenuti, incassi, problemi studio.

## Agenda
1. KPI settimana.
2. Sessioni previste.
3. Release e asset bloccanti.
4. Lead e follow-up.
5. Deleghe e task.
6. Rischi o decisioni.

## Output
Task owner + scadenza, blocchi escalati, registri aggiornati.
""")

    write("operations/monthly-operations.md", f"""{HEADER}
# Monthly operations

## Output minimo
- Ricavi per linea.
- Costi e cassa.
- Margine per servizio.
- Sessioni, saturazione, conversione.
- Release puntuali.
- Ore operative ancora dipendenti da Santos.
- Decisioni richieste a Santos e Flavio.
""")

    write("operations/escalation-matrix.md", f"""{HEADER}
# Escalation matrix

| Problema | Primo livello | Secondo livello | Decisione finale |
|---|---|---|---|
| Cliente in ritardo | Booking owner | Studio manager | Santos |
| Mancato pagamento | Booking/Admin | Flavio | Santos/Flavio |
| Guasto tecnico | Studio manager | Tecnico esterno | Santos |
| Metadata incompleti | Catalog manager | Release manager | Santos |
| Conflitto artistico | Owner progetto | Santos | Santos |
| Contratto/diritti/fisco | Santos/Flavio | Professionista | Santos/Flavio |
""")

    write("operations/handoff-system.md", f"""{HEADER}
# Handoff system

Ogni passaggio di consegne deve indicare:
- progetto/sessione;
- stato;
- ultimo file valido;
- prossima azione;
- scadenza;
- owner;
- rischi;
- link al registro;
- cosa non fare senza autorizzazione.
""")

    write("operations/quality-control.md", f"""{HEADER}
# Quality control

## Studio
File salvati, backup, pagamento, cliente informato, CRM aggiornato.

## Release
Audio approvato, metadata completi, artwork, split, distributor, link, piano contenuti.

## Contenuti
Brand coerente, diritti immagini/audio, consenso persone riprese, CTA chiara.
""")

    for name in ["session-checklist", "release-checklist", "access-checklist", "content-checklist"]:
        write(f"operations/checklists/{name}.md", f"""{HEADER}
# {name}

- [ ] Owner assegnato.
- [ ] Input disponibile.
- [ ] Scadenza definita.
- [ ] Dati aggiornati nel registro.
- [ ] Output verificato.
- [ ] Eccezioni escalated.
""")

    write("commercial/crm-model.md", f"""{HEADER}
# CRM minimo

## Entita
Lead, clienti, artisti, collaboratori, partner, sessioni, preventivi, pagamenti, follow-up, opportunita perse.

## Pipeline lead
nuovo, qualificato, preventivo inviato, follow-up, prenotato, pagato, completato, upsell proposto, ricorrente, perso, non adatto.

## Campi minimi
ID, nome, contatto, canale, interesse, budget, stato, prossima azione, owner, data ultimo contatto, note, privacy/consenso da verificare.
""")

    write("commercial/pricing-model.md", f"""{HEADER}
# Pricing model

## Prezzi indicativi attuali
- Registrazione: 50 euro per 2h.
- Mix/master: 50-100 euro.
- Produzione custom: da 100 euro.
- DJ set Santos: circa 100 euro.

## Formula controllo
Ricavo orario = prezzo / ore totali.
Margine lordo = prezzo - costi variabili.
Margine operativo = prezzo - costi variabili - quota costi fissi - compensi.
Prezzo minimo sostenibile = costi variabili + quota costi fissi + compenso minimo + margine obiettivo.

## Decisione
Non modificare i prezzi finche non sono raccolti dati reali su almeno 10 sessioni o 30 giorni di attivita.
""")

    write("commercial/packages.md", f"""{HEADER}
# Pacchetti

## Bozze da validare
- Sessione recording base.
- Recording + editing.
- Mix/master singolo.
- Produzione completa.
- Pacchetto 4 sessioni mensili.
- Pacchetto artista: produzione + contenuti + release checklist.

## Regola
Ogni pacchetto deve indicare cosa include, cosa esclude, revisioni, tempi, prezzo, pagamento e consegna.
""")

    for rel, title in {
        "lead-pipeline.md": "Lead pipeline",
        "sales-process.md": "Sales process",
        "client-retention.md": "Client retention",
        "referral-system.md": "Referral system",
        "partnerships.md": "Partnerships",
    }.items():
        write(f"commercial/{rel}", f"""{HEADER}
# {title}

## Processo minimo
1. Registrare contatto in CRM.
2. Qualificare richiesta.
3. Proporre prossimo step.
4. Fare follow-up entro 48 ore.
5. Registrare esito.

## KPI
Conversione, tempo risposta, valore medio, clienti ricorrenti, opportunita perse con motivo.
""")

    write("commercial/quote-template.md", f"""{HEADER}
# Modello preventivo

## Campi
- Cliente:
- Servizio richiesto:
- Data proposta:
- Prezzo:
- Cosa include:
- Cosa non include:
- Revisioni:
- Metodo pagamento:
- Politica cancellazione:
- Validita preventivo:
- Owner:
""")

    write("commercial/contact-scripts.md", f"""{HEADER}
# Script contatto

## Instagram/WhatsApp - prima risposta
Ciao, grazie per aver scritto a Empire24. Per capire bene la richiesta mi servono: servizio, brano/progetto, data ideale, budget indicativo e riferimento audio. Poi ti confermo disponibilita e proposta.

## Follow-up
Ciao, ti aggiorno sulla richiesta: possiamo procedere con [servizio] in data [data]. Per bloccare la sessione serve conferma entro [scadenza] e pagamento/anticipo secondo regole concordate.

## Dopo sessione
Grazie per essere passato in studio. Se vuoi, il prossimo step consigliato e [mix/revisione/nuova sessione/contenuto]. Ti mando riepilogo e file secondo quanto concordato.
""")

    for rel, title in {
        "content-system.md": "Content system",
        "content-pipeline.md": "Content pipeline",
        "channel-strategy.md": "Channel strategy",
        "campaign-template.md": "Campaign template",
        "artist-release-marketing.md": "Artist release marketing",
        "studio-marketing.md": "Studio marketing",
        "format-development.md": "Format development",
        "content-responsibilities.md": "Content responsibilities",
    }.items():
        write(f"marketing/{rel}", f"""{HEADER}
# {title}

## Obiettivo
Usare contenuti per vendere lo studio, sostenere release, mostrare competenza e costruire community.

## Processo
1. Brief.
2. Ripresa o raccolta asset.
3. Editing.
4. Approvazione.
5. Pubblicazione.
6. Misurazione.

## KPI
Contenuti pubblicati, richieste generate, conversioni, costanza, costo per contenuto, contenuti riutilizzabili.

## Nota
Like e vanity metrics non sostituiscono lead, clienti, release puntuali o ricavi.
""")

    write("finance/studio-unit-economics.md", f"""{HEADER}
# Studio unit economics

## Modello per servizio
| Campo | Descrizione |
|---|---|
| Servizio | Registrazione, mix/master, produzione completa |
| Prezzo | Prezzo pagato |
| Ore Santos | Tempo diretto Santos |
| Ore altri | Tempo team/collaboratori |
| Costi variabili | Consumabili, fee, collaboratori |
| Quota costi fissi | Affitto, utenze, software, ammortamento |
| Margine lordo | Prezzo - costi variabili |
| Margine operativo | Prezzo - costi variabili - quota fissi - compensi |
| Ricavo orario | Prezzo / ore totali |
| Prezzo minimo | Costi + compenso minimo + margine obiettivo |
| Prezzo consigliato | Da definire dopo dati reali |
""")

    for rel, title in {
        "chart-of-accounts.md": "Chart of accounts interno",
        "revenue-model.md": "Revenue model",
        "cost-model.md": "Cost model",
        "cashflow-model.md": "Cashflow model",
        "label-unit-economics.md": "Label unit economics",
        "release-budget.md": "Release budget",
        "payment-control.md": "Payment control",
        "compensation-control.md": "Compensation control",
        "financial-kpis.md": "Financial KPI",
    }.items():
        write(f"finance/{rel}", f"""{HEADER}
# {title}

## Scopo
Controllo di gestione interno. Non sostituisce contabilita fiscale ufficiale.

## Separare sempre
- Studio Ponte San Giovanni.
- Label.
- Santos producer.
- Santos artista.
- Santos DJ.
- Singoli progetti artistici.
- Contenuti e marketing.
- Format audiovisivi futuri.

## Campi minimi
Ricavi, costi fissi, costi variabili, crediti, debiti, incassi, pagamenti, ore, margine, budget, rimborsi, anticipi, recupero costi, investimenti.
""")

    kpis = [
        ("Fatturato mensile", "Somma ricavi incassati o fatturati nel mese", "Finance register", "Mensile", "Flavio/Admin da validare", ">= 1.667 euro medio per obiettivo 20k annui", "< 1.000 euro"),
        ("Margine lordo", "Ricavi - costi variabili", "Finance", "Mensile", "Admin", "positivo e crescente", "negativo"),
        ("Cassa disponibile", "Saldo liquidita disponibile", "Banca/cassa", "Settimanale", "Santos/Flavio", "coprire 60 giorni costi", "< 30 giorni"),
        ("Sessioni prenotate", "Numero sessioni confermate", "CRM/calendar", "Settimanale", "Booking owner", "trend crescente", "0-1/settimana"),
        ("Occupazione studio", "Ore prenotate / ore disponibili", "Calendar", "Settimanale", "Studio manager", "30-50% iniziale", "< 15%"),
        ("Ricavo medio cliente", "Ricavi / clienti paganti", "CRM/finance", "Mensile", "Admin", "crescente", "sotto prezzo base"),
        ("Ricavo medio ora", "Ricavi / ore lavorate", "Timesheet", "Mensile", "Admin", "sopra soglia minima", "sotto costo ora"),
        ("Tasso conversione", "Clienti paganti / lead qualificati", "CRM", "Mensile", "Commercial owner", ">= 20%", "< 10%"),
        ("Clienti ricorrenti", "Clienti con 2+ acquisti", "CRM", "Mensile", "Booking owner", ">= 20%", "0"),
        ("Puntualita release", "Release puntuali / release pianificate", "Release calendar", "Mensile", "Release manager", ">= 80%", "< 60%"),
        ("Brani completati", "Brani in stato master/pronto", "Catalog", "Mensile", "Catalog manager", "target mensile da definire", "0"),
        ("Contenuti pubblicati", "Post/short/video pubblicati", "Content calendar", "Settimanale", "Content owner", ">= 3/settimana", "< 1/settimana"),
        ("Crescita catalogo", "Nuovi brani catalogati", "Catalog", "Mensile", "Catalog manager", "costante", "nessun update"),
        ("Attivita delegate", "Task P0 eseguiti da non-Santos", "Task board", "Settimanale", "Operations", "aumento mensile", "tutto Santos"),
        ("Ore dipendenti da Santos", "Ore operative non strategiche svolte da Santos", "Timesheet", "Settimanale", "Santos", "riduzione", "nessuna riduzione"),
    ]
    kpi_table = "\n".join([f"| {a} | {b} | {c} | {d} | {e} | {f} | {g} |" for a,b,c,d,e,f,g in kpis])
    write("dashboards/executive-dashboard.md", f"""{HEADER}
# Executive dashboard

| KPI | Formula | Fonte dati | Frequenza | Responsabile | Target iniziale | Soglia allarme |
|---|---|---|---|---|---|---|
{kpi_table}
""")

    for rel, title in {
        "label-dashboard.md": "Label dashboard",
        "studio-dashboard.md": "Studio dashboard",
        "sales-dashboard.md": "Sales dashboard",
        "content-dashboard.md": "Content dashboard",
        "team-dashboard.md": "Team dashboard",
    }.items():
        write(f"dashboards/{rel}", f"""{HEADER}
# {title}

## KPI principali
Usare solo metriche collegate a output, ricavi, puntualita, qualita e delega.

## Report
Aggiornamento settimanale per operazioni, mensile per decisioni economiche.
""")

    schema_fields = {
        "team": ["team_id", "name", "role", "status", "owner", "confidentiality"],
        "people": ["person_id", "name", "known_role", "proposed_role", "weekly_availability", "confidentiality"],
        "partners": ["partner_id", "name", "type", "contact", "status", "owner"],
        "artists": ["artist_id", "name", "role", "contract_status", "owner", "confidentiality"],
        "clients": ["client_id", "name", "contact", "source", "status", "owner"],
        "leads": ["lead_id", "name", "channel", "interest", "status", "next_action", "owner"],
        "studio": ["studio_id", "name", "location", "status", "owner"],
        "rooms": ["room_id", "studio_id", "name", "allowed_use", "owner"],
        "services": ["service_id", "name", "price_indicative", "cost_model", "owner"],
        "bookings": ["booking_id", "client_id", "service_id", "date", "status", "payment_status", "owner"],
        "sessions": ["session_id", "booking_id", "artist_id", "engineer", "file_link", "backup_status"],
        "projects": ["project_id", "name", "type", "owner", "status"],
        "tracks": ["catalog_id", "title", "status", "primary_artist", "master_link", "owner"],
        "releases": ["release_id", "upc", "title", "release_date", "status", "owner"],
        "splits": ["split_id", "catalog_id", "person", "percentage", "role"],
        "contracts": ["contract_id", "type", "parties", "status", "protected_link", "confidentiality"],
        "assets": ["asset_id", "project_id", "type", "link", "version", "owner"],
        "tasks": ["task_id", "title", "owner", "due_date", "status", "priority"],
        "campaigns": ["campaign_id", "name", "release_id", "owner", "status"],
        "contents": ["content_id", "campaign_id", "channel", "publish_date", "status", "owner"],
        "costs": ["cost_id", "area", "amount", "date", "category", "owner"],
        "revenues": ["revenue_id", "area", "amount", "date", "source", "owner"],
        "documents": ["document_id", "type", "protected_link", "owner", "confidentiality"],
        "payments": ["payment_id", "amount", "status", "due_date", "party", "owner"],
        "royalties": ["royalty_id", "release_id", "period", "amount", "split_status", "owner"],
        "equipment": ["equipment_id", "name", "serial", "status", "location", "owner"],
        "maintenance": ["maintenance_id", "equipment_id", "date", "action", "status", "owner"],
        "incidents": ["incident_id", "date", "type", "severity", "status", "owner"],
        "accesses": ["access_id", "person_id", "level", "valid_from", "valid_to", "approved_by"],
        "responsibilities": ["responsibility_id", "role", "owner", "backup", "kpi"],
        "kpis": ["kpi_id", "name", "formula", "source", "frequency", "owner"],
        "meetings": ["meeting_id", "type", "date", "participants", "decisions", "actions"],
        "decisions": ["decision_id", "decision", "date", "approver", "impact"],
    }
    for name, fields in schema_fields.items():
        write(f"data/schemas/{name}.md", f"""{HEADER}
# Schema dati - {name}

## Identificativo univoco
`{fields[0]}`

## Campi obbligatori
{chr(10).join([f"- `{f}`" for f in fields])}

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
""")

    write_csv("data/catalog/catalog_master.csv", [{
        "catalog_id": "E24-EXAMPLE-0001",
        "title": "Esempio non reale",
        "version": "demo",
        "primary_artist": "Artista esempio",
        "featured_artists": "",
        "producer": "Producer esempio",
        "authors": "Da compilare",
        "composers": "Da compilare",
        "split_percentages": "Da validare",
        "master_owner": "Da verificare",
        "recording_date": "",
        "completion_date": "",
        "status": "demo",
        "isrc": "",
        "upc": "",
        "distributor": "",
        "release_date": "",
        "territories": "worldwide da verificare",
        "explicit": "unknown",
        "language": "it",
        "genre": "urban",
        "bpm": "",
        "key": "",
        "master_link": "protected-link-placeholder",
        "instrumental_link": "",
        "stems_link": "",
        "artwork_link": "",
        "documents_link": "",
        "contracts": "bozza/non presente",
        "budget": "",
        "costs": "",
        "royalties_received": "",
        "notes": "Dato dimostrativo, non reale.",
        "responsible": "Catalog manager da validare",
        "last_modified": TODAY,
    }])

    write_csv("data/seed/people_seed.csv", [
        {"person_id": f"P-{i+1:03d}", "name": p["name"], "confirmed_role": p["known"], "proposed_role": "Da validare", "is_example": "no"}
        for i, p in enumerate(people.values())
    ])

    write_csv("data/clients/clients_example.csv", [{"client_id": "C-EXAMPLE-001", "name": "Cliente esempio", "contact": "non reale", "source": "Instagram", "status": "lead", "owner": "Booking owner da validare", "is_example": "yes"}])
    write_csv("data/sessions/sessions_example.csv", [{"session_id": "S-EXAMPLE-001", "booking_id": "B-EXAMPLE-001", "date": TODAY, "service": "registrazione", "status": "esempio", "payment_status": "non reale", "is_example": "yes"}])
    write_csv("data/releases/releases_example.csv", [{"release_id": "R-EXAMPLE-001", "title": "Release esempio", "release_date": "", "status": "bozza", "owner": "Release manager da validare", "is_example": "yes"}])
    write_csv("data/team/team_example.csv", [{"person": p["name"], "role_status": "da validare" if p["name"] != "Santos" else "confermato fondatore", "weekly_hours": "", "is_example": "no"} for p in people.values()])
    write_csv("data/finance/unit_economics_example.csv", [{"service": "registrazione", "price": "30", "hours_total": "", "variable_costs": "", "fixed_cost_share": "", "gross_margin": "", "operating_margin": "", "is_example": "yes"}])

    write("automation/build-vs-buy.md", f"""{HEADER}
# Build vs buy

Prezzi verificati da pagine ufficiali il {TODAY}; possono cambiare e vanno ricontrollati prima di acquistare.

| Strumento | Costo indicativo | Complessita | Configurazione | Manutenzione | Multiutente/permessi | Automazioni | Export dati | Scalabilita | Rischio lock-in | Adeguatezza team | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Google Workspace | Business Starter/Standard/Plus con storage 30GB/2TB/5TB per utente; prezzo locale variabile | Bassa | Rapida | Bassa | Buoni permessi Drive | Apps Script/integrazioni | Buono | Media | Medio | Alta | Base consigliata per file e email |
| Notion | Free, Plus circa EUR 9,50/membro/mese, Business circa EUR 19,50 | Bassa-media | Rapida | Bassa | Buoni per wiki, meno per dati critici | Base/medio | Medio | Media | Medio | Alta | Ottimo wiki operativo |
| Airtable | Free; Team $20/user/mese annuale; Business $45/user/mese annuale | Media | Media | Bassa | Buoni | Buone | Buono | Alta | Medio | Media | Forte per CRM/catalogo |
| ClickUp | Free; Unlimited $7/user/mese annuale; Business $12/user/mese annuale | Media | Media | Media | Buoni | Buone | Medio | Alta | Medio | Media | Puo diventare troppo grande |
| Trello | Free; Standard $5/user/mese annuale; Premium $10/user/mese annuale | Bassa | Rapida | Bassa | Semplici | Buone | Medio | Media | Medio | Alta | Buono per kanban semplice |
| Asana | Personal free; Advanced $24,99/user/mese annuale | Media | Media | Media | Buoni | Buone | Medio | Alta | Medio | Media | Potente ma costoso per fase iniziale |
| CRM esistenti | HubSpot free con limiti, upgrade da valutare | Media | Media | Media | Buoni | Buone | Buono | Alta | Alto | Media | Buono se il commerciale cresce |
| Fogli di calcolo | Quasi gratis | Bassa | Rapida | Media | Limitati | Limitate | Ottimo | Bassa-media | Basso | Alta | Ideale per MVP |
| Database SQL | Hosting da pochi euro/mese, ma richiede tecnico | Alta | Lenta | Alta | Custom | Custom | Ottimo | Alta | Basso | Bassa ora | Non prioritario |
| n8n | Community self-hosted; cloud Starter 20 EUR/mese annuale, Pro 50 EUR/mese | Media-alta | Media | Media | Buoni | Alte | Buono | Alta | Basso-medio | Media futura | Utile dopo processi stabili |
| Make | Free 1.000 crediti; Core $9/mese; Pro $16; Teams $29 | Media | Rapida | Media | Team da piano Teams | Alte | Medio | Media | Medio | Media | Buono per automazioni semplici |
| Zapier | Free 100 task/mese; Team da $69/mese | Bassa | Rapida | Bassa | Team nei piani superiori | Alte | Medio | Media | Alto | Media | Semplice ma puo costare |
| App custom | Costo sviluppo + manutenzione | Alta | Lenta | Alta | Su misura | Su misura | Ottimo | Alta | Basso se ben fatta | Bassa ora | Rimandare finche processi non sono validati |

## Stack minimo economico consigliato
Google Sheets per registri, Aruba Drive candidato per archivio dopo verifica permessi/recupero/versioning/backup secondario, Trello o Notion free/low cost solo se serve task board, WhatsApp Business e calendario condiviso.

## Stack intermedio
Google Workspace + Notion + Airtable o ClickUp + Make/n8n per automazioni leggere.

## Stack avanzato
Google Workspace + Airtable/SQL + n8n + app interna solo per booking/catalogo/dashboard quando i processi sono gia stabili.

## Condizione per app custom
Utenti, problemi, funzioni, dati, permessi, integrazioni, MVP, costi e alternative no-code devono essere documentati prima di sviluppo.

## Fonti ufficiali consultate
- https://workspace.google.com/pricing.html
- https://www.notion.com/pricing
- https://airtable.com/pricing
- https://clickup.com/pricing
- https://trello.com/pricing
- https://asana.com/pricing
- https://n8n.io/pricing/
- https://www.make.com/en/pricing
- https://zapier.com/pricing
- https://www.hubspot.com/pricing/crm
""")

    write("automation/opportunities.md", f"""{HEADER}
# Opportunita automazione

## Prima ondata
- Reminder sessioni.
- Modulo lead verso CRM.
- Checklist release con scadenze.
- Report settimanale da registri.
- Promemoria backup e manutenzione.

## Regola
Automatizzare solo processi gia documentati e usati manualmente almeno 2-4 settimane.
""")

    write("automation/integration-map.md", f"""{HEADER}
# Integration map

| Origine | Destinazione | Dato | Frequenza | Priorita |
|---|---|---|---|---|
| Form lead | CRM | Contatto/richiesta | Real-time | P1 |
| CRM | Calendar | Sessione confermata | Real-time | P1 |
| Calendar | Reminder | Promemoria cliente/team | Giornaliera | P1 |
| Catalog | Release task board | Scadenze | Per release | P1 |
| Finance register | Dashboard | Ricavi/costi | Settimanale | P1 |
""")

    write("automation/backlog.md", f"""{HEADER}
# Automation backlog

| Priorita | Automazione | Valore | Prerequisito |
|---|---|---|---|
| P1 | Reminder booking | Riduce no-show | CRM/calendar puliti |
| P1 | Form lead | Riduce chat disperse | Campi CRM decisi |
| P1 | Release checklist ricorrente | Riduce ritardi | Timeline approvata |
| P2 | Dashboard automatica | Riduce report manuali | Dati affidabili |
| P3 | App interna | Centralizza tutto | Processi validati |
""")

    write("automation/technical-architecture.md", f"""{HEADER}
# Technical architecture iniziale

## Fase 1
Repository documentale + file protetti fuori Git + registri CSV/Sheets.

## Fase 2
No-code database per CRM/catalogo/sessioni, con permessi per ruolo.

## Fase 3
Automazioni con Make/n8n per reminder, report e checklist.

## Fase 4
Eventuale app interna se:
- i dati sono stabili;
- ci sono almeno 3 utenti ricorrenti;
- il no-code crea errori o costi eccessivi;
- esiste budget di manutenzione.

## Sicurezza
Segreti, contratti firmati, documenti fiscali, dati personali e credenziali non devono stare in Git.
""")

    write("templates/agreements-draft/README.md", f"""{HEADER}
# Bozze accordi

Questa cartella puo contenere solo bozze non sostitutive di consulenza legale.

Non inserire contratti firmati o dati personali nel repository.
""")

    write("templates/briefs/release-brief.md", f"""{HEADER}
# Release brief

- Titolo:
- Artista:
- Data target:
- Obiettivo:
- Asset necessari:
- Stato audio:
- Metadata mancanti:
- Contenuti previsti:
- Budget:
- Owner:
""")

    write("templates/briefs/session-brief.md", f"""{HEADER}
# Session brief

- Cliente/artista:
- Servizio:
- Data e orario:
- Obiettivo sessione:
- File necessari:
- Referenze:
- Pagamento:
- Owner:
""")

    write("templates/reports/weekly-report.md", f"""{HEADER}
# Weekly report

## KPI
## Sessioni
## Release
## Lead e clienti
## Contenuti
## Finanza
## Blocchi
## Decisioni richieste
""")

    write("templates/meetings/meeting-notes.md", f"""{HEADER}
# Meeting notes

- Data:
- Riunione:
- Partecipanti:
- Decisioni:
- Task:
- Owner:
- Scadenza:
- Blocchi:
""")

    write("templates/onboarding/collaborator-onboarding.md", f"""{HEADER}
# Collaborator onboarding

- [ ] Ruolo spiegato.
- [ ] SOP lette.
- [ ] Accessi minimi consegnati.
- [ ] Periodo prova definito.
- [ ] KPI definiti.
- [ ] Escalation chiarita.
""")

    write("templates/forms/internal-interview-form.md", (BASE / "organization/internal-interview-template.md").read_text(encoding="utf-8"))
    write("templates/scorecards/role-scorecard-template.md", f"""{HEADER}
# Role scorecard template

- Missione:
- Risultati attesi:
- Attivita ricorrenti:
- KPI:
- Competenze:
- Autonomia:
- Accessi:
- Divieti:
- Compenso ipotizzato:
- Ore:
- Prova:
- Criteri valutazione:
- Conflitti:
- Backup:
""")

    write("data/README.md", f"""{HEADER}
# Data README

I file CSV sono esempi o registri iniziali. Non inserire dati sensibili reali in Git.

## Regole
- Usare ID univoci.
- Separare esempi da dati reali.
- Linkare file protetti, non caricare asset riservati nel repository.
- Classificare riservatezza.
""")

    write("security-and-permissions.md", f"""{HEADER}
# Sicurezza e permessi

## Ruoli
Amministratore, fondatore, socio operativo, studio manager, recording engineer, producer, release manager, catalog manager, social/content manager, amministrazione, artista, collaboratore esterno.

## Classi dati
Pubblici, interni, riservati, finanziari, contrattuali, personali.

## Minimo privilegio
Ogni persona riceve solo gli accessi necessari al ruolo confermato o alla prova.

## Non inserire in Git
- Password, token, API key.
- Contratti firmati.
- Documenti fiscali.
- Dati personali completi.
- File audio master riservati.
- Link pubblici a cartelle private.

## Dove gestire dati protetti
Password manager, Drive con permessi, software amministrativo, variabili d'ambiente, archivi controllati.
""")

    write("FIRST_PHASE_REPORT.md", f"""{HEADER}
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

## Strumenti consigliati provvisoriamente
Stack minimo: Google Sheets per registri operativi/economici, Aruba Drive candidato per archivio dopo verifica permessi e backup secondario, Trello o Notion solo se serve task board, calendario condiviso, WhatsApp Business. Automazioni solo dopo 2-4 settimane di uso manuale.

## Informazioni mancanti
Disponibilita persone, competenze confermate, soglie decisionali, inventario attrezzatura, distributore, contratti/split, costi fissi, regole fiscali.

## Decisioni richieste a Santos e Flavio
1. Soglie economiche e decision rights.
2. Owner provvisori P0.
3. Regole accesso studio.
4. Tool minimo da usare.
5. Calendario meeting e report.

## Prossimo task consigliato
Compilare le interviste interne e confermare owner provvisori per booking, CRM, studio, catalogo e release entro 7 giorni.
""")


if __name__ == "__main__":
    main()
