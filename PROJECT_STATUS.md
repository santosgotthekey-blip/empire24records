# Stato progetto - Empire24 Records / GOT THE KEY STUDIOS

Aggiornato localmente: 2026-07-09.

## Direzione del progetto

Il sito sta passando da una semplice pagina vetrina/prenotazione studio a una presenza ufficiale per Empire24 Records.

- Empire24 Records: sito principale della label, del brand musicale e dei servizi creativi.
- GOT THE KEY STUDIOS: landing operativa dello studio fisico di Perugia, zona Ponte San Giovanni.
- La vecchia logica dei due studi separati non fa piu parte del flusso pubblico.

## Pagine attive

- `/`  
  Home principale di Empire24 Records, con collegamento alla landing dello studio.

- `/got-the-key-studios/`  
  Landing ufficiale dello studio, con servizi, regole operative, FAQ, Cal.com e WhatsApp.

- `/prenota-sessione/`  
  Pagina ponte verso `/got-the-key-studios/`, con `noindex`, canonical e redirect client-side.

## Gia fatto

- Creata la landing GOT THE KEY STUDIOS.
- Integrato Cal.com con evento ufficiale:
  `https://cal.com/gotthekeystudios/sessione-di-registrazione-60-minuti`
- Mantenuto WhatsApp come alternativa:
  `https://wa.me/393202254393`
- Collegata la home alla landing dello studio.
- Trasformata `/prenota-sessione/` in pagina ponte.
- Rimossi i vecchi file orfani della prenotazione che contenevano riferimenti alla logica precedente.
- Aggiunta base SEO pre-deploy: `robots.txt`, `sitemap.xml`, meta social e dati strutturati essenziali.
- Aggiunte pagine legali essenziali: privacy e termini prenotazione.
- Aggiunti favicon e touch icon usando il logo gia presente.
- Alleggerita la home in direzione label: navigazione piu chiara, servizi creativi e prezzi non confermati rimossi dalle preview beat.

## Non toccare senza conferma

- DNS e dominio.
- `CNAME`.
- Configurazioni GitHub Pages.
- Prezzi, regole operative e condizioni commerciali.
- Dati non confermati: email dedicata studio, Instagram dedicato studio, importi maggiorazioni, fee accompagnatori.
- Pubblicazione online: niente commit, push o deploy senza richiesta esplicita.

## Prossime task consigliate

1. Revisione contenuti home:
   - chiarire artisti, release e servizi reali;
   - evitare placeholder visibili non confermati.

2. Open Graph dedicata:
   - creare un'immagine social specifica per condivisioni;
   - sostituire l'uso generico del logo come preview.

3. Controllo DNS separato:
   - verificare il dominio root senza `www` nel pannello provider;
   - non modificare DNS da questo repository.

## Controlli utili

```powershell
node --check script.js
node --check got-the-key-studios\studios-script.js
git diff --check
py -m http.server 8000
```

URL locali:

```text
http://localhost:8000/
http://localhost:8000/got-the-key-studios/
http://localhost:8000/prenota-sessione/
```
