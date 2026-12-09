# Aggiornare le note Garmin dal telefono

I testi sorgente da modificare sono i file `.txt` dentro `note/`. Puoi usare
sottocartelle come categorie e sottocategorie: per esempio
`note/Fisica/Elettrostatica.txt` e `note/Ginnastica/Lo sport/Allenamento.txt`.
Sull'orologio appariranno menu `Fisica > Elettrostatica` e
`Ginnastica > Lo sport > Allenamento`.

`index.json`, `notes/` e `.nojekyll` vengono generati automaticamente per il
sito pubblicato e non vanno aggiunti o modificati nel repository.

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

Il nome del file `.txt` diventa il titolo mostrato nell'app. I file `.txt`
direttamente in `note/` rimangono note senza categoria.
