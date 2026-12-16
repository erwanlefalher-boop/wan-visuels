# Rendu des carrousels v4

Le texte de chaque carrousel est dans `content.py` (une entrée par publication, slides typées).
Le gabarit visuel (fidèle à la série v3) est dans `template.py`.

```bash
python3 build.py /tmp/wan-html            # génère le HTML de chaque slide
node shoot.js /tmp/wan-html ../../posts   # rend les JPG 1080 × 1350 (Playwright)
```

Ajouter les noms de dossiers après `build.py` pour ne régénérer que certains carrousels.
Règle éditoriale : chaque chiffre vient d'une source de 2023 ou après, citée sur la slide « Sources » ;
les témoignages d'entraîneurs portent la mention « Témoignage · pas une étude ».
