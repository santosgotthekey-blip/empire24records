---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-10
---

# Empire24 Operations

Questa cartella contiene il sistema operativo documentale di Empire24 Records e dello studio di Ponte San Giovanni, Perugia. La seconda iterazione riduce la frammentazione: pochi documenti canonici guidano il lavoro, mentre i file generici restano come supporto, template o materiale da completare.

## Regole di utilizzo
- Non modificare il sito web esistente da questa area.
- Non sviluppare una web app prima della validazione dei processi.
- Non assegnare ruoli definitivi prima delle interviste.
- Registrare decisioni in `DECISIONS.md`, ipotesi in `ASSUMPTIONS.md`, domande concrete in `QUESTIONS.md`.
- Non inserire in Git contratti firmati, documenti fiscali, dati personali completi, password, token o file audio riservati.
- Non eseguire `tools/generate_docs.py` senza backup o commit: il generatore e disattivato di default per evitare sovrascritture.

## Documenti canonici

| Area | Documento canonico | Documenti di supporto | Note di consolidamento |
|---|---|---|---|
| Contesto aziendale | `context/current-state.md` | `context/company-profile.md`, `context/founder-profile.md`, `context/studio-current.md`, `context/objectives.md` | Il contesto operativo va letto da `context/current-state.md`; gli altri file sono schede di supporto. |
| Persone e ruoli | `organization/team-capability-matrix.md` | `organization/people/*.md`, `organization/internal-interview-template.md`, `organization/interviews/*.md` | Le schede persone non assegnano incarichi definitivi. |
| Organigramma | `organization/org-chart-target.md` | `organization/org-chart-current.md` | L'organigramma target contiene anche la bozza minima a 6 mesi. |
| Responsabilita | `organization/responsibility-matrix.md` | `organization/decision-rights.md`, `organization/role-assignment-criteria.md` | La matrice usa stati espliciti: `CONFIRMED`, `PROPOSED`, `TO_VALIDATE`, `UNASSIGNED`, `EXTERNAL_REQUIRED`, `AUTOMATION_CANDIDATE`. |
| Studio | `studio/operating-model.md` | `studio/access-management.md`, `studio/opening-checklist.md`, `studio/session-workflow.md`, `studio/booking-workflow.md` | Le SOP duplicate vanno usate solo come checklist di dettaglio. |
| Catalogo | `label/catalog-management.md` | `label/metadata-standard.md`, `data/catalog/catalog_master.csv` | Fonte principale per catalog ID, stati e gestione master. |
| Release | `label/release-pipeline.md` | `operations/checklists/release-checklist.md` | La pipeline release e il documento di riferimento per scadenze e approvazioni. |
| CRM e clienti | `commercial/crm-model.md` | `commercial/sales-process.md`, `commercial/contact-scripts.md`, `commercial/quote-template.md` | Il CRM minimo va attivato prima di scegliere strumenti avanzati. |
| Controllo economico | `finance/studio-unit-economics.md` | `finance/revenue-model.md`, `finance/cost-model.md`, `finance/payment-control.md` | I modelli finance generici sono da consolidare dopo i primi dati reali. |
| KPI | `dashboards/executive-dashboard.md` | `dashboards/studio-dashboard.md`, `dashboards/sales-dashboard.md` | Il dashboard executive contiene i 15 KPI direzionali. |
| Roadmap | `ROADMAP.md` | `FIRST_PHASE_REPORT.md` | La roadmap ora segue audit, interviste, ruoli, P0, strumenti, automazioni. |
| Decisioni | `DECISIONS.md` | `organization/decision-rights.md` | Solo decisioni confermate. |
| Domande aperte | `QUESTIONS.md` | `organization/interviews/*.md` | Solo domande che sbloccano decisioni concrete. |
| Assunzioni | `ASSUMPTIONS.md` | `AUDIT_REPORT.md` | Ogni ipotesi operativa deve essere validata o rimossa. |
| Procedure operative | `operations/process-map.md` | `operations/sop-index.md`, `operations/sops/*.md` | Le SOP generate sono parziali: attivare prima solo i processi P0. |
| Audit e consolidamento | `AUDIT_REPORT.md` | `CHANGELOG.md` | L'audit indica cosa usare, completare, consolidare o archiviare. |

## Sequenza pratica
1. Leggere `AUDIT_REPORT.md`.
2. Usare le 6 interviste in `organization/interviews/`.
3. Aggiornare `organization/team-capability-matrix.md`.
4. Applicare `organization/role-assignment-criteria.md`.
5. Confermare gli owner P0 in `organization/responsibility-matrix.md`.
6. Attivare solo i processi P0 indicati in `FIRST_PHASE_REPORT.md`.

## Stato dei contenuti
La prima iterazione ha creato molti file automaticamente. Il valore non e nel numero dei documenti, ma nella capacita di usare i file canonici per prendere decisioni, assegnare responsabilita e attivare processi misurabili.
