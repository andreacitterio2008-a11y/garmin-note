# Aggiornare le note Garmin dal telefono

Il testo sorgente da modificare è in `note/Teoria dell' allenamento.txt`.
La cartella `note/` contiene i testi da modificare. `index.json`, `notes/` e
`.nojekyll` sono generati automaticamente per il sito pubblicato e non vanno
aggiunti o modificati nel repository.

## Prima configurazione

Nel repository, apri **Settings > Pages** e scegli **GitHub Actions** come
origine di pubblicazione.

## Modificare una nota

1. Apri questo repository nell'app o nel sito GitHub.
2. Vai in `note/` e apri il file `.txt` della nota da cambiare.
3. Premi la matita, modifica il testo e scegli **Commit changes** sul branch
   `main`.
4. In **Actions**, controlla che **Publish notes to GitHub Pages** termini
   correttamente. Al termine, GitHub Pages pubblica la nota aggiornata.

Per aggiungere una nota, crea un nuovo file `.txt` dentro `note/`. Il nome del
file diventa il titolo mostrato nell'app.
