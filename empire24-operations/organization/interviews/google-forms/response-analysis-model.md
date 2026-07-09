---
owner: Santos
status: operativo
ultima_revisione: 2026-07-11
---

# Modello analisi risposte

Questo modello serve solo come supporto alla lettura delle risposte del questionario team. Non assegna automaticamente ruoli e non sostituisce colloquio, prova operativa e decisione finale di Santos.

## Principio

Il questionario misura dati dichiarati. Le risposte indicano disponibilita, interesse, competenza percepita e preferenze, ma non dimostrano da sole affidabilita, costanza, qualita del lavoro o capacita di gestione reale.

Colloquio e prova operativa prevalgono sempre sul punteggio indicativo.

## Pesi indicativi

| Fattore | Peso | Fonte principale | Limite |
|---|---:|---|---|
| Competenza | 25% | Griglia competenze e strumenti dichiarati | Competenza auto-valutata, da verificare |
| Disponibilita | 20% | Ore settimanali, giorni, fasce, presenza | Disponibilita dichiarata, non ancora osservata |
| Affidabilita validata | 20% | Colloquio, storico Santos, prova operativa | Non determinabile dal solo questionario |
| Interesse | 15% | Griglia interessi e attivita preferite | Interesse alto non equivale a competenza |
| Autonomia | 10% | Metodo di lavoro, problem solving, gestione scadenze | Da verificare con task reali |
| Continuita | 10% | Garanzia sei mesi e vincoli dichiarati | Puo cambiare per lavoro, famiglia o priorita artistiche |

## Lettura pratica

| Caso | Interpretazione | Azione consigliata |
|---|---|---|
| Competenza alta e interesse alto | Area candidata forte | Proporre colloquio mirato e prova 14-30 giorni |
| Competenza bassa e interesse alto | Area formativa | Valutare training, non assegnare owner |
| Competenza alta e interesse basso | Supporto occasionale possibile | Non forzare ruolo stabile |
| Disponibilita sotto 3 ore | Non adatto a owner continuativo | Usare solo per task puntuali |
| Disponibilita 3-5 ore | Possibile micro-ruolo | Prova piccola con KPI semplice |
| Disponibilita 6-10 ore | Possibile micro-owner | Checklist, accessi limitati e revisione Santos |
| Disponibilita oltre 10 ore | Potenziale owner operativo | Verificare competenza, affidabilita e continuita |
| Rifiuto checklist o registri | Rischio su ruoli critici | Evitare booking, CRM, cassa, catalogo e backup |
| Comunicazione debole sui ritardi | Rischio operativo | Limitare responsabilita e introdurre supervisione |

## Ruoli e stati

Stati ammessi nel foglio `Sintesi persone`:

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

Non usare `ROLE_CONFIRMED` dopo il solo questionario. Lo stato massimo dopo il questionario e, al massimo, `INTERVIEW_PENDING` o `TRIAL_PROPOSED` se Santos decide di approfondire.

## Prove operative

Durata suggerita:
- minimo 14 giorni;
- massimo 30 giorni.

Ogni prova deve avere:
- responsabilita testata;
- owner supervisore;
- data inizio;
- data fine;
- output richiesto;
- KPI;
- strumenti;
- livello di accesso;
- frequenza aggiornamenti;
- problemi emersi;
- risultato;
- decisione.

Non assegnare automaticamente le prove. La prova viene proposta solo dopo lettura delle risposte e colloquio.

## Conflitti di interesse

Per Rigbo, Ivory e Spleen separare sempre:
- percorso artistico personale;
- contributo operativo alla struttura;
- priorita release personali;
- contenuti pubblici;
- eventuali responsabilita verso altri artisti.

Se il progetto artistico personale entra in conflitto con una responsabilita operativa, la decisione non deve essere presa dal solo punteggio del questionario.

## Regola finale

Un ruolo stabile richiede:
1. risposta al questionario;
2. colloquio diretto;
3. prova operativa;
4. risultati osservabili;
5. approvazione Santos;
6. aggiornamento dei documenti operativi.

Il punteggio serve a ordinare le priorita, non a decidere automaticamente.
