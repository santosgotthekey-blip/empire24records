/**
 * Script di creazione del Google Form per le interviste team Empire24.
 * Eseguire createEmpire24TeamQuestionnaire() da Google Apps Script.
 */

function createEmpire24TeamQuestionnaire() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(30000)) {
    throw new Error('Creazione già in corso. Riprova tra qualche minuto.');
  }

  try {
    const stored = getStoredConfiguration_();
    if (stored.formId || stored.spreadsheetId) {
      validateStoredConfiguration_(stored);
      logEmpire24FormLinks_(stored.formId, stored.spreadsheetId);
      Logger.log('Configurazione esistente trovata. Nessun nuovo form creato.');
      return {
        formId: stored.formId,
        spreadsheetId: stored.spreadsheetId,
        created: false
      };
    }

    const form = FormApp.create(FORM_TITLE);
    configureFormSettings_(form);

    const spreadsheet = SpreadsheetApp.create(RESPONSE_SPREADSHEET_NAME);

    const nameItem = form.addMultipleChoiceItem()
      .setTitle(FORM_START_QUESTION.title)
      .setHelpText(FORM_START_QUESTION.helpText)
      .setRequired(FORM_START_QUESTION.required);

    const memberPages = createMemberSections_(form);
    const commonFirstPage = createCommonSections_(form);
    const finalPage = createFinalSection_(form);

    configureMemberRouting_(memberPages, commonFirstPage);
    configureNameRouting_(nameItem, memberPages);
    finalPage.setGoToPage(FormApp.PageNavigationType.SUBMIT);

    connectResponseSpreadsheet_(form, spreadsheet);
    createAnalysisSheets_(spreadsheet);

    const properties = PropertiesService.getScriptProperties();
    properties.setProperty(PROPERTY_KEYS.FORM_ID, form.getId());
    properties.setProperty(PROPERTY_KEYS.SPREADSHEET_ID, spreadsheet.getId());

    logEmpire24FormLinks_(form.getId(), spreadsheet.getId());
    Logger.log('Questionario Empire24 creato correttamente.');

    return {
      formId: form.getId(),
      spreadsheetId: spreadsheet.getId(),
      created: true
    };
  } catch (error) {
    Logger.log('Errore durante la creazione del questionario: ' + error.message);
    throw error;
  } finally {
    lock.releaseLock();
  }
}

function getEmpire24FormLinks() {
  const stored = getStoredConfiguration_();
  validateStoredConfiguration_(stored);
  logEmpire24FormLinks_(stored.formId, stored.spreadsheetId);
  return stored;
}

function resetEmpire24FormConfiguration() {
  const properties = PropertiesService.getScriptProperties();
  properties.deleteProperty(PROPERTY_KEYS.FORM_ID);
  properties.deleteProperty(PROPERTY_KEYS.SPREADSHEET_ID);
  Logger.log('ID salvati rimossi. Nessun form e nessun foglio sono stati eliminati.');
}

function configureFormSettings_(form) {
  form.setTitle(FORM_TITLE);
  form.setDescription(FORM_DESCRIPTION);
  form.setCollectEmail(COLLECT_EMAIL);
  form.setLimitOneResponsePerUser(LIMIT_ONE_RESPONSE_PER_USER);
  form.setAllowResponseEdits(ALLOW_RESPONSE_EDITS);
  form.setShowLinkToRespondAgain(SHOW_LINK_TO_RESPOND_AGAIN);
  form.setPublishingSummary(PUBLISH_SUMMARY);
  form.setAcceptingResponses(true);
}

function createMemberSections_(form) {
  const pages = {};

  MEMBER_SECTIONS.forEach(function(section) {
    const page = form.addPageBreakItem()
      .setTitle(section.title)
      .setHelpText(section.description);

    addQuestions_(form, section.questions);
    pages[section.member] = page;
  });

  return pages;
}

function createCommonSections_(form) {
  let firstPage = null;

  COMMON_SECTIONS.forEach(function(section, index) {
    const page = form.addPageBreakItem()
      .setTitle(section.title)
      .setHelpText(section.description);

    if (index === 0) {
      firstPage = page;
    }

    addQuestions_(form, section.questions);
  });

  return firstPage;
}

function createFinalSection_(form) {
  const page = form.addPageBreakItem()
    .setTitle(FINAL_SECTION.title)
    .setHelpText(FINAL_SECTION.description);

  addQuestions_(form, FINAL_SECTION.questions);
  return page;
}

function addQuestions_(form, questions) {
  questions.forEach(function(question) {
    switch (question.type) {
      case QUESTION_TYPES.SHORT:
        form.addTextItem()
          .setTitle(question.title)
          .setRequired(Boolean(question.required));
        break;

      case QUESTION_TYPES.PARAGRAPH:
        form.addParagraphTextItem()
          .setTitle(question.title)
          .setRequired(Boolean(question.required));
        break;

      case QUESTION_TYPES.MULTIPLE_CHOICE:
        form.addMultipleChoiceItem()
          .setTitle(question.title)
          .setChoiceValues(question.options)
          .setRequired(Boolean(question.required));
        break;

      case QUESTION_TYPES.CHECKBOX:
        form.addCheckboxItem()
          .setTitle(question.title)
          .setChoiceValues(question.options)
          .setRequired(Boolean(question.required));
        break;

      case QUESTION_TYPES.SCALE:
        form.addScaleItem()
          .setTitle(question.title)
          .setBounds(question.bounds[0], question.bounds[1])
          .setLabels(question.labels[0], question.labels[1])
          .setRequired(Boolean(question.required));
        break;

      case QUESTION_TYPES.GRID:
        form.addGridItem()
          .setTitle(question.title)
          .setRows(question.rows)
          .setColumns(question.columns)
          .setRequired(Boolean(question.required));
        break;

      default:
        throw new Error('Tipo domanda non supportato: ' + question.type);
    }
  });
}

function configureMemberRouting_(memberPages, commonFirstPage) {
  TEAM_MEMBERS.forEach(function(member) {
    if (!memberPages[member]) {
      throw new Error('Sezione mancante per membro: ' + member);
    }

    memberPages[member].setGoToPage(commonFirstPage);
  });
}

function configureNameRouting_(nameItem, memberPages) {
  const choices = TEAM_MEMBERS.map(function(member) {
    if (!memberPages[member]) {
      throw new Error('Pagina di destinazione non trovata per: ' + member);
    }

    return nameItem.createChoice(member, memberPages[member]);
  });

  nameItem.setChoices(choices);
}

function connectResponseSpreadsheet_(form, spreadsheet) {
  const temporaryName = '__setup_tmp__';
  const firstSheet = spreadsheet.getSheets()[0];
  firstSheet.setName(temporaryName);

  form.setDestination(FormApp.DestinationType.SPREADSHEET, spreadsheet.getId());
  SpreadsheetApp.flush();
  Utilities.sleep(1500);

  const responseSheet = findResponseSheet_(spreadsheet, temporaryName);
  responseSheet.setName('Risposte modulo');

  const temporarySheet = spreadsheet.getSheetByName(temporaryName);
  if (temporarySheet && spreadsheet.getSheets().length > 1) {
    spreadsheet.deleteSheet(temporarySheet);
  }
}

function findResponseSheet_(spreadsheet, temporaryName) {
  const sheets = spreadsheet.getSheets();
  const responseSheet = sheets.filter(function(sheet) {
    const name = sheet.getName();
    return name !== temporaryName && (
      name.indexOf('Form Responses') === 0 ||
      name.indexOf('Risposte del modulo') === 0 ||
      name.indexOf('Risposte modulo') === 0
    );
  })[0];

  if (responseSheet) {
    return responseSheet;
  }

  const fallbackSheet = sheets.filter(function(sheet) {
    return sheet.getName() !== temporaryName;
  })[0];

  if (fallbackSheet) {
    return fallbackSheet;
  }

  return spreadsheet.getSheetByName(temporaryName);
}

function createAnalysisSheets_(spreadsheet) {
  ANALYSIS_SHEETS.forEach(function(sheetConfig) {
    const sheet = getOrCreateSheet_(spreadsheet, sheetConfig.name);

    if (sheetConfig.headers.length > 0) {
      sheet.getRange(1, 1, 1, sheetConfig.headers.length).setValues([sheetConfig.headers]);
      sheet.setFrozenRows(1);
      sheet.autoResizeColumns(1, sheetConfig.headers.length);
    }

    if (sheetConfig.name === 'Sintesi persone') {
      addStatusValidation_(sheet, 2, 14, 200);
      addStatusValidation_(sheet, 2, 15, 200);
      addStatusValidation_(sheet, 2, 16, 200);
      addStatusValidation_(sheet, 2, 17, 200);
    }
  });
}

function getOrCreateSheet_(spreadsheet, name) {
  const existing = spreadsheet.getSheetByName(name);
  if (existing) {
    return existing;
  }

  return spreadsheet.insertSheet(name);
}

function addStatusValidation_(sheet, startRow, column, rowCount) {
  const rule = SpreadsheetApp.newDataValidation()
    .requireValueInList(PEOPLE_STATUS_VALUES, true)
    .setAllowInvalid(false)
    .build();

  sheet.getRange(startRow, column, rowCount, 1).setDataValidation(rule);
}

function getStoredConfiguration_() {
  const properties = PropertiesService.getScriptProperties();
  return {
    formId: properties.getProperty(PROPERTY_KEYS.FORM_ID),
    spreadsheetId: properties.getProperty(PROPERTY_KEYS.SPREADSHEET_ID)
  };
}

function validateStoredConfiguration_(stored) {
  if (!stored.formId || !stored.spreadsheetId) {
    throw new Error('Configurazione incompleta. Esegui createEmpire24TeamQuestionnaire oppure resetEmpire24FormConfiguration se devi rigenerare.');
  }

  FormApp.openById(stored.formId);
  SpreadsheetApp.openById(stored.spreadsheetId);
}

function logEmpire24FormLinks_(formId, spreadsheetId) {
  const form = FormApp.openById(formId);
  const spreadsheet = SpreadsheetApp.openById(spreadsheetId);

  Logger.log('URL modifica form: ' + form.getEditUrl());
  Logger.log('URL compilazione form: ' + form.getPublishedUrl());
  Logger.log('URL foglio risposte: ' + spreadsheet.getUrl());
}
