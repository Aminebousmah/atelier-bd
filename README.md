# Atelier BD — apprendre à dessiner

App web installable (PWA) pour apprendre à dessiner en vue de faire de la bande dessinée :
56 leçons en 8 semaines (trait, volumes, visages, corps, personnages, décors, narration, première planche),
une leçon par jour avec échauffement de révision, schéma, exercices chronométrés sur papier,
auto-évaluation en étoiles, série de jours et carnet de notes.

- `app/` : le site à publier (GitHub Pages). Fonctionne hors-ligne une fois ouvert.
- `app/app.js` : le contenu des leçons (tableau `U`) et toute la logique.
- `tools/icons.py` : dessine les icônes de l'app (`pip install pillow`).

La progression est stockée dans le navigateur (localStorage). Pour la passer d'un appareil à l'autre :
Carnet → Exporter, puis Importer le fichier sur l'autre appareil (les progressions sont fusionnées).

## Tester en local

```
python -m http.server 8080 --directory app
```
