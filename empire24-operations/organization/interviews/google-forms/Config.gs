/**
 * Configurazione canonica per il questionario Google Forms del team Empire24.
 * Modificare qui testi, opzioni, sezioni e nomi fogli. Evitare di inserire
 * configurazioni operative direttamente in Code.gs.
 */

const FORM_TITLE = 'Empire24 Records — Intervista organizzativa del team';
const RESPONSE_SPREADSHEET_NAME = 'Empire24 — Risposte interviste team';

const COLLECT_EMAIL = false;
const LIMIT_ONE_RESPONSE_PER_USER = false;
const ALLOW_RESPONSE_EDITS = false;
const SHOW_LINK_TO_RESPOND_AGAIN = false;
const PUBLISH_SUMMARY = false;

const PROPERTY_KEYS = {
  FORM_ID: 'EMPIRE24_TEAM_QUESTIONNAIRE_FORM_ID',
  SPREADSHEET_ID: 'EMPIRE24_TEAM_QUESTIONNAIRE_SPREADSHEET_ID'
};

const FORM_DESCRIPTION = [
  'Questo questionario serve a comprendere competenze, disponibilità, interessi e possibili responsabilità all\'interno di Empire24 Records e dello studio di Ponte San Giovanni.',
  '',
  'Non rappresenta un\'assegnazione automatica di ruoli e non costituisce un accordo economico.',
  '',
  'Le risposte saranno trattate come informazioni riservate interne e usate per organizzare meglio il lavoro, evitare responsabilità poco chiare, individuare bisogni di formazione e costruire il piano operativo dei prossimi 90 giorni.',
  '',
  'Percorso successivo: questionario, colloquio, prova operativa, eventuale formalizzazione del ruolo.',
  '',
  'Tempo stimato: 15-20 minuti.'
].join('\n');

const TEAM_MEMBERS = ['Flavio', 'Gianchy', 'Rigbo', 'Ivory', 'Spleen', 'Santos'];

const QUESTION_TYPES = {
  SHORT: 'SHORT',
  PARAGRAPH: 'PARAGRAPH',
  MULTIPLE_CHOICE: 'MULTIPLE_CHOICE',
  CHECKBOX: 'CHECKBOX',
  SCALE: 'SCALE',
  GRID: 'GRID'
};

const SCALE_COLUMNS = ['1', '2', '3', '4', '5'];

const COMPETENCE_ROWS = [
  'Gestione dello studio',
  'Apertura e chiusura dello studio',
  'Accoglienza clienti',
  'Booking e prenotazioni',
  'Customer care',
  'Preventivi e follow-up',
  'Registrazione audio',
  'Produzione musicale',
  'Mix e mastering',
  'Organizzazione file e backup',
  'Catalogo musicale',
  'Metadata e split',
  'DistroKid e distribuzione',
  'Release management',
  'Produzione di contenuti',
  'Video editing',
  'Pubblicazione social',
  'Ideazione di format',
  'Commerciale e acquisizione clienti',
  'A&R e scouting',
  'Artist development',
  'Organizzazione eventi',
  'Amministrazione e registri',
  'Controllo dell\'attrezzatura',
  'Manutenzione tecnica',
  'Google Sheets',
  'Google Drive o servizi cloud',
  'Software di project management'
];

const INTEREST_ROWS = [
  'Gestione quotidiana dello studio',
  'Booking e CRM',
  'Accoglienza clienti',
  'Registrazione clienti',
  'Produzione musicale',
  'Mix e mastering',
  'Organizzazione file e backup',
  'Catalogo e metadata',
  'Release management',
  'Content creation',
  'Pubblicazione social',
  'Ideazione format',
  'Acquisizione clienti',
  'Partnership',
  'A&R e scouting',
  'Artist development',
  'Eventi e community',
  'Amministrazione',
  'Controllo economico',
  'Manutenzione e attrezzatura',
  'Coordinamento del team'
];

const FORM_START_QUESTION = {
  title: 'Nome',
  helpText: 'Seleziona il tuo nome. Il modulo mostrerà automaticamente le sezioni pertinenti.',
  required: true
};

const MEMBER_SECTIONS = [
  {
    member: 'Flavio',
    title: 'Domande specifiche per Flavio',
    description: 'Questa sezione chiarisce responsabilità societarie, operative, economiche e organizzative.',
    next: 'COMMON',
    questions: [
      paragraphQuestion('Quali responsabilità consideri parte del tuo ruolo di socio?', true),
      paragraphQuestion('Quali decisioni ritieni debbano essere prese congiuntamente da te e Santos?', true),
      checkboxQuestion('Saresti disponibile a gestire stabilmente alcune di queste attività?', [
        'Risposte ai clienti',
        'Preventivi',
        'Prenotazioni',
        'Reminder',
        'CRM',
        'Registro operativo',
        'Report settimanale',
        'Incassi e controllo pagamenti',
        'Acquisti',
        'Partnership',
        'Amministrazione',
        'Nessuna'
      ], true),
      multipleChoiceQuestion('Quante ore settimanali puoi garantire per le responsabilità societarie e operative?', [
        'Meno di 3',
        '3-5',
        '6-10',
        '11-15',
        'Più di 15'
      ], true),
      paragraphQuestion('Quali responsabilità non vuoi assumere?', true)
    ]
  },
  {
    member: 'Gianchy',
    title: 'Domande specifiche per Gianchy',
    description: 'Questa sezione verifica disponibilità a studio operations, sessioni clienti, file, backup e supporto tecnico.',
    next: 'COMMON',
    questions: [
      multipleChoiceQuestion('Saresti disponibile a essere formato per gestire sessioni con clienti ordinari?', [
        'Sì',
        'Sì, ma inizialmente insieme a Santos',
        'Forse',
        'No'
      ], true),
      checkboxQuestion('Quali attività ti senti già in grado di svolgere?', [
        'Organizzazione file',
        'Backup',
        'Metadata',
        'DistroKid',
        'Contenuti',
        'Video editing',
        'Apertura/chiusura studio',
        'Accoglienza clienti',
        'Registrazione',
        'Controllo attrezzatura',
        'Riordino',
        'Altro'
      ], true),
      multipleChoiceQuestion('Saresti interessato a diventare un riferimento operativo dello studio?', [
        'Sì',
        'Sì, dopo formazione',
        'Forse',
        'No'
      ], true),
      paragraphQuestion('Quali competenze vorresti acquisire nei prossimi tre mesi?', true)
    ]
  },
  {
    member: 'Rigbo',
    title: 'Domande specifiche per Rigbo',
    description: 'Questa sezione separa percorso artistico personale e possibile contributo operativo alla struttura.',
    next: 'COMMON',
    questions: artistOperationalQuestions()
  },
  {
    member: 'Ivory',
    title: 'Domande specifiche per Ivory',
    description: 'Questa sezione separa percorso artistico personale e possibile contributo operativo alla struttura.',
    next: 'COMMON',
    questions: artistOperationalQuestions()
  },
  {
    member: 'Spleen',
    title: 'Domande specifiche per Spleen',
    description: 'Questa sezione verifica contributo artistico-operativo, contenuti, format e possibili attività tecniche.',
    next: 'COMMON',
    questions: artistOperationalQuestions().concat([
      checkboxQuestion('Quali attività tecniche o contenuti potresti seguire con maggiore autonomia?', [
        'Ideazione format',
        'Ripresa video',
        'Live stream',
        'Montaggio short',
        'Pubblicazione social',
        'Setup OBS',
        'Supporto sessioni',
        'Supporto creativo agli artisti',
        'Nessuna',
        'Altro'
      ], true),
      paragraphQuestion('Quale format o tipo di contenuto proporresti per Empire24?', true)
    ])
  },
  {
    member: 'Santos',
    title: 'Sezione test Santos',
    description: 'Sezione dedicata al test interno del modulo. Non usare per assegnazioni operative del team.',
    next: 'COMMON',
    questions: [
      multipleChoiceQuestion('Stai compilando come test interno?', [
        'Sì',
        'No'
      ], true),
      paragraphQuestion('Note test Santos', false)
    ]
  }
];

const COMMON_SECTIONS = [
  {
    key: 'profile',
    title: 'Profilo e coinvolgimento',
    description: 'Informazioni generali sul rapporto attuale con Empire24.',
    questions: [
      checkboxQuestion('Quale rapporto hai attualmente con Empire24?', [
        'Socio',
        'Artista',
        'Collaboratore creativo',
        'Collaboratore operativo',
        'Producer',
        'Recording engineer',
        'Content creator',
        'Supporto occasionale',
        'Altro'
      ], true),
      shortQuestion('Come descriveresti oggi il tuo coinvolgimento nel progetto?', false),
      scaleQuestion('Quanto vuoi essere coinvolto nei prossimi 6-12 mesi?', 'Coinvolgimento occasionale', 'Responsabilità continuativa', true)
    ]
  },
  {
    key: 'availability',
    title: 'Disponibilità reale',
    description: 'Questa sezione misura ore, giorni, presenza fisica e continuità.',
    questions: [
      multipleChoiceQuestion('Quante ore alla settimana puoi dedicare realisticamente a Empire24?', [
        'Meno di 3 ore',
        '3-5 ore',
        '6-10 ore',
        '11-15 ore',
        '16-20 ore',
        '21-25 ore',
        'Più di 25 ore'
      ], true),
      checkboxQuestion('In quali giorni sei generalmente disponibile?', [
        'Lunedì',
        'Martedì',
        'Mercoledì',
        'Giovedì',
        'Venerdì',
        'Sabato',
        'Domenica'
      ], true),
      checkboxQuestion('In quali fasce orarie sei generalmente disponibile?', [
        'Mattina',
        'Pomeriggio',
        'Sera',
        'Notte',
        'Variabile'
      ], true),
      multipleChoiceQuestion('Quanto spesso puoi essere presente fisicamente nello studio di Ponte San Giovanni?', [
        'Quasi ogni giorno',
        '3-4 giorni alla settimana',
        '1-2 giorni alla settimana',
        'Alcune volte al mese',
        'Solo occasionalmente',
        'Non posso garantire presenza fisica'
      ], true),
      multipleChoiceQuestion('Puoi garantire continuità per almeno i prossimi sei mesi?', [
        'Sì',
        'Probabilmente sì',
        'Non sono sicuro',
        'No'
      ], true),
      paragraphQuestion('Quali impegni potrebbero limitare la tua disponibilità?', false)
    ]
  },
  {
    key: 'skills',
    title: 'Competenze',
    description: 'Scala competenza: 1 = nessuna esperienza; 2 = conoscenze di base; 3 = autonomia con supervisione; 4 = autonomia operativa; 5 = capacità di gestione e formazione.',
    questions: [
      gridQuestion('Livello di competenza', COMPETENCE_ROWS, SCALE_COLUMNS, true),
      checkboxQuestion('Quali strumenti o software sai usare in autonomia?', [
        'FL Studio',
        'Logic Pro',
        'Pro Tools',
        'Ableton Live',
        'DaVinci Resolve',
        'Premiere Pro',
        'CapCut',
        'Photoshop',
        'Canva',
        'OBS',
        'DistroKid',
        'Google Sheets',
        'Google Drive',
        'Notion',
        'ClickUp',
        'Trello',
        'Instagram Business',
        'TikTok',
        'YouTube Studio',
        'Twitch',
        'Kick',
        'Altro'
      ], true),
      paragraphQuestion('Quali competenze concrete ritieni di poter mettere subito a disposizione?', true),
      paragraphQuestion('In quali attività avresti bisogno di formazione?', false)
    ]
  },
  {
    key: 'interest',
    title: 'Interesse e preferenze',
    description: 'Scala interesse: 1 = nessun interesse; 2 = interesse basso; 3 = disponibile se necessario; 4 = interesse concreto; 5 = desiderio di assumere responsabilità.',
    questions: [
      gridQuestion('Interesse per le diverse aree', INTEREST_ROWS, SCALE_COLUMNS, true),
      paragraphQuestion('Quali tre attività vorresti svolgere maggiormente?', true),
      paragraphQuestion('Quali attività non vuoi svolgere?', true),
      multipleChoiceQuestion('Saresti disponibile a diventare responsabile di una funzione specifica?', [
        'Sì',
        'Sì, dopo un periodo di formazione',
        'Forse',
        'Preferisco solo eseguire attività assegnate',
        'No'
      ], true),
      multipleChoiceQuestion('Saresti disponibile a coordinare altre persone?', [
        'Sì',
        'Sì, ma solo in alcune aree',
        'Forse',
        'No'
      ], true)
    ]
  },
  {
    key: 'workMethod',
    title: 'Metodo di lavoro',
    description: 'Questa sezione verifica affidabilità dichiarata, uso procedure e comunicazione degli imprevisti.',
    questions: [
      scaleQuestion('Quanto ti senti in grado di rispettare scadenze senza promemoria continui?', 'Serve supervisione costante', 'Autonomia alta', true),
      multipleChoiceQuestion('Sei disponibile a utilizzare regolarmente checklist e procedure condivise?', [
        'Sì',
        'Sì, se sono semplici',
        'Solo per attività importanti',
        'Preferisco lavorare senza procedure',
        'No'
      ], true),
      multipleChoiceQuestion('Sei disponibile ad aggiornare Google Sheets o altri strumenti dopo aver completato un\'attività?', [
        'Sempre',
        'Quasi sempre',
        'Solo se richiesto',
        'Difficilmente',
        'No'
      ], true),
      multipleChoiceQuestion('Se accetti un incarico e capisci che non riuscirai a rispettare la scadenza, cosa fai?', [
        'Avviso immediatamente e propongo una nuova soluzione',
        'Avviso quando sono vicino alla scadenza',
        'Aspetto che qualcuno mi chieda aggiornamenti',
        'Provo a risolvere senza comunicare',
        'Altro'
      ], true),
      scaleQuestion('Quanto ti senti autonomo nel risolvere problemi imprevisti?', 'Bassa autonomia', 'Alta autonomia', true),
      multipleChoiceQuestion('Sei disponibile a produrre un breve aggiornamento settimanale sulle attività svolte?', [
        'Sì',
        'Sì, con un modello molto semplice',
        'Solo quando ho attività aperte',
        'Preferirei di no',
        'No'
      ], true)
    ]
  },
  {
    key: 'studio',
    title: 'Studio e responsabilità operative',
    description: 'Questa sezione verifica accessi, gestione studio e attività eseguibili senza Santos.',
    questions: [
      multipleChoiceQuestion('Saresti disponibile a ricevere accesso allo studio e assumerti responsabilità per apertura e chiusura?', [
        'Sì',
        'Sì, dopo formazione',
        'Sì, ma solo in determinati giorni',
        'Non sono sicuro',
        'No'
      ], true),
      multipleChoiceQuestion('Saresti disponibile a gestire lo studio in assenza di Santos?', [
        'Sì, anche con clienti',
        'Sì, ma solo per attività interne',
        'Sì, dopo formazione',
        'Solo insieme a un\'altra persona',
        'No'
      ], true),
      checkboxQuestion('Quali attività sapresti già gestire senza Santos?', [
        'Apertura dello studio',
        'Chiusura dello studio',
        'Accoglienza cliente',
        'Preparazione della sala',
        'Registrazione',
        'Gestione pagamenti',
        'Aggiornamento CRM',
        'Backup dei file',
        'Controllo attrezzatura',
        'Produzione contenuti',
        'Pulizia e riordino',
        'Nessuna al momento'
      ], true),
      paragraphQuestion('Quali responsabilità legate allo studio saresti disposto ad assumere?', true)
    ]
  },
  {
    key: 'economics',
    title: 'Aspetti economici',
    description: 'Questa sezione raccoglie preferenze generali. Non crea accordi economici.',
    questions: [
      multipleChoiceQuestion('Qual è la tua situazione attuale rispetto alla collaborazione?', [
        'Collaboro senza compenso',
        'Ricevo compensi occasionali',
        'Ricevo percentuali o revenue share',
        'Ricevo compensi per singolo lavoro',
        'Non esiste ancora un accordo',
        'Altro'
      ], false),
      checkboxQuestion('Quale modello di compenso preferiresti in futuro?', [
        'Compenso per singola attività',
        'Compenso per sessione',
        'Commissione sui clienti portati',
        'Percentuale sui progetti',
        'Revenue share',
        'Compenso mensile fisso',
        'Rimborso spese',
        'Combinazione di più modelli',
        'Da discutere'
      ], false),
      paragraphQuestion('Quali condizioni minime ti permetterebbero di garantire continuità?', false),
      paragraphQuestion('Hai spese ricorrenti legate alla collaborazione che dovrebbero essere considerate?', false)
    ]
  }
];

const FINAL_SECTION = {
  title: 'Impegno per i prossimi 90 giorni',
  description: 'Questa sezione serve a proporre eventuali responsabilità in prova. Non assegna automaticamente ruoli.',
  questions: [
    paragraphQuestion('Quali risultati concreti pensi di poter ottenere nei prossimi 90 giorni?', true),
    paragraphQuestion('Quale responsabilità saresti disposto ad assumere in prova per 30 giorni?', true),
    shortQuestion('Quante ore settimanali puoi garantire per questa responsabilità?', true),
    paragraphQuestion('Quale supporto o formazione ti servirebbe?', true),
    paragraphQuestion('Come dovrebbe essere misurato il risultato del tuo lavoro?', true),
    paragraphQuestion('C\'è qualcosa che Santos e Flavio dovrebbero sapere prima di assegnarti una responsabilità?', false),
    multipleChoiceQuestion('Confermi che le risposte rappresentano realisticamente la tua disponibilità attuale?', [
      'Sì',
      'In parte, devo chiarire alcuni aspetti',
      'No'
    ], true)
  ]
};

const ANALYSIS_SHEETS = [
  {
    name: 'Risposte modulo',
    headers: []
  },
  {
    name: 'Sintesi persone',
    headers: [
      'nome',
      'rapporto',
      'ore settimanali',
      'disponibilità in presenza',
      'continuità',
      'aree di maggiore competenza',
      'aree di maggiore interesse',
      'attività preferite',
      'attività escluse',
      'disponibilità a coordinare',
      'disponibilità ad aggiornare strumenti',
      'responsabilità proposta per la prova',
      'supporto necessario',
      'stato intervista',
      'stato colloquio',
      'stato prova',
      'decisione finale'
    ]
  },
  {
    name: 'Matrice competenze',
    headers: [
      'persona',
      'area',
      'competenza dichiarata',
      'interesse',
      'ore disponibili',
      'presenza fisica',
      'autonomia percepita',
      'formazione necessaria',
      'osservazione di Santos',
      'risultato colloquio',
      'risultato prova',
      'stato di validazione',
      'indicatore supporto'
    ]
  },
  {
    name: 'Disponibilità',
    headers: [
      'persona',
      'ore settimanali',
      'giorni',
      'fasce orarie',
      'presenza fisica',
      'continuità sei mesi',
      'vincoli dichiarati',
      'note'
    ]
  },
  {
    name: 'Proposte ruoli',
    headers: [
      'persona',
      'ruolo proposto',
      'fonte proposta',
      'motivazione',
      'requisiti',
      'accessi richiesti',
      'rischi',
      'stato',
      'decisione Santos'
    ]
  },
  {
    name: 'Piano prove',
    headers: [
      'persona',
      'responsabilità testata',
      'owner supervisore',
      'data inizio',
      'data fine',
      'durata prevista',
      'output richiesto',
      'KPI',
      'strumenti',
      'livello di accesso',
      'frequenza aggiornamenti',
      'problemi emersi',
      'risultato',
      'decisione'
    ]
  },
  {
    name: 'Note colloqui',
    headers: [
      'persona',
      'data colloquio',
      'intervistatore',
      'punti confermati',
      'punti da validare',
      'rischi',
      'prossima azione',
      'note'
    ]
  }
];

const PEOPLE_STATUS_VALUES = [
  'QUESTIONNAIRE_PENDING',
  'QUESTIONNAIRE_COMPLETED',
  'INTERVIEW_PENDING',
  'INTERVIEW_COMPLETED',
  'TRIAL_PROPOSED',
  'TRIAL_ACTIVE',
  'TRIAL_COMPLETED',
  'ROLE_PROPOSED',
  'ROLE_CONFIRMED',
  'NOT_ASSIGNED'
];

function shortQuestion(title, required) {
  return { type: QUESTION_TYPES.SHORT, title: title, required: required };
}

function paragraphQuestion(title, required) {
  return { type: QUESTION_TYPES.PARAGRAPH, title: title, required: required };
}

function multipleChoiceQuestion(title, options, required) {
  return { type: QUESTION_TYPES.MULTIPLE_CHOICE, title: title, options: options, required: required };
}

function checkboxQuestion(title, options, required) {
  return { type: QUESTION_TYPES.CHECKBOX, title: title, options: options, required: required };
}

function scaleQuestion(title, lowLabel, highLabel, required) {
  return { type: QUESTION_TYPES.SCALE, title: title, bounds: [1, 5], labels: [lowLabel, highLabel], required: required };
}

function gridQuestion(title, rows, columns, required) {
  return { type: QUESTION_TYPES.GRID, title: title, rows: rows, columns: columns, required: required };
}

function artistOperationalQuestions() {
  return [
    multipleChoiceQuestion('Vuoi partecipare solamente come artista o anche alla gestione dell\'organizzazione?', [
      'Solamente come artista',
      'Principalmente come artista, con qualche attività operativa',
      'Artista e collaboratore operativo',
      'Principalmente come collaboratore operativo',
      'Da definire'
    ], true),
    multipleChoiceQuestion('Quante ore puoi dedicare ad attività che non riguardano direttamente la tua musica?', [
      'Nessuna',
      '1-2 ore/settimana',
      '3-5 ore/settimana',
      '6-10 ore/settimana',
      'Più di 10 ore/settimana'
    ], true),
    checkboxQuestion('Quali attività saresti disposto a svolgere anche quando non riguardano direttamente il tuo progetto artistico?', [
      'Contenuti Empire24',
      'Contenuti dello studio',
      'Supporto ad altri artisti',
      'Eventi',
      'Scouting',
      'Organizzazione sessioni',
      'Catalogo',
      'Release',
      'Promozione',
      'Gestione community',
      'Nessuna',
      'Altro'
    ], true),
    paragraphQuestion('Come dovrebbero essere gestite le priorità quando il tuo progetto artistico entra in conflitto con un\'attività della label?', true),
    checkboxQuestion('Oltre al tuo progetto artistico, in quale area potresti contribuire maggiormente?', [
      'Contenuti',
      'Ideazione format',
      'Scouting',
      'A&R',
      'Artist development',
      'Community',
      'Eventi',
      'Promozione release',
      'Supporto creativo',
      'Supporto tecnico',
      'Nessuna',
      'Altro'
    ], true),
    multipleChoiceQuestion('Quante attività operative saresti disposto a completare ogni settimana?', [
      'Nessuna attività fissa',
      '1 attività',
      '2 attività',
      '3-4 attività',
      'Più di 4 attività'
    ], true),
    multipleChoiceQuestion('Saresti disponibile a pubblicare contenuti sui canali ufficiali seguendo un calendario?', [
      'Sì, autonomamente',
      'Sì, con approvazione',
      'Sì, dopo formazione',
      'Solo occasionalmente',
      'No'
    ], true),
    multipleChoiceQuestion('Saresti disponibile a partecipare a una riunione operativa breve ogni settimana?', [
      'Sì',
      'Solo online',
      'Solo quando riguarda il mio progetto',
      'Occasionalmente',
      'No'
    ], true)
  ];
}
