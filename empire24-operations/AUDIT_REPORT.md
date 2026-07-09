---
owner: Santos
status: audit-operativo
ultima_revisione: 2026-07-10
---

# Audit report seconda iterazione

Audit eseguito sulla base documentale della prima iterazione: 196 file. Il conteggio dei file non e un indicatore di qualita: molti documenti sono utili come indice o template, ma non ancora operativi.

## Sintesi classificazione

| Categoria | Numero file | Lettura operativa |
|---|---:|---|
| READY | 36 | Utilizzabili subito o quasi, con contenuto specifico e azione applicabile. |
| PARTIAL | 58 | Struttura utile, ma richiede dati reali, interviste o decisioni. |
| TEMPLATE | 17 | Modelli compilabili, non processi operativi. |
| DUPLICATE | 56 | Contenuto sovrapposto o ripetuto; da consolidare nel documento canonico. |
| PLACEHOLDER | 28 | Troppo generico per guidare il lavoro. |
| OBSOLETE | 1 | Non va usato nello stato attuale. |

## Documenti canonici selezionati

| Area | Documento canonico | Supporti |
|---|---|---|
| Contesto aziendale | `context/current-state.md` | `context/company-profile.md`, `context/studio-current.md`, `context/objectives.md` |
| Persone e ruoli | `organization/team-capability-matrix.md` | `organization/people/*.md`, `organization/interviews/*.md` |
| Organigramma | `organization/org-chart-target.md` | `organization/org-chart-current.md` |
| Responsabilita | `organization/responsibility-matrix.md` | `organization/decision-rights.md`, `organization/role-assignment-criteria.md` |
| Studio | `studio/operating-model.md` | `studio/access-management.md`, `studio/booking-workflow.md`, `studio/session-workflow.md` |
| Catalogo | `label/catalog-management.md` | `label/metadata-standard.md`, `data/catalog/catalog_master.csv` |
| Release | `label/release-pipeline.md` | `operations/checklists/release-checklist.md` |
| CRM e clienti | `commercial/crm-model.md` | `commercial/contact-scripts.md`, `commercial/quote-template.md` |
| Controllo economico | `finance/studio-unit-economics.md` | `finance/revenue-model.md`, `finance/cost-model.md`, `finance/payment-control.md` |
| KPI | `dashboards/executive-dashboard.md` | Dashboard di area da completare |
| Roadmap | `ROADMAP.md` | `FIRST_PHASE_REPORT.md` |
| Decisioni | `DECISIONS.md` | `organization/decision-rights.md` |
| Domande | `QUESTIONS.md` | Interviste individuali |
| Assunzioni | `ASSUMPTIONS.md` | Audit e interviste |
| Procedure | `operations/process-map.md` | `operations/sop-index.md`, SOP P0 |

## Principali duplicazioni

- `marketing/*.md`: otto file con struttura quasi identica. Canonico consigliato: `marketing/content-system.md`; gli altri diventano supporti o placeholder.
- `finance/*.md`: molti file ripetono lo stesso testo di controllo interno. Canonico consigliato: `finance/studio-unit-economics.md` piu `finance/payment-control.md`.
- `dashboards/*-dashboard.md`: solo `executive-dashboard.md` e realmente specifico. Gli altri sono placeholder.
- `data/schemas/*.md`: ogni schema e utile come lista campi, ma ripete validazione, owner e riservatezza. Tenerli come riferimento tecnico, non come procedure.
- `operations/sops/*.md`: SOP generate con stesso corpo; utili come base, ma le SOP critiche devono essere riscritte con step specifici.
- `studio/*.md` secondari: molti file dicono solo owner/registro/KPI. Canonico: `studio/operating-model.md`.
- `label/*.md` secondari: molti file usano testo generico. Canonici: `catalog-management.md`, `metadata-standard.md`, `release-pipeline.md`.

## Audit del generatore documentale

`tools/generate_docs.py` ha creato automaticamente quasi tutta la prima iterazione.

| Aspetto | Valutazione |
|---|---|
| Documenti creati automaticamente | Tutta la struttura principale: contesto, strategia, organizzazione, label, studio, operations, commerciale, marketing, finance, data, dashboard, template, automation. |
| Contenuti ripetuti | Molti file sono generati da loop: label secondari, studio secondari, marketing, finance, dashboard, data schemas, SOP, checklist. |
| Parti hardcoded | Persone, assunzioni, decisioni, prezzi, roadmap, KPI, fonti tecnologiche, testi di SOP, dati CSV esempio. |
| Rischio sovrascrittura | P0. La funzione `write()` usa `path.write_text(...)` e sovrascrive senza chiedere conferma. Lo stesso vale per `write_csv()`. |
| Rischio su modifiche manuali | Alto: se eseguito dopo compilazione reale, puo cancellare interviste, decisioni, catalogo, CRM e roadmap. |
| Qualita contenuti generati | Disomogenea: alcuni documenti sono specifici, molti sono boilerplate o placeholder. |
| Necessita attuale | Bassa. Dopo la prima generazione, il valore e nell'editing manuale e nel consolidamento. |
| Decisione consigliata | Mantenerlo solo come archivio storico/generatore iniziale, disattivato di default. |
| Azione eseguita | Inserito blocco di sicurezza: non esegue rigenerazione senza `EMPIRE24_ALLOW_DOC_REGEN=1`. |

## Inventario per file

| Percorso | Classe | Sintesi | Valore operativo | Problemi | Azione consigliata | Canonico collegato |
|---|---|---|---|---|---|---|
| `AGENTS.md` | READY | Regole operative della cartella. | Guida aggiornamenti. | Da mantenere allineato. | Tenere. | `README.md` |
| `ASSUMPTIONS.md` | PARTIAL | Ipotesi iniziali. | Utile per distinguere fatti e assunzioni. | Alcune ipotesi vanno validate. | Aggiornare dopo interviste. | `ASSUMPTIONS.md` |
| `CHANGELOG.md` | PARTIAL | Storico prima iterazione. | Traccia modifiche. | Non include audit seconda iterazione. | Aggiornare a fine lavoro. | `CHANGELOG.md` |
| `DECISIONS.md` | READY | Decision log. | Fonte decisioni confermate. | Prima versione troppo corta. | Aggiornato. | `DECISIONS.md` |
| `FIRST_PHASE_REPORT.md` | READY | Report sintetico e P0. | Guida avvio operativo. | Mancavano dettagli P0. | Aggiornato. | `FIRST_PHASE_REPORT.md` |
| `QUESTIONS.md` | READY | Domande operative. | Blocca decisioni concrete. | Prima versione generica. | Aggiornato. | `QUESTIONS.md` |
| `README.md` | READY | Mappa centrale. | Guida uso sistema. | Mancavano canonici. | Aggiornato. | `README.md` |
| `ROADMAP.md` | READY | Sequenza operativa. | Prioritizza audit, interviste, ruoli e P0. | Prima roadmap troppo lineare. | Aggiornato. | `ROADMAP.md` |
| `security-and-permissions.md` | READY | Matrice sicurezza base. | Utile per dati sensibili. | Richiede tool reali. | Completare dopo scelta stack. | `security-and-permissions.md` |
| `automation/backlog.md` | PARTIAL | Backlog automazioni. | Utile dopo processi manuali. | Prematuro. | Tenere come supporto. | `automation/technical-architecture.md` |
| `automation/build-vs-buy.md` | READY | Confronto strumenti. | Utile per scelta stack. | Prezzi da riverificare prima di acquisto. | Tenere. | `automation/build-vs-buy.md` |
| `automation/integration-map.md` | PARTIAL | Mappa integrazioni. | Utile per futuro. | Dipende da stack scelto. | Aggiornare dopo Fase 5. | `automation/technical-architecture.md` |
| `automation/opportunities.md` | PARTIAL | Opportunita automazione. | Utile come lista futura. | Non attivabile ora. | Tenere in backlog. | `automation/backlog.md` |
| `automation/technical-architecture.md` | READY | Architettura per fasi. | Evita app prematura. | Da validare con strumenti reali. | Tenere. | `automation/technical-architecture.md` |
| `commercial/client-retention.md` | DUPLICATE | Processo commerciale generico. | Basso. | Sovrapposto a sales/CRM. | Consolidare. | `commercial/crm-model.md` |
| `commercial/contact-scripts.md` | READY | Script Instagram/WhatsApp. | Usabile subito. | Da adattare al tono reale. | Testare. | `commercial/crm-model.md` |
| `commercial/crm-model.md` | READY | Entita e pipeline CRM. | Base CRM minimo. | Mancano campi definitivi. | Attivare. | `commercial/crm-model.md` |
| `commercial/lead-pipeline.md` | PARTIAL | Processo lead. | Utile ma breve. | Sovrapposto CRM. | Unire in CRM. | `commercial/crm-model.md` |
| `commercial/packages.md` | READY | Pacchetti bozza. | Utile per offerta. | Prezzi da validare. | Completare con margini. | `commercial/pricing-model.md` |
| `commercial/partnerships.md` | DUPLICATE | Processo generico partner. | Basso ora. | Non specifico. | Archiviare come futuro. | `strategy/growth-strategy.md` |
| `commercial/pricing-model.md` | READY | Formula prezzi/margini. | Utile subito. | Richiede dati reali. | Usare per 10 sessioni. | `finance/studio-unit-economics.md` |
| `commercial/quote-template.md` | TEMPLATE | Modello preventivo. | Compilabile. | Non operativo da solo. | Usare dopo regole pagamento. | `commercial/crm-model.md` |
| `commercial/referral-system.md` | DUPLICATE | Processo referral generico. | Medio futuro. | Non dettagliato. | Consolidare in commerciale. | `strategy/growth-strategy.md` |
| `commercial/sales-process.md` | PARTIAL | Processo vendita minimo. | Utile come base. | Troppo breve. | Collegare a CRM. | `commercial/crm-model.md` |
| `context/artists-current.md` | PARTIAL | Artisti nel perimetro. | Utile per conflitti. | Mancano dati reali. | Aggiornare dopo interviste. | `context/current-state.md` |
| `context/company-profile.md` | READY | Profilo aziendale. | Specifico. | Breve. | Tenere supporto. | `context/current-state.md` |
| `context/current-state.md` | READY | Executive assessment. | Documento chiave. | Da aggiornare con dati reali. | Canonico. | `context/current-state.md` |
| `context/founder-profile.md` | PARTIAL | Profilo Santos. | Utile. | Serve intervista. | Aggiornare dopo intervista. | `organization/interviews/santos-interview.md` |
| `context/objectives.md` | READY | Obiettivi dichiarati. | Specifico. | Target da verificare. | Tenere. | `context/current-state.md` |
| `context/services-current.md` | READY | Prezzi indicativi. | Specifico. | Margini ignoti. | Collegare finance. | `commercial/pricing-model.md` |
| `context/studio-current.md` | READY | Stato studio. | Specifico. | Mancano inventario e data apertura. | Aggiornare. | `studio/operating-model.md` |
| `context/team-current.md` | PARTIAL | Team iniziale. | Utile. | Ruoli da validare. | Aggiornare dopo interviste. | `organization/team-capability-matrix.md` |
| `dashboards/content-dashboard.md` | PLACEHOLDER | Dashboard generico. | Basso. | Nessun KPI specifico. | Archiviare o completare. | `dashboards/executive-dashboard.md` |
| `dashboards/executive-dashboard.md` | READY | 15 KPI direzionali. | Alto. | Target da validare. | Usare mensilmente. | `dashboards/executive-dashboard.md` |
| `dashboards/label-dashboard.md` | PLACEHOLDER | Dashboard generico. | Basso. | Nessun dettaglio label. | Completare dopo dati. | `dashboards/executive-dashboard.md` |
| `dashboards/sales-dashboard.md` | PLACEHOLDER | Dashboard generico. | Basso. | Nessun funnel reale. | Completare dopo CRM. | `dashboards/executive-dashboard.md` |
| `dashboards/studio-dashboard.md` | PLACEHOLDER | Dashboard generico. | Basso. | Nessun dato studio. | Completare dopo booking. | `dashboards/executive-dashboard.md` |
| `dashboards/team-dashboard.md` | PLACEHOLDER | Dashboard generico. | Basso. | Nessun dato team. | Completare dopo ruoli. | `dashboards/executive-dashboard.md` |
| `data/README.md` | READY | Regole dati. | Utile. | Da allineare stack. | Tenere. | `data/README.md` |
| `data/catalog/catalog_master.csv` | TEMPLATE | CSV catalogo esempio. | Base operativa. | Dati fittizi. | Sostituire con dati reali. | `label/catalog-management.md` |
| `data/clients/clients_example.csv` | TEMPLATE | Esempio clienti. | Basso. | Non reale. | Usare come modello. | `commercial/crm-model.md` |
| `data/finance/unit_economics_example.csv` | TEMPLATE | Esempio economics. | Utile. | Vuoto. | Compilare con sessioni reali. | `finance/studio-unit-economics.md` |
| `data/releases/releases_example.csv` | TEMPLATE | Esempio release. | Basso. | Non reale. | Usare come modello. | `label/release-pipeline.md` |
| `data/seed/people_seed.csv` | TEMPLATE | Seed persone. | Medio. | Dati minimi. | Aggiornare dopo interviste. | `organization/team-capability-matrix.md` |
| `data/sessions/sessions_example.csv` | TEMPLATE | Esempio sessioni. | Medio. | Non reale. | Usare come registro iniziale. | `studio/booking-workflow.md` |
| `data/team/team_example.csv` | TEMPLATE | Esempio team. | Medio. | Ore vuote. | Aggiornare dopo interviste. | `organization/team-capability-matrix.md` |
| `data/schemas/accesses.md` | PARTIAL | Schema accessi. | Utile tecnico. | Generico. | Tenere supporto. | `studio/access-management.md` |
| `data/schemas/artists.md` | PARTIAL | Schema artisti. | Utile tecnico. | Generico. | Tenere supporto. | `context/artists-current.md` |
| `data/schemas/assets.md` | PARTIAL | Schema asset. | Utile tecnico. | Generico. | Tenere supporto. | `label/catalog-management.md` |
| `data/schemas/bookings.md` | PARTIAL | Schema booking. | Utile tecnico. | Generico. | Tenere supporto. | `studio/booking-workflow.md` |
| `data/schemas/campaigns.md` | PARTIAL | Schema campagne. | Utile futuro. | Generico. | Tenere supporto. | `marketing/content-system.md` |
| `data/schemas/clients.md` | PARTIAL | Schema clienti. | Utile tecnico. | Generico. | Tenere supporto. | `commercial/crm-model.md` |
| `data/schemas/contents.md` | PARTIAL | Schema contenuti. | Utile futuro. | Generico. | Tenere supporto. | `marketing/content-system.md` |
| `data/schemas/contracts.md` | PARTIAL | Schema contratti. | Utile come riferimento. | Non usare per contratti reali in Git. | Tenere con cautela. | `security-and-permissions.md` |
| `data/schemas/costs.md` | PARTIAL | Schema costi. | Utile. | Generico. | Tenere supporto. | `finance/studio-unit-economics.md` |
| `data/schemas/decisions.md` | DUPLICATE | Schema decisioni. | Basso. | Duplica DECISIONS. | Non usare come fonte. | `DECISIONS.md` |
| `data/schemas/documents.md` | PARTIAL | Schema documenti. | Utile sicurezza. | Generico. | Tenere. | `security-and-permissions.md` |
| `data/schemas/equipment.md` | PARTIAL | Schema attrezzatura. | Utile. | Serve inventario reale. | Compilare. | `studio/equipment-register.md` |
| `data/schemas/incidents.md` | PARTIAL | Schema incidenti. | Utile. | Generico. | Tenere. | `studio/incident-management.md` |
| `data/schemas/kpis.md` | DUPLICATE | Schema KPI. | Basso. | Duplica dashboard. | Tenere tecnico. | `dashboards/executive-dashboard.md` |
| `data/schemas/leads.md` | PARTIAL | Schema lead. | Utile. | Generico. | Tenere. | `commercial/crm-model.md` |
| `data/schemas/maintenance.md` | PARTIAL | Schema manutenzione. | Utile. | Serve processo reale. | Tenere. | `studio/maintenance-register.md` |
| `data/schemas/meetings.md` | PARTIAL | Schema meeting. | Utile. | Generico. | Tenere. | `organization/meeting-system.md` |
| `data/schemas/partners.md` | PARTIAL | Schema partner. | Futuro. | Non P0. | Posticipare. | `commercial/partnerships.md` |
| `data/schemas/payments.md` | PARTIAL | Schema pagamenti. | Utile P0. | Serve regola incassi. | Tenere. | `finance/payment-control.md` |
| `data/schemas/people.md` | PARTIAL | Schema persone. | Utile. | Generico. | Collegare interviste. | `organization/team-capability-matrix.md` |
| `data/schemas/projects.md` | PARTIAL | Schema progetti. | Futuro. | Non P0. | Tenere supporto. | `label/release-pipeline.md` |
| `data/schemas/releases.md` | PARTIAL | Schema release. | Utile. | Generico. | Tenere. | `label/release-pipeline.md` |
| `data/schemas/responsibilities.md` | DUPLICATE | Schema responsabilita. | Basso. | Duplica RACI. | Non usare come fonte. | `organization/responsibility-matrix.md` |
| `data/schemas/revenues.md` | PARTIAL | Schema ricavi. | Utile. | Generico. | Tenere. | `finance/studio-unit-economics.md` |
| `data/schemas/rooms.md` | PARTIAL | Schema sale. | Utile studio. | Serve dato reale. | Completare. | `studio/operating-model.md` |
| `data/schemas/royalties.md` | PARTIAL | Schema royalty. | Futuro utile. | Richiede contratti. | Posticipare. | `label/royalty-workflow.md` |
| `data/schemas/services.md` | PARTIAL | Schema servizi. | Utile prezzi. | Generico. | Collegare pricing. | `commercial/pricing-model.md` |
| `data/schemas/sessions.md` | PARTIAL | Schema sessioni. | Utile P0. | Generico. | Usare nel CRM. | `studio/session-workflow.md` |
| `data/schemas/splits.md` | PARTIAL | Schema split. | Utile P0 release. | Richiede validazione legale. | Tenere. | `label/metadata-standard.md` |
| `data/schemas/studio.md` | PARTIAL | Schema studio. | Utile. | Generico. | Tenere. | `studio/operating-model.md` |
| `data/schemas/tasks.md` | PARTIAL | Schema task. | Utile P0. | Generico. | Collegare task board. | `operations/process-map.md` |
| `data/schemas/team.md` | DUPLICATE | Schema team. | Basso. | Duplica capability matrix. | Tenere tecnico. | `organization/team-capability-matrix.md` |
| `data/schemas/tracks.md` | PARTIAL | Schema brani. | Utile catalogo. | Generico. | Tenere. | `label/catalog-management.md` |
| `finance/cashflow-model.md` | DUPLICATE | Testo finance generico. | Medio futuro. | Sovrapposto. | Consolidare. | `finance/studio-unit-economics.md` |
| `finance/chart-of-accounts.md` | PARTIAL | Piano conti interno. | Utile futuro. | Non dettagliato. | Completare con contabile. | `finance/studio-unit-economics.md` |
| `finance/compensation-control.md` | DUPLICATE | Testo finance generico. | Basso. | Sovrapposto. | Consolidare. | `organization/compensation-models.md` |
| `finance/cost-model.md` | PARTIAL | Cost model. | Utile. | Generico. | Collegare dati reali. | `finance/studio-unit-economics.md` |
| `finance/financial-kpis.md` | DUPLICATE | KPI finance generico. | Basso. | Duplica dashboard. | Consolidare. | `dashboards/executive-dashboard.md` |
| `finance/label-unit-economics.md` | PARTIAL | Economics label. | Futuro utile. | Non P0 immediato. | Posticipare. | `finance/studio-unit-economics.md` |
| `finance/payment-control.md` | PARTIAL | Controllo pagamenti. | Utile P0. | Generico. | Dettagliare dopo regole incasso. | `finance/studio-unit-economics.md` |
| `finance/release-budget.md` | PARTIAL | Budget release. | Utile. | Mancano dati. | Completare per release reali. | `label/release-pipeline.md` |
| `finance/revenue-model.md` | PARTIAL | Revenue model. | Utile. | Generico. | Collegare ricavi reali. | `finance/studio-unit-economics.md` |
| `finance/studio-unit-economics.md` | READY | Modello economics studio. | Alto. | Da compilare. | Usare per prezzi. | `finance/studio-unit-economics.md` |
| `label/artist-development.md` | DUPLICATE | Testo label generico. | Basso. | Placeholder. | Consolidare. | `organization/team-capability-matrix.md` |
| `label/artist-management.md` | DUPLICATE | Testo label generico. | Basso. | Placeholder. | Consolidare. | `context/artists-current.md` |
| `label/asset-management.md` | DUPLICATE | Testo label generico. | Medio. | Poco specifico. | Unire a catalogo. | `label/catalog-management.md` |
| `label/catalog-management.md` | READY | Processo catalogo. | Alto. | Serve dato reale. | Usare. | `label/catalog-management.md` |
| `label/distributor-workflow.md` | DUPLICATE | Testo label generico. | Medio. | Poco specifico. | Unire a release. | `label/release-pipeline.md` |
| `label/metadata-standard.md` | READY | Regole metadata. | Alto. | Serve distributor. | Usare. | `label/metadata-standard.md` |
| `label/release-calendar.md` | DUPLICATE | Testo label generico. | Medio. | Non e calendario reale. | Unire a release. | `label/release-pipeline.md` |
| `label/release-pipeline.md` | READY | Timeline release. | Alto. | Owner da validare. | Usare. | `label/release-pipeline.md` |
| `label/rights-and-splits.md` | PARTIAL | Diritti/split. | Utile. | Richiede legale. | Completare con professionista. | `label/metadata-standard.md` |
| `label/royalty-workflow.md` | PARTIAL | Royalty. | Futuro utile. | Richiede dati e contratti. | Posticipare. | `finance/payment-control.md` |
| `marketing/artist-release-marketing.md` | DUPLICATE | Testo marketing generico. | Basso. | Ripetuto. | Consolidare. | `marketing/content-system.md` |
| `marketing/campaign-template.md` | TEMPLATE | Template campagna. | Medio. | Non operativo. | Usare quando c'e release. | `marketing/content-system.md` |
| `marketing/channel-strategy.md` | DUPLICATE | Testo marketing generico. | Basso. | Ripetuto. | Consolidare. | `marketing/content-system.md` |
| `marketing/content-pipeline.md` | PARTIAL | Pipeline contenuti. | Medio. | Generico. | Completare dopo owner. | `marketing/content-system.md` |
| `marketing/content-responsibilities.md` | DUPLICATE | Responsabilita contenuti. | Basso. | Duplica RACI. | Consolidare. | `organization/responsibility-matrix.md` |
| `marketing/content-system.md` | PARTIAL | Sistema contenuti. | Medio. | Serve piano reale. | Tenere canonico marketing. | `marketing/content-system.md` |
| `marketing/format-development.md` | PLACEHOLDER | Format futuri. | Basso. | Non P0. | Posticipare. | `strategy/growth-strategy.md` |
| `marketing/studio-marketing.md` | DUPLICATE | Marketing studio generico. | Medio. | Poco specifico. | Consolidare. | `marketing/content-system.md` |
| `operations/checklists/access-checklist.md` | TEMPLATE | Checklist generica. | Medio. | Troppo breve. | Collegare accessi. | `studio/access-management.md` |
| `operations/checklists/content-checklist.md` | TEMPLATE | Checklist generica. | Basso. | Troppo breve. | Completare dopo content owner. | `marketing/content-system.md` |
| `operations/checklists/release-checklist.md` | TEMPLATE | Checklist generica. | Medio. | Troppo breve. | Collegare release pipeline. | `label/release-pipeline.md` |
| `operations/checklists/session-checklist.md` | TEMPLATE | Checklist generica. | Medio. | Troppo breve. | Collegare session workflow. | `studio/session-workflow.md` |
| `operations/escalation-matrix.md` | READY | Escalation. | Utile. | Da allineare RACI. | Tenere. | `organization/responsibility-matrix.md` |
| `operations/handoff-system.md` | PARTIAL | Passaggi consegne. | Utile. | Generico. | Usare in task board. | `operations/process-map.md` |
| `operations/monthly-operations.md` | PARTIAL | Report mensile. | Utile. | Mancano dati reali. | Usare dopo dashboard. | `dashboards/executive-dashboard.md` |
| `operations/process-map.md` | READY | Mappa processi P0/P1. | Alto. | Da aggiornare con P0 dettagliati. | Tenere. | `operations/process-map.md` |
| `operations/quality-control.md` | READY | QC studio/release/contenuti. | Utile. | Breve. | Ampliare dopo test. | `operations/process-map.md` |
| `operations/sop-index.md` | PARTIAL | Indice SOP. | Utile. | Lista troppo ampia. | Limitare P0. | `operations/process-map.md` |
| `operations/weekly-operations.md` | PARTIAL | Meeting weekly. | Utile. | Serve owner. | Usare. | `organization/meeting-system.md` |
| `operations/sops/accesso-autonomo.md` | PARTIAL | SOP generata. | Utile P0. | Step generici. | Riscrivere con regole accesso. | `studio/access-management.md` |
| `operations/sops/accoglienza-cliente.md` | PARTIAL | SOP generata. | Utile P0. | Step generici. | Dettagliare. | `studio/session-workflow.md` |
| `operations/sops/apertura-studio.md` | PARTIAL | SOP generata. | Utile P0. | Step generici. | Dettagliare. | `studio/opening-checklist.md` |
| `operations/sops/backup-sessione.md` | PARTIAL | SOP generata. | Utile P0. | Step generici. | Dettagliare. | `studio/session-workflow.md` |
| `operations/sops/cancellazione.md` | PARTIAL | SOP generata. | Utile. | Step generici. | Dettagliare dopo regole pagamento. | `studio/booking-workflow.md` |
| `operations/sops/chiusura-studio.md` | PARTIAL | SOP generata. | Utile P0. | Step generici. | Dettagliare. | `studio/opening-checklist.md` |
| `operations/sops/controllo-attrezzatura.md` | PARTIAL | SOP generata. | Utile P0. | Step generici. | Dettagliare con inventario. | `studio/equipment-register.md` |
| `operations/sops/controllo-qualita.md` | PARTIAL | SOP generata. | Utile. | Step generici. | Dettagliare. | `operations/quality-control.md` |
| `operations/sops/danno-attrezzatura.md` | PARTIAL | SOP generata. | Utile. | Serve responsabilita legale. | Validare. | `studio/incident-management.md` |
| `operations/sops/emergenza.md` | PARTIAL | SOP generata. | Utile. | Troppo generica. | Dettagliare numeri/procedure. | `studio/incident-management.md` |
| `operations/sops/incasso.md` | PARTIAL | SOP generata. | Utile P0. | Serve regola fiscale. | Dettagliare. | `finance/payment-control.md` |
| `operations/sops/mancato-pagamento.md` | PARTIAL | SOP generata. | Utile. | Serve policy. | Dettagliare. | `finance/payment-control.md` |
| `operations/sops/manutenzione.md` | PARTIAL | SOP generata. | Utile. | Serve inventario. | Dettagliare. | `studio/maintenance-register.md` |
| `operations/sops/naming-file.md` | PARTIAL | SOP generata. | Utile P0. | Manca naming concreto. | Completare. | `label/catalog-management.md` |
| `operations/sops/passaggio-consegne.md` | PARTIAL | SOP generata. | Utile. | Generico. | Usare con task board. | `operations/handoff-system.md` |
| `operations/sops/preparazione-sala.md` | PARTIAL | SOP generata. | Utile. | Generico. | Dettagliare per sala. | `studio/opening-checklist.md` |
| `operations/sops/pulizia.md` | PARTIAL | SOP generata. | Utile. | Generico. | Dettagliare. | `studio/opening-checklist.md` |
| `operations/sops/ritardo.md` | PARTIAL | SOP generata. | Utile. | Serve policy cliente. | Dettagliare. | `studio/booking-workflow.md` |
| `operations/sops/uso-artisti.md` | PARTIAL | SOP generata. | Utile. | Serve access policy. | Collegare accessi. | `studio/access-management.md` |
| `operations/sops/uso-persone-chiave.md` | PARTIAL | SOP generata. | Utile. | Serve access policy. | Collegare accessi. | `studio/access-management.md` |
| `operations/sops/uso-senza-santos.md` | PARTIAL | SOP generata. | Utile P0. | Serve formazione e registro. | Dettagliare. | `studio/access-management.md` |
| `organization/compensation-models.md` | READY | Modelli compenso. | Utile. | Richiede professionisti. | Tenere. | `organization/compensation-models.md` |
| `organization/conflict-management.md` | READY | Gestione conflitti. | Utile. | Breve. | Tenere. | `organization/responsibility-matrix.md` |
| `organization/decision-rights.md` | READY | Diritti decisionali. | Utile. | Soglie mancanti. | Aggiornare con Santos/Flavio. | `DECISIONS.md` |
| `organization/internal-interview-template.md` | TEMPLATE | Template intervista. | Alto. | Prima versione generica. | Aggiornato. | `organization/interviews/*.md` |
| `organization/meeting-system.md` | READY | Sistema riunioni. | Utile. | Partecipanti da validare. | Tenere. | `organization/meeting-system.md` |
| `organization/onboarding.md` | PARTIAL | Onboarding. | Utile. | Generico. | Completare dopo ruoli. | `organization/role-assignment-criteria.md` |
| `organization/org-chart-current.md` | READY | Organigramma attuale. | Utile per collo di bottiglia. | Semplice. | Tenere supporto. | `organization/org-chart-target.md` |
| `organization/org-chart-target.md` | READY | Target e bozza minima. | Alto. | Da validare dopo interviste. | Aggiornato. | `organization/org-chart-target.md` |
| `organization/performance-management.md` | PARTIAL | Performance. | Utile. | Generico. | Collegare KPI ruoli. | `organization/role-assignment-criteria.md` |
| `organization/responsibility-matrix.md` | READY | RACI con stati. | Alto. | Owner da validare. | Aggiornato. | `organization/responsibility-matrix.md` |
| `organization/people/flavio.md` | PARTIAL | Scheda Flavio. | Utile. | Serve intervista. | Aggiornare dopo intervista. | `organization/interviews/flavio-interview.md` |
| `organization/people/gianchy.md` | PARTIAL | Scheda Gianchy. | Utile. | Serve intervista. | Aggiornare dopo intervista. | `organization/interviews/gianchy-interview.md` |
| `organization/people/ivory.md` | PARTIAL | Scheda Ivory. | Utile. | Serve intervista. | Aggiornare dopo intervista. | `organization/interviews/ivory-interview.md` |
| `organization/people/rigbo.md` | PARTIAL | Scheda Rigbo. | Utile. | Serve intervista. | Aggiornare dopo intervista. | `organization/interviews/rigbo-interview.md` |
| `organization/people/santos.md` | PARTIAL | Scheda Santos. | Utile. | Serve intervista. | Aggiornare dopo intervista. | `organization/interviews/santos-interview.md` |
| `organization/people/spleen.md` | PARTIAL | Scheda Spleen. | Utile. | Serve intervista. | Aggiornare dopo intervista. | `organization/interviews/spleen-interview.md` |
| `organization/role-scorecards/admin-finance-support.md` | TEMPLATE | Scorecard ruolo. | Medio. | Non assegnata. | Usare dopo criteri. | `organization/role-assignment-criteria.md` |
| `organization/role-scorecards/artist-development-support.md` | TEMPLATE | Scorecard ruolo. | Medio. | Non assegnata. | Usare dopo criteri. | `organization/role-assignment-criteria.md` |
| `organization/role-scorecards/booking-crm-owner.md` | TEMPLATE | Scorecard ruolo. | Alto. | Non assegnata. | Usare dopo interviste. | `organization/role-assignment-criteria.md` |
| `organization/role-scorecards/catalog-manager.md` | TEMPLATE | Scorecard ruolo. | Alto. | Non assegnata. | Usare dopo interviste. | `organization/role-assignment-criteria.md` |
| `organization/role-scorecards/content-manager.md` | TEMPLATE | Scorecard ruolo. | Medio. | Non assegnata. | Usare dopo interviste. | `organization/role-assignment-criteria.md` |
| `organization/role-scorecards/founder-strategy-director.md` | PARTIAL | Scorecard Santos. | Medio. | Da validare con Santos. | Aggiornare. | `organization/interviews/santos-interview.md` |
| `organization/role-scorecards/operations-coordinator.md` | TEMPLATE | Scorecard ruolo. | Medio. | Non assegnata. | Usare dopo interviste. | `organization/role-assignment-criteria.md` |
| `organization/role-scorecards/release-manager.md` | TEMPLATE | Scorecard ruolo. | Alto. | Non assegnata. | Usare dopo interviste. | `organization/role-assignment-criteria.md` |
| `organization/role-scorecards/studio-manager.md` | TEMPLATE | Scorecard ruolo. | Alto. | Non assegnata. | Usare dopo interviste. | `organization/role-assignment-criteria.md` |
| `strategy/12-month-plan.md` | PARTIAL | Piano annuale. | Utile. | Alto livello. | Tenere supporto. | `ROADMAP.md` |
| `strategy/business-model.md` | READY | Linee ricavo. | Utile. | Numeri da validare. | Tenere. | `context/current-state.md` |
| `strategy/delegation-strategy.md` | READY | Piano deleghe. | Alto. | Nomi da validare. | Usare dopo interviste. | `organization/responsibility-matrix.md` |
| `strategy/growth-strategy.md` | PARTIAL | Crescita. | Utile futuro. | Non P0. | Posticipare. | `ROADMAP.md` |
| `strategy/hiring-roadmap.md` | PARTIAL | Hiring. | Utile futuro. | Prematuro. | Tenere come guardrail. | `ROADMAP.md` |
| `strategy/operating-model.md` | READY | Mappa funzioni. | Alto. | Ampia. | Usare come riferimento. | `organization/responsibility-matrix.md` |
| `strategy/risk-register.md` | READY | Rischi. | Utile. | Da aggiornare. | Tenere. | `AUDIT_REPORT.md` |
| `strategy/team-development-roadmap.md` | PARTIAL | Sviluppo team. | Utile. | Da collegare interviste. | Tenere. | `organization/team-capability-matrix.md` |
| `strategy/vision-and-positioning.md` | PARTIAL | Vision. | Utile. | Alto livello. | Tenere supporto. | `context/current-state.md` |
| `studio/access-management.md` | READY | Livelli accesso. | Alto. | Serve elenco persone autorizzate. | Attivare. | `studio/access-management.md` |
| `studio/booking-workflow.md` | READY | SOP booking. | Utile. | Generica ma applicabile. | Dettagliare dopo policy. | `commercial/crm-model.md` |
| `studio/capacity-plan.md` | PLACEHOLDER | Studio generico. | Basso. | Nessuna capacita reale. | Completare con orari. | `studio/operating-model.md` |
| `studio/client-experience.md` | PLACEHOLDER | Studio generico. | Basso. | Non specifico. | Consolidare. | `studio/session-workflow.md` |
| `studio/equipment-register.md` | PLACEHOLDER | Registro gear. | Potenziale alto. | Nessun inventario. | Compilare. | `studio/access-management.md` |
| `studio/incident-management.md` | PLACEHOLDER | Incidenti. | Medio. | Generico. | Completare. | `operations/escalation-matrix.md` |
| `studio/maintenance-register.md` | PLACEHOLDER | Manutenzione. | Medio. | Nessun dato. | Compilare. | `studio/equipment-register.md` |
| `studio/opening-checklist.md` | READY | Checklist apertura. | Utile. | Da testare. | Usare. | `studio/operating-model.md` |
| `studio/opening-plan.md` | READY | Piano apertura. | Utile. | Da calendarizzare. | Usare. | `ROADMAP.md` |
| `studio/operating-model.md` | READY | Flusso cliente studio. | Alto. | Owner da validare. | Canonico. | `studio/operating-model.md` |
| `studio/responsibilities.md` | DUPLICATE | Studio generico. | Basso. | Duplica RACI. | Archiviare come supporto. | `organization/responsibility-matrix.md` |
| `studio/services.md` | DUPLICATE | Studio generico. | Medio. | Duplica services/pricing. | Consolidare. | `context/services-current.md` |
| `studio/session-workflow.md` | READY | SOP sessione. | Utile. | Generica ma P0. | Dettagliare. | `studio/session-workflow.md` |
| `studio/studio-kpis.md` | PLACEHOLDER | KPI studio. | Basso. | Duplica dashboard. | Consolidare. | `dashboards/executive-dashboard.md` |
| `templates/agreements-draft/README.md` | TEMPLATE | Avviso bozze accordi. | Utile. | Non operativo. | Tenere. | `organization/compensation-models.md` |
| `templates/briefs/release-brief.md` | TEMPLATE | Brief release. | Utile. | Da compilare. | Usare. | `label/release-pipeline.md` |
| `templates/briefs/session-brief.md` | TEMPLATE | Brief sessione. | Utile. | Da compilare. | Usare. | `studio/session-workflow.md` |
| `templates/forms/internal-interview-form.md` | DUPLICATE | Copia vecchio template. | Basso. | Duplica intervista. | Archiviare. | `organization/interviews/*.md` |
| `templates/meetings/meeting-notes.md` | TEMPLATE | Verbale meeting. | Utile. | Da usare. | Tenere. | `organization/meeting-system.md` |
| `templates/onboarding/collaborator-onboarding.md` | TEMPLATE | Checklist onboarding. | Utile. | Da personalizzare. | Tenere. | `organization/onboarding.md` |
| `templates/reports/weekly-report.md` | TEMPLATE | Report settimanale. | Utile. | Da collegare KPI. | Usare. | `operations/weekly-operations.md` |
| `templates/scorecards/role-scorecard-template.md` | TEMPLATE | Template scorecard. | Utile. | Da usare dopo ruoli. | Tenere. | `organization/role-assignment-criteria.md` |
| `tools/generate_docs.py` | OBSOLETE | Generatore iniziale. | Storico. | Sovrascrive contenuti se riattivato. | Non usare senza backup/commit. | `AUDIT_REPORT.md` |

## Azioni consigliate

1. Usare solo i documenti canonici per lavorare nelle prossime 2 settimane.
2. Compilare le sei interviste prima di nominare owner.
3. Aggiornare `team-capability-matrix.md`.
4. Attivare solo processi P0 indicati in `FIRST_PHASE_REPORT.md`.
5. Non eliminare subito i duplicati: marcarli come supporto e consolidarli progressivamente.
6. Non rieseguire il generatore senza backup o commit.
