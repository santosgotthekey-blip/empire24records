---
owner: Santos
status: bozza-operativa
ultima_revisione: 2026-07-11
---

# Build vs buy

Prezzi verificati da pagine ufficiali il 2026-07-10; possono cambiare e vanno ricontrollati prima di acquistare.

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
