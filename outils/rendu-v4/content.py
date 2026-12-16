# -*- coding: utf-8 -*-
"""Contenu des carrousels WAN v4 : 11 publications révisées + 10 nouvelles.
Règle : chaque chiffre vient d'une source datée de 2023 ou après, citée sur la slide « Sources ».
Les témoignages d'entraîneurs sont signalés comme tels (« Témoignage · pas une étude »)."""

END_CTA = "Coaching sur dossier : envoie-nous un message privé."

POSTS = [
# ───────────────────────────── RÉVISÉES ─────────────────────────────
{
 "dir": "v4-01-portrait", "status": "révisée", "from": "v2-02-portrait (+ 03-qui)",
 "label": "Portrait", "foot": "Portrait · lecture 1 min", "theme": "Marque",
 "changes": "Texte conservé. Mise au gabarit v4. Aucune donnée scientifique à ajouter : c'est une présentation.",
 "slides": [
  {"type": "cover", "kicker": "Terrain · Portrait", "title": "Derrière<br>WAN",
   "lede": "Erwan Le Falher. Coureur élite amateur, entraîneur de coureurs U19 et U23, formé en STAPS."},
  {"type": "list", "kicker": "Parcours", "title": "Courir, entraîner,<br>étudier", "items": [
    ("Coureur", "Compétition en élite amateur, en France et à l'étranger. L'effort, vu de l'intérieur."),
    ("Entraîneur", "Suivi de coureurs U19 et U23 : planification, analyse des données, retours de course."),
    ("Formation", "Licence STAPS Management du sport (Rennes 2). VAE en cours vers la Licence 3 Entraînement sportif.")]},
  {"type": "text", "kicker": "La méthode", "title": "Pas de méthode<br>unique", "paras": [
    "Chaque plan part des capacités, du niveau d'entraînement et de la disponibilité de l'athlète.",
    "La base : la littérature scientifique récente et l'expérience des meilleurs entraîneurs, toujours citées.",
    "Une répartition pensée pour 20 h par semaine ne se transpose pas à 6 h."]},
  {"type": "list", "kicker": "Les outils", "title": "Mesurer, planifier,<br>ajuster", "items": [
    ("Mesurer", "Seuils, charge, récupération. Chaque zone part d'un test daté."),
    ("Planifier", "Un programme jour par jour, construit autour du travail, des études et de la vie de l'athlète."),
    ("Ajuster", "Les données de la semaine décident de la suivante.")]},
  {"type": "end", "line": "Coaching scientifique en cyclisme, pour les coureurs qui veulent comprendre ce qu'ils font.", "cta": END_CTA},
 ]},
{
 "dir": "v4-02-methode", "status": "révisée", "from": "v2-07-methode + 05-coulisses",
 "label": "Méthode WAN", "foot": "Méthode · lecture 2 min", "theme": "Marque",
 "changes": "Fusion de « Comment on travaille » et « Comment je construis ton plan » (doublon). Ajout d'une slide de preuve : l'enquête 2025 auprès de 78 entraîneurs de classe mondiale (Sandbakk et al., IJSPP).",
 "slides": [
  {"type": "cover", "kicker": "Outil WAN · Méthode", "title": "Comment on<br>travaille",
   "lede": "Du premier message à la séance du jour : les étapes d'un suivi WAN, et pourquoi on travaille comme ça."},
  {"type": "stat", "kicker": "Ce que disent les meilleurs", "title": "Ce qui a changé<br>au haut niveau",
   "big": "78 entraîneurs", "bigtxt": "de classe mondiale, 14 sports d'endurance, 18 pays, interrogés sur 10 à 15 ans d'évolution (Sandbakk et al., IJSPP, 2025).",
   "paras": ["Leur réponse : un entraînement plus individualisé, une charge mieux dosée, plus d'attention au sommeil, au stress et aux glucides."]},
  {"type": "list", "kicker": "Avant la première séance", "title": "Connaître<br>l'athlète", "items": [
    ("Le dossier", "Historique, matériel, disponibilités, objectifs. La santé reste confidentielle."),
    ("L'appel", "Un échange avant de valider l'accès : objectif, contraintes, historique."),
    ("Les références", "Seuils et zones établis sur test, avec une date d'effet.")]},
  {"type": "list", "kicker": "Au quotidien", "title": "S'entraîner,<br>ajuster", "items": [
    ("Le programme", "Séances jour par jour dans l'appli : blocs, cibles en watts, consignes."),
    ("Le retour", "Après la sortie : prévu contre réalisé, ressenti (RPE), commentaire."),
    ("L'ajustement", "Charge, forme et récupération décident de la suite.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Sandbakk Ø. et al. Perspectives of World-Class Endurance Coaches on the Evolution of Athlete Training and Performance. Int. J. Sports Physiol. Perform. 2025;21(1):98–105."]},
  {"type": "end", "line": "Chaque athlète est validé après échange.", "cta": END_CTA},
 ]},
{
 "dir": "v4-03-zone2", "status": "révisée", "from": "v3-05-z2-consensus (remplace v2-01-z2 et 01-z2)",
 "label": "Science #01", "foot": "Vulgarisation · lecture 2 min", "theme": "Intensité",
 "changes": "Contenu v3 conservé (sources 2025 déjà conformes). Mise au gabarit v4.",
 "slides": [
  {"type": "cover", "kicker": "Intensité · Consensus 2025", "title": "Zone 2 :<br>14 experts,<br>une définition",
   "lede": "En 2025, des scientifiques du sport et des entraîneurs se sont accordés sur ce que « zone 2 » devrait désigner. Et une étude sur 50 cyclistes montre pourquoi les repères génériques posent problème."},
  {"type": "stat", "kicker": "Le consensus", "title": "Juste sous<br>le 1er seuil", "big": "14 experts",
   "bigtxt": "scientifiques du sport et entraîneurs de 8 pays. Ils placent la zone 2 immédiatement sous le premier seuil lactique ou ventilatoire (LT1/VT1) (Sitko et al., IJSPP, 2025).",
   "paras": ["Repères indicatifs du panel : lactate de 1 à 2 mmol/L au plus, FC d'environ 70 à 80 % de la FCmax, puissance d'environ 75 à 80 % de la puissance critique."]},
  {"type": "list", "kicker": "Les séances", "title": "Trois façons<br>d'y être", "items": [
    ("Continue", "Sorties longues, idéalement plus de 2 heures."),
    ("Variable", "Longs blocs en zone 2 avec de courtes plages en zone 1, dans un rapport préféré de 5 pour 1."),
    ("Par intervalles", "Zone 2 en récupération active entre des efforts en zones 4–5, à raison de 1 pour 1, séance de 2 heures au plus.")]},
  {"type": "stat", "kicker": "Le piège", "title": "Même repère,<br>puissances éloignées", "big": "50 cyclistes",
   "bigtxt": "30 hommes et 20 femmes, testés en laboratoire. Selon le repère (% de FCmax ou seuil lactique fixe), la puissance correspondante varie de 23 à 29 % d'un coureur à l'autre (Meixner et al., Transl. Sports Med., 2025).",
   "paras": ["Les auteurs recommandent des repères individuels, comme le seuil ventilatoire 1, plutôt que des pourcentages fixes."]},
  {"type": "text", "kicker": "Les limites", "title": "Attendu,<br>pas prouvé", "paras": [
    "Les experts l'écrivent eux-mêmes : les preuves manquent encore sur les effets propres de la zone 2.",
    "Les adaptations attendues (capillarisation, enzymes mitochondriales, efficacité) pourraient ne pas être propres à cette zone.",
    "Les seuils lactiques et ventilatoires ne sont pas interchangeables."]},
  {"type": "list", "kicker": "En pratique", "title": "Ce que ça change<br>pour toi", "items": [
    ("Un seuil mesuré", "LT1 ou VT1 par test, pas un pourcentage de FC générique."),
    ("Une méthode nommée", "Lactate ou ventilatoire : on précise laquelle, les deux ne donnent pas la même valeur."),
    ("Du temps", "Le panel vise des sorties longues. Une zone 2 de 30 minutes n'a pas la même valeur.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Sitko S., Viribay A., Artetxe X., Bonnevie-Svendsen M., Galán-Rioja M.Á., et al. What Is « Zone 2 Training »? Experts' Viewpoint on Definition, Training Methods, and Expected Adaptations. Int. J. Sports Physiol. Perform. 2025;20(11):1614–1617. doi:10.1123/ijspp.2024-0303",
    "Meixner B., Filipas L., Holmberg H.-C., Sperlich B. Zone 2 Intensity: A Critical Comparison of Individual Variability in Different Submaximal Exercise Intensity Boundaries. Transl. Sports Med. 2025;2025:2008291. doi:10.1155/tsm2/2008291"]},
  {"type": "end", "line": "Chez WAN, la zone 2 de chaque athlète part d'un seuil mesuré, avec la méthode indiquée.", "cta": END_CTA},
 ]},
{
 "dir": "v4-04-polarise", "status": "révisée", "from": "v3-03-polarise (remplace v2-03, 11-polarise, 02-8020)",
 "label": "Science #02", "foot": "Vulgarisation · lecture 2 min", "theme": "Intensité",
 "changes": "Contenu v3 conservé (sources 2024 et 2026). Mise au gabarit v4, schéma en barres simplifié.",
 "slides": [
  {"type": "cover", "kicker": "Répartition des intensités", "title": "Polarisé,<br>pyramidal,<br>seuil ?",
   "lede": "Trois façons de répartir l'intensité. Une méta-analyse de 17 études a comparé le polarisé aux autres. Une étude de 2026 a regardé ce que font les pros."},
  {"type": "list", "kicker": "Schéma", "title": "Trois<br>répartitions", "items": [
    ("Pyramidal", "Beaucoup de Z1, moins de Z2, encore moins de Z3."),
    ("Polarisé", "Beaucoup de Z1, très peu de Z2, une part plus marquée de Z3."),
    ("Seuil", "Une part importante de Z2, autour du seuil.")],
   "note": "Modèle 3 zones : Z1 sous LT1, Z2 entre LT1 et LT2, Z3 au-dessus de LT2. Les proportions réelles varient selon les athlètes et les périodes."},
  {"type": "stat", "kicker": "L'étude", "title": "Ce qu'on<br>a comparé", "big": "17 études",
   "bigtxt": "437 athlètes d'endurance. Le polarisé comparé aux autres répartitions d'intensité, en méta-analyse (Silva Oliveira et al., Sports Medicine, 2024)."},
  {"type": "text", "kicker": "Les résultats", "title": "Un avantage,<br>un seul", "paras": [
    "Le polarisé fait mieux sur la VO2peak.",
    "Sur les autres indicateurs de performance étudiés, aucune supériorité démontrée.",
    "L'avantage apparaît surtout sur des interventions de moins de 12 semaines."]},
  {"type": "stat", "kicker": "Chez les pros", "title": "Les pros sont<br>pyramidaux", "big": "16 coureurs",
   "bigtxt": "d'une équipe WorldTour, suivis les 10 semaines avant la première course : tous pyramidaux d'après la puissance, aucune répartition polarisée (Mateo-March et al., Biology of Sport, 2026).",
   "paras": ["Hommes, d'après la puissance : environ 70 % à basse intensité, 25 % à intensité modérée, 4 % à haute intensité."]},
  {"type": "list", "kicker": "En pratique", "title": "Ce qu'on<br>en retient", "items": [
    ("Pas de modèle universel", "Le polarisé n'est pas supérieur sur la performance au-delà de la VO2peak."),
    ("Observer n'est pas comparer", "Ce que font les pros décrit leur pratique. Cela ne prouve pas quel modèle fonctionne le mieux."),
    ("Ton temps compte", "À 6–10 h par semaine, la place de chaque zone se raisonne autrement qu'à 20 h.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Silva Oliveira P., Boppre G., Fonseca H. Comparison of Polarized Versus Other Types of Endurance Training Intensity Distribution on Athletes' Endurance Performance: A Systematic Review with Meta-analysis. Sports Med. 2024;54(8):2071–2095. doi:10.1007/s40279-024-02034-z",
    "Mateo-March M., Barranco-Gil D., Muriel X., Pallarés J.G., Valenzuela P.L. Training characteristics of male and female World Tour professional road cyclists before the competitive phase. Biol. Sport 2026;43:933–940. doi:10.5114/biolsport.2026.156234"]},
  {"type": "end", "line": "Chez WAN, la répartition des intensités se décide avec ton volume réel et ta période de saison.", "cta": END_CTA},
 ]},
{
 "dir": "v4-05-seuil", "status": "révisée", "from": "v3-04-seance (remplace v2-04 et 04-seance)",
 "label": "Séance #01", "foot": "Séance · 80 min", "theme": "Séances",
 "changes": "Contenu v3 conservé (méta-analyse PeerJ 2026). Mise au gabarit v4.",
 "slides": [
  {"type": "cover", "kicker": "Séance type · Seuil", "title": "3 × 10 min<br>au seuil",
   "lede": "Un classique pour travailler la puissance soutenable. Simple à écrire, exigeant à bien exécuter."},
  {"type": "list", "kicker": "Profil", "title": "80 minutes,<br>30 au seuil", "items": [
    ("Échauffement · 15 min", "Progressif, jusqu'à environ 75 % de la FTP."),
    ("3 × 10 min · 95–100 % FTP", "Récupération 5 min à 50 % entre les blocs."),
    ("Retour au calme · 20 min", "Facile, cadence libre.")]},
  {"type": "list", "kicker": "Exécution", "title": "Trois points<br>de contrôle", "items": [
    ("La cible", "95–100 % de la FTP : le haut de la Z4 Coggan (91–105 %)."),
    ("La régularité", "Puissance stable sur tout le bloc. Pas de départ au-dessus de la cible."),
    ("Le 3e bloc", "Il doit ressembler au 1er. Si la puissance s'effondre, la cible était trop haute.")]},
  {"type": "text", "kicker": "Pour qui ?", "title": "Une séance,<br>une référence", "paras": [
    "Pour un coureur qui a déjà une base d'endurance.",
    "Elle repose sur une FTP récente et fiable. Avec une référence vieille de plusieurs mois, elle devient trop facile ou impossible à tenir."]},
  {"type": "stat", "kicker": "Ce que dit la recherche", "title": "Au seuil,<br>ou au-dessus ?", "big": "+7 % / +12 %",
   "bigtxt": "Méta-analyse 2026 sur les adaptations du seuil anaérobie : environ +7 % avec un entraînement au seuil, environ +12 % au-dessus, environ +3 % en dessous (Peric et al., PeerJ, 2026).",
   "paras": ["Résultats très hétérogènes, sur des études d'entraînement en général, pas seulement des cyclistes. Une tendance, pas une prescription."]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Peric R., Nikolovski Z., Vrdoljak D., Ivisic A.K., Chavez-Guevara I.A., Vriese J., Ferri Marini C. Moderators of metabolic threshold adaptations: a systematic review and meta-analysis. PeerJ 2026;14:e21806. doi:10.7717/peerj.21806",
    "§Convention de zones (définition, pas une étude)",
    "Allen H., Coggan A. Training and Racing with a Power Meter. VeloPress."]},
  {"type": "end", "line": "Les séances WAN sont calibrées sur les références datées de chaque athlète.", "cta": END_CTA},
 ]},
{
 "dir": "v4-06-vfc-forme", "status": "révisée", "from": "v2-05-vfc + 07-recup",
 "label": "Science #03", "foot": "Vulgarisation · lecture 2 min", "theme": "Récupération",
 "changes": "Sources 2019-2020 (Javaloyes) remplacées par deux études 2023 et 2025 : Alfonso et al., Sci Rep 2025 (VFC seule contre VFC + bien-être + FC de repos) et Kaufmann et al., Sports Med Open 2023 (seuils VFC). Fusion avec le post « Score WAN » (07-recup) qui disait la même chose.",
 "slides": [
  {"type": "cover", "kicker": "Récupération · VFC", "title": "Ta VFC du matin<br>ne suffit pas",
   "lede": "S'entraîner selon sa variabilité cardiaque, oui. Mais une étude de 2025 sur des cyclistes montre que le chiffre seul ne fait pas le travail."},
  {"type": "text", "kicker": "Le principe", "title": "Le matin<br>décide", "paras": [
    "Chaque matin, la mesure est comparée à la référence de l'athlète.",
    "Dans la norme : la séance intense est maintenue. En dessous : elle est allégée ou remplacée.",
    "Le plan n'est plus figé à l'avance : il suit la réponse du corps."]},
  {"type": "stat", "kicker": "L'étude · 2025", "title": "Trois façons<br>de décider", "big": "28 cyclistes",
   "bigtxt": "expérimentés, 40 jours, trois groupes : VFC seule, VFC + questionnaire de bien-être, VFC + bien-être + FC de repos (Alfonso et al., Scientific Reports, 2025).",
   "paras": ["VFC seule : pas de progrès significatif. Les trois indicateurs combinés : les plus gros gains, de 261 à 285 W sur 20 min (environ +9 %)."]},
  {"type": "text", "kicker": "À nuancer", "title": "Une piste,<br>pas une loi", "paras": [
    "119 inscrits, 28 jusqu'au bout. Uniquement des hommes, avec leurs propres montres et capteurs.",
    "Les auteurs demandent une réplication. Le message tient quand même : un seul chiffre ne résume pas ta forme."]},
  {"type": "stat", "kicker": "Et pour les zones ?", "title": "Bon en moyenne,<br>flou pour toi", "big": "27 études",
   "bigtxt": "461 participants. Les seuils calculés par la VFC collent en moyenne aux seuils ventilatoires (r = 0,84), mais l'écart individuel peut dépasser 10 battements (Kaufmann et al., Sports Med Open, 2023).",
   "paras": ["La VFC suit une tendance. Elle ne remplace pas un test pour fixer tes zones."]},
  {"type": "list", "kicker": "Chez WAN", "title": "Le score de<br>forme", "items": [
    ("Plusieurs signaux", "Questionnaire du matin + VFC + FC de repos + sommeil, pas un chiffre isolé."),
    ("Ta référence", "Chaque mesure est comparée à tes valeurs habituelles, sur 7 jours, pas à une moyenne."),
    ("Sans capteur", "Le questionnaire seul suffit pour démarrer.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Alfonso C., Clarke D.C., Capdevila L. Individual training prescribed by heart rate variability, heart rate and well-being scores in experienced cyclists. Sci. Rep. 2025;15:34023. doi:10.1038/s41598-025-13540-z",
    "Kaufmann S., Gronwald T., Herold F., Hoos O. Heart Rate Variability-Derived Thresholds for Exercise Intensity Prescription in Endurance Sports: A Systematic Review. Sports Med. Open 2023;9:59. doi:10.1186/s40798-023-00607-2"]},
  {"type": "end", "line": "Ta forme du matin peut décider de ta séance du jour. À condition de la lire en entier.", "cta": END_CTA},
 ]},
{
 "dir": "v4-07-pogacar", "status": "révisée", "from": "v2-06-pogacar (remplace 09-pogacar)",
 "label": "Données pro", "foot": "Données pro · lecture 2 min", "theme": "Données pro",
 "changes": "Contenu v2 conservé (estimations 2025). Ajout d'un témoignage vérifié de son entraîneur Javier Sola (Cyclingnews, déc. 2024) sur la musculation, signalé comme témoignage.",
 "slides": [
  {"type": "cover", "kicker": "Preuves · Données pro", "title": "442 W<br>pendant<br>40 min",
   "lede": "Pogačar ne publie pas sa puissance. Un chercheur l'a estimée sur six ascensions des Tours 2024 et 2025."},
  {"type": "bars", "kicker": "Estimations", "title": "Trois<br>repères", "bars": [
    ("Mont Ventoux · 2025", 421, "421 W", ""),
    ("Moyenne des 6 montées (± 15 W)", 442, "442 W", "hi"),
    ("Peyragudes · CLM 2025", 462, "462 W", "")],
   "note": "Valeurs estimées par un modèle mécanique, pas mesurées par un capteur."},
  {"type": "list", "kicker": "La méthode", "title": "Comment<br>on estime", "items": [
    ("Les entrées", "Temps d'ascension publics sur Strava, taille et poids annoncés (176 cm, 66 kg), poids du vélo estimé."),
    ("Le modèle", "Un modèle mécanique de la puissance en cyclisme, validé sur les données publiées d'un autre coureur."),
    ("Les hypothèses", "Pas de vent, pas d'abri. Surface frontale, rendement et densité de l'air estimés.")]},
  {"type": "stat", "kicker": "Ce que ça donne", "title": "Le moteur<br>en chiffres", "big": "6,4–7,0 W/kg",
   "bigtxt": "selon l'ascension. VO2max estimée autour de 80 mL/kg/min en moyenne sur une montée de 40 min, avec un pic à 90."},
  {"type": "quote", "kicker": "Témoignage · son entraîneur", "title": "",
   "quote": "La musculation, je pense que pour lui, ça a été la clé.",
   "who": "Javier Sola", "role": "Entraîneur de Tadej Pogačar (UAE Team Emirates). Cyclingnews, 11 décembre 2024. Traduit de l'anglais."},
  {"type": "text", "kicker": "Ce qu'on en retient", "title": "Un ordre<br>de grandeur", "paras": [
    "Une estimation bien construite donne un ordre de grandeur, pas une valeur exacte.",
    "Pour un athlète suivi, on travaille sur des mesures : capteur de puissance, tests datés, conditions connues."]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Berg O.K. Tour de Physiology: The Exceptional Power Outputs and VO2 of climbing in the Tour de France. Journal of Science and Cycling, 2025.",
    "BikeRadar, « 442 watts for 40 minutes », 24 novembre 2025.",
    "§Témoignage",
    "Cyclingnews, « I think that he can still improve a little bit », 11 décembre 2024 (propos de Javier Sola)."]},
  {"type": "end", "line": "Chez WAN, on part de tes mesures, pas d'estimations.", "cta": END_CTA},
 ]},
{
 "dir": "v4-08-muscu", "status": "révisée", "from": "v2-08-muscu (remplace 10-muscu)",
 "label": "Science #04", "foot": "Vulgarisation · lecture 2 min", "theme": "Force",
 "changes": "Slide « Les bons réglages » réécrite avec les chiffres de la revue de recommandations 2026 (de Pablos et al., SJMSS) : fréquence, charge, volume, délai avec le vélo. Auteurs de cette référence ajoutés (ils manquaient).",
 "slides": [
  {"type": "cover", "kicker": "Force · Endurance", "title": "Muscu lourde<br>et cyclisme",
   "lede": "Méta-analyse 2026 : 17 études, 262 cyclistes. Ce que la musculation lourde change, ce qu'on ne sait pas encore, et comment la doser."},
  {"type": "stat", "kicker": "L'étude", "title": "Ce qu'on<br>a analysé", "big": "17 études",
   "bigtxt": "262 cyclistes (dont 60 femmes), VO2max initiale moyenne d'environ 61 mL/kg/min. Programmes de 5 à 25 semaines, 1 à 3 séances par semaine (Llanos-Lagos et al., EJAP, 2026)."},
  {"type": "text", "kicker": "Le résultat", "title": "Ça peut<br>payer", "paras": [
    "La musculation lourde peut améliorer la performance en contre-la-montre et le temps jusqu'à l'épuisement.",
    "Aucun effet modérateur trouvé pour le sexe, le niveau, l'expérience en musculation, ni la durée ou la fréquence des programmes."]},
  {"type": "text", "kicker": "La limite", "title": "Certitude<br>faible", "paras": [
    "Le niveau de certitude des preuves est faible.",
    "Les auteurs ne peuvent pas en tirer de recommandation robuste sur la mise en œuvre optimale."]},
  {"type": "list", "kicker": "Les repères 2026", "title": "Comment<br>la doser", "items": [
    ("Fréquence", "2 séances par semaine en préparation, 1 en période de compétition pour garder les gains."),
    ("Charge", "60 à 85 % de 1RM, 3 à 5 exercices polyarticulaires du bas du corps, 2 à 4 séries chacun."),
    ("Délai avec le vélo", "Au moins 3 h entre la salle et une séance vélo le même jour, quand c'est possible.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Llanos-Lagos C., Ramirez-Campillo R., Sáez de Villarreal E. Heavy strength training effects on physiological determinants of endurance cyclist performance: a systematic review with meta-analysis. Eur. J. Appl. Physiol. 2026;126(1):193–222. doi:10.1007/s00421-025-05883-2",
    "de Pablos R., Sánchez-Redondo I.R., Alejo L.B., Pallarés J.G., Barranco-Gil D., Valenzuela P.L. Resistance Training for Cyclists: Scientific Evidence and Practical Recommendations. Scand. J. Med. Sci. Sports 2026;36:e70377. doi:10.1111/sms.70377"]},
  {"type": "end", "line": "Chez WAN, la musculation est dosée avec la saison et la charge d'entraînement.", "cta": END_CTA},
 ]},
{
 "dir": "v4-09-couple", "status": "révisée", "from": "v2-09-couple (remplace 12-couple)",
 "label": "Science #05", "foot": "Vulgarisation · lecture 2 min", "theme": "Force",
 "changes": "Contenu v2 conservé (essai randomisé 2026). Mise au gabarit v4.",
 "slides": [
  {"type": "cover", "kicker": "Force · Sur le vélo", "title": "Le couple,<br>à quelle<br>intensité ?",
   "lede": "Essai randomisé 2026 : 46 cyclistes bien entraînés, deux façons de travailler le couple sur le vélo."},
  {"type": "list", "kicker": "Le protocole · 10 semaines", "title": "Trois<br>groupes", "items": [
    ("Contrôle · 15", "Entraînement habituel, sans séance ajoutée."),
    ("Charge faible · 15", "+ 2 séances par semaine : intervalles de 4 min contre 35 % de la force dynamique maximale."),
    ("Charge élevée · 16", "+ 2 séances par semaine : coups de pédale à fond contre 70 % de la force dynamique maximale.")]},
  {"type": "text", "kicker": "Le résultat", "title": "La charge fait<br>la différence", "paras": [
    "Le groupe charge élevée progresse plus que le contrôle sur la puissance de pic et moyenne au Wingate, et sur la section du quadriceps.",
    "Selon les auteurs, ce travail semble améliorer plusieurs indicateurs de performance et la morphologie musculaire."]},
  {"type": "text", "kicker": "À nuancer", "title": "Une piste,<br>pas une loi", "paras": [
    "Sa supériorité face aux autres formes de travail de couple reste à confirmer sur des études plus larges.",
    "« Faire du couple » ne veut rien dire sans la force visée : 35 et 70 % de la force maximale, ce n'est pas la même séance."]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "de Pablos R., Valenzuela P.L., Martínez-Cava A., Alejo L.B., Revuelta C., Sánchez-Redondo I.R., Barranco-Gil D., Pallarés J.G. The Role of Pedaling Intensity During Torque Training in Cyclists: A Three-Arm Randomized Controlled Trial. Scand. J. Med. Sci. Sports 2026;36(5):e70294. doi:10.1111/sms.70294"]},
  {"type": "end", "line": "Chez WAN, chaque séance de force précise sa charge, pas seulement sa cadence.", "cta": END_CTA},
 ]},
{
 "dir": "v4-10-appli", "status": "révisée", "from": "06-appli-seance",
 "label": "Outil WAN", "foot": "Outil WAN · lecture 1 min", "theme": "Marque",
 "changes": "Passage du ton v1 (accroches manuscrites) au gabarit expert v4. Pas de donnée scientifique : c'est une présentation de l'outil.",
 "slides": [
  {"type": "cover", "kicker": "Outil WAN · L'appli", "title": "Ta séance<br>du jour, dans<br>ta poche",
   "lede": "Plus de PDF de 12 semaines à rouvrir. Le programme vit dans l'appli WAN et bouge avec toi."},
  {"type": "list", "kicker": "Avant la sortie", "title": "Ce que<br>tu vois", "items": [
    ("La séance en blocs", "Durées et cibles en watts, calculées sur tes références datées."),
    ("Les consignes", "Objectif de la séance, nutrition, points d'attention."),
    ("Ta semaine", "Ce qui vient ensuite, pour organiser ta vie autour.")]},
  {"type": "list", "kicker": "Après la sortie", "title": "La boucle<br>se ferme", "items": [
    ("Prévu / réalisé", "Ce qui était demandé, ce que tu as fait."),
    ("Ton ressenti", "Ton RPE, pour que la charge interne soit suivie, pas seulement les watts."),
    ("Ton commentaire", "Je le lis, je réponds, j'ajuste.")]},
  {"type": "text", "kicker": "Simple", "title": "Sur ton<br>téléphone", "paras": [
    "Une appli installable sur Android et Apple.",
    "Tes sorties arrivent depuis ton compteur."]},
  {"type": "end", "line": "Je valide chaque athlète. Dis-moi qui tu es.", "cta": "Écris APPLI en message privé."},
 ]},
{
 "dir": "v4-11-appel", "status": "révisée", "from": "08-appel",
 "label": "Outil WAN", "foot": "Outil WAN · lecture 1 min", "theme": "Marque",
 "changes": "Passage du ton v1 au gabarit expert v4. Pas de donnée scientifique : c'est une présentation de la démarche.",
 "slides": [
  {"type": "cover", "kicker": "Outil WAN · Premier contact", "title": "Je t'appelle<br>avant de<br>commencer",
   "lede": "Pas de formulaire qui te range dans une case. Un échange, avant d'écrire la moindre séance."},
  {"type": "list", "kicker": "On parle de", "title": "Trois<br>sujets", "items": [
    ("Ton objectif", "Ta course cible, ta date, ton envie."),
    ("Tes contraintes", "Travail, études, famille, disponibilités."),
    ("Ton histoire", "Tes années, tes blessures, tes autres sports.")]},
  {"type": "text", "kicker": "Pourquoi", "title": "D'abord<br>toi", "paras": [
    "Un appel évite des semaines de plan inadapté.",
    "Je veux comprendre ta vie avant de te donner des watts."]},
  {"type": "text", "kicker": "Et après", "title": "Ton accès,<br>ton programme", "paras": [
    "Je valide ton accès.",
    "Je construis ton programme jour par jour, à partir de tests datés."]},
  {"type": "end", "line": "Dis-moi quand tu es dispo, je te rappelle.", "cta": "Écris APPEL en message privé."},
 ]},
# ───────────────────────────── NOUVELLES ─────────────────────────────
{
 "dir": "v4-12-durabilite", "status": "nouvelle", "label": "Science #06", "foot": "Vulgarisation · lecture 2 min", "theme": "Physiologie",
 "slides": [
  {"type": "cover", "kicker": "Physiologie · Durabilité", "title": "Ta puissance<br>après 3 h<br>de course",
   "lede": "Les courses se jouent quand tout le monde est fatigué. La science a un nom pour ça : la durabilité. Et ce qui l'use le plus, c'est l'intensité."},
  {"type": "stat", "kicker": "La revue · 2025", "title": "L'intensité<br>use plus", "big": "21 études",
   "bigtxt": "585 cyclistes, du junior au WorldTour (Sánchez-Jiménez et al., EJAP, 2025).",
   "paras": ["Au-dessus de la puissance critique : 10 à 20 % de puissance perdue après 2,5 à 15 kJ/kg de travail. En dessous : souvent moins de 5 %, même avec bien plus de travail."]},
  {"type": "bars", "kicker": "Chez les U23 · 2026", "title": "Frais contre<br>fatigué", "bars": [
    ("Sprint 5 s · frais", 16.0, "16,0 W/kg", "lo"),
    ("Sprint 5 s · après 60 kJ/kg", 7.4, "≈ 7,4 W/kg (−54 %)", "hi"),
    ("20 min · frais", 5.5, "5,5 W/kg", "lo"),
    ("20 min · après 6 kJ/kg au-dessus de CP", 4.75, "≈ 4,8 W/kg (−14 %)", "hi")],
   "note": "90 U23 élite, données de courses 2025 (Mateo-March et al., SJMSS, 2026). Valeurs fatiguées calculées à partir des baisses publiées."},
  {"type": "quote", "kicker": "Témoignage · haut niveau",
   "quote": "Tadej perd normalement moins de 1 % de sa performance à frais, après 4 500 kilojoules de travail.",
   "who": "Jeroen Swart", "role": "Responsable de la performance, UAE Team Emirates. Interview Cyclingnews, rapportée par CyclingUpToDate, juillet 2026. Traduit de l'anglais."},
  {"type": "text", "kicker": "À nuancer", "title": "Un test frais<br>ne dit pas tout", "paras": [
    "Les études mesurent surtout des hommes, sur route. Les seuils de fatigue varient beaucoup d'un coureur à l'autre.",
    "Les kilojoules totaux ne suffisent pas : il faut savoir combien ont été produits au-dessus de la puissance critique."]},
  {"type": "list", "kicker": "En pratique", "title": "Ce qu'on<br>en fait", "items": [
    ("Tester fatigué", "Un effort de 5 ou 20 min en fin de sortie longue, comparé à ta valeur fraîche."),
    ("Compter l'intense", "Suivre les kJ/kg au-dessus de la puissance critique, pas seulement les kJ totaux."),
    ("S'entraîner tard", "Placer certains efforts clés après 2 ou 3 h de selle, quand le niveau le permet.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Sánchez-Jiménez J.L., Salas-Montoro J.A., Mateo-March M., Priego-Quesada J.I., Zabala M., Pérez-Díaz J.J. Is intensity the most important factor in determining the amount of prior work accumulated that affects cyclists' acute durability? A systematic review. Eur. J. Appl. Physiol. 2025;126(1):163–179. doi:10.1007/s00421-025-05885-0",
    "Mateo-March M., Sánchez-Jiménez J.L., Zabala M., Moya-Ramón M., Javaloyes A. The record power profile of male under-23 cyclists: normative values and fatigue effects. Scand. J. Med. Sci. Sports 2026;36(4):e70278. doi:10.1111/sms.70278",
    "§Témoignage",
    "Jeroen Swart, interview Cyclingnews, reprise par CyclingUpToDate le 3 juillet 2026."]},
  {"type": "end", "line": "Chez WAN, ta puissance se mesure aussi en fin de sortie, pas seulement à frais.", "cta": END_CTA},
 ]},
{
 "dir": "v4-13-glucides", "status": "nouvelle", "label": "Nutrition #01", "foot": "Nutrition · lecture 2 min", "theme": "Nutrition",
 "slides": [
  {"type": "cover", "kicker": "Nutrition · Pendant l'effort", "title": "90 g/h,<br>120 g/h :<br>où en est-on ?",
   "lede": "Les pros parlent de 120 g de glucides par heure. Une revue de 2026 propose de relever les repères officiels. Voici ce qui est solide, et ce qui ne l'est pas encore."},
  {"type": "stat", "kicker": "La revue · 2026", "title": "Relever<br>le plafond", "big": "90 → 120 g/h",
   "bigtxt": "Les repères de 2016 plafonnent à 90 g/h pour les efforts de plus de 2 h 30. Sept chercheurs proposent de monter à 120 g/h, au moins chez les athlètes entraînés (Morton et al., J. Nutr., 2026).",
   "paras": ["Raison : à ces apports, le corps oxyde davantage de glucides ingérés."]},
  {"type": "text", "kicker": "Les limites", "title": "Au-delà,<br>pas de preuve", "paras": [
    "Les 120 à 200 g/h rapportés sur le terrain ne sont pas encore soutenus par la recherche.",
    "Les auteurs demandent des études sur les femmes, et dans des conditions plus proches de la course."]},
  {"type": "stat", "kicker": "L'essai · 2024", "title": "Manger protège<br>ta fin de sortie", "big": "−3 % / −6 %",
   "bigtxt": "12 cyclistes et triathlètes, 2 h 30 de selle. La puissance au 1er seuil baisse de 3 % avec glucides, de 6 % sans (Dudley-Rode et al., EJAP, 2024).",
   "paras": ["Sur le test de 5 min, l'écart entre les deux conditions n'est pas significatif."]},
  {"type": "quote", "kicker": "Témoignage · haut niveau",
   "quote": "Chez Pogačar, l'apport visé en course tourne autour de 110 à 120 g de glucides par heure.",
   "who": "Jeroen Swart", "role": "Responsable de la performance, UAE Team Emirates. Propos rapportés par Cyclingnews, 11 décembre 2024, dans l'article consacré à la préparation de Pogačar. Paraphrase."},
  {"type": "list", "kicker": "En pratique", "title": "Ce qu'on<br>en fait", "items": [
    ("Selon la durée", "Moins d'apport sur une sortie courte, plus sur les longues et en course."),
    ("Monter par paliers", "On entraîne l'intestin en sortie longue avant de viser 90 g/h ou plus en course."),
    ("Mélanger", "Au-delà de 60 g/h, mélange glucose et fructose, comme le prévoient les repères depuis 2016.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Morton J.P., Fell J.M., Gonzalez J.T., Hearris M.A., Podlogar T., Pugh J.N., Wallis G.A. From Metabolism to Medals: Contemporary Perspectives and Revisiting Carbohydrate Guidelines for Fueling Endurance Athletes During Exercise. J. Nutr. 2026:101442. doi:10.1016/j.tjnut.2026.101442",
    "Dudley-Rode H., Zinn C., Plews D.J., Charoensap T., Maunder E. Carbohydrate Ingestion During Prolonged Exercise Blunts the Reduction in Power Output at the Moderate-to-Heavy Intensity Transition. Eur. J. Appl. Physiol. 2024;125(5):1349–1359. doi:10.1007/s00421-024-05687-w",
    "§Témoignage",
    "Cyclingnews, « I think that he can still improve a little bit », 11 décembre 2024 (article où s'expriment Javier Sola et Jeroen Swart ; ici, propos de J. Swart)."]},
  {"type": "end", "line": "Chez WAN, le plan de ravitaillement s'entraîne comme une séance.", "cta": END_CTA},
 ]},
{
 "dir": "v4-14-chaleur", "status": "nouvelle", "label": "Science #07", "foot": "Vulgarisation · lecture 2 min", "theme": "Environnement",
 "slides": [
  {"type": "cover", "kicker": "Environnement · Chaleur", "title": "Le bain chaud,<br>nouvel outil<br>d'endurance ?",
   "lede": "Une étude publiée fin 2025 dans le Journal of Physiology : cinq semaines de bains chauds après l'entraînement ont fait monter la VO2max."},
  {"type": "list", "kicker": "Le protocole", "title": "5 semaines,<br>5 bains", "items": [
    ("Qui", "10 coureurs d'endurance bien entraînés (9 hommes), VO2max d'environ 64,5 mL/kg/min."),
    ("Quoi", "Bain à 40 °C ou plus, 45 min, 5 fois par semaine, en plus de l'entraînement habituel."),
    ("Comparé à", "Une période contrôle de même durée, chez les mêmes coureurs.")]},
  {"type": "stat", "kicker": "Le résultat", "title": "Plus de sang,<br>plus d'oxygène", "big": "+2,7",
   "bigtxt": "mL/kg/min de VO2max par rapport au contrôle (Jenkins et al., J. Physiol., 2025).",
   "paras": ["Masse d'hémoglobine +33 g, volume sanguin +284 mL, cœur qui se remplit mieux (+10 mL). L'hémoglobine explique le mieux le gain."]},
  {"type": "text", "kicker": "À nuancer", "title": "10 coureurs,<br>pas des cyclistes", "paras": [
    "Petit effectif, coureurs à pied : l'effet chez le cycliste reste à confirmer.",
    "La chaleur est un stress. Elle peut peser sur le sommeil et la récupération pendant un bloc chargé."]},
  {"type": "stat", "kicker": "Ce que font les meilleurs", "title": "Un levier<br>assumé", "big": "78 entraîneurs",
   "bigtxt": "de classe mondiale citent l'usage plus stratégique de la chaleur et de l'altitude parmi les grands changements récents (Sandbakk et al., IJSPP, 2025)."},
  {"type": "list", "kicker": "En pratique", "title": "Si tu veux<br>essayer", "items": [
    ("Progressif", "Commencer court, jamais seul, avec de l'eau à portée."),
    ("Au bon moment", "Pas pendant un bloc où le sommeil est déjà fragile."),
    ("Avec un avis médical", "En cas de problème cardiaque ou de tension, on ne commence pas sans.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Jenkins E.J., Killick J.A., Zerilli O., Douglas A.J.M., Corr L., Hughes M.G., Tremblay J.C., Stembridge M. Long-term passive heat acclimation enhances maximal oxygen consumption via haematological and cardiac adaptation in endurance runners. J. Physiol. 2025. doi:10.1113/JP289874",
    "Sandbakk Ø. et al. Perspectives of World-Class Endurance Coaches on the Evolution of Athlete Training and Performance. Int. J. Sports Physiol. Perform. 2025;21(1):98–105."]},
  {"type": "end", "line": "Chez WAN, la chaleur est un outil ciblé, placé dans la saison.", "cta": END_CTA},
 ]},
{
 "dir": "v4-15-sommeil", "status": "nouvelle", "label": "Science #08", "foot": "Vulgarisation · lecture 2 min", "theme": "Récupération",
 "slides": [
  {"type": "cover", "kicker": "Récupération · Sommeil", "title": "Dormir plus,<br>rouler mieux ?",
   "lede": "Une revue de 2023 a rassemblé 25 études sur le sommeil des athlètes. Allonger ses nuits et faire la sieste : ce qui marche, et combien."},
  {"type": "stat", "kicker": "La revue · 2023", "title": "Allonger<br>la nuit", "big": "+46 à 113 min",
   "bigtxt": "de sommeil par nuit chez des athlètes qui dorment environ 7 h : c'est la fourchette que les auteurs proposent comme repère (Cunha et al., Sports Med Open, 2023).",
   "paras": ["Les 4 études d'extension du sommeil montrent toutes un gain de performance."]},
  {"type": "stat", "kicker": "La sieste", "title": "Un outil<br>de rattrapage", "big": "20 à 90 min",
   "bigtxt": "C'est la durée des siestes étudiées. Après une nuit écourtée, 20 à 30 min ont suffi à restaurer une partie de la performance.",
   "paras": ["Résultats variables : certaines études ne trouvent aucun effet."]},
  {"type": "quote", "kicker": "Témoignage · haut niveau",
   "quote": "Quand je vois qu'un coureur dort moins, je lui demande toujours : tu penses que c'est suffisant ?",
   "who": "Aritz Arberas Pampin", "role": "Entraîneur chez Lidl-Trek. Cyclingnews, 10 avril 2025. Il y recommande 7 à 8 h par nuit. Traduit de l'anglais."},
  {"type": "text", "kicker": "À nuancer", "title": "Peu d'études<br>solides", "paras": [
    "Les auteurs le disent : peu d'études de haute qualité, souvent sur des sports collectifs.",
    "Le principe est solide. Les chiffres précis restent des repères."]},
  {"type": "list", "kicker": "En pratique", "title": "Ce qu'on<br>en fait", "items": [
    ("Avant un bloc", "Viser 45 à 60 min de plus par nuit, plutôt que 10 h d'un coup."),
    ("Après une nuit courte", "Une sieste de 20 à 30 min en début d'après-midi."),
    ("Suivre", "Le sommeil entre dans le score de forme du matin.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Cunha L.A., Costa J.A., Marques E.A., Brito J., Lastella M., Figueiredo P. The Impact of Sleep Interventions on Athletic Performance: A Systematic Review. Sports Med. Open 2023;9:58. doi:10.1186/s40798-023-00599-z",
    "§Témoignage",
    "Cole E. What does a pro cyclist's training plan look like? Cyclingnews, 10 avril 2025."]},
  {"type": "end", "line": "Chez WAN, le sommeil fait partie du plan, pas du hasard.", "cta": END_CTA},
 ]},
{
 "dir": "v4-16-reds", "status": "nouvelle", "label": "Santé #01", "foot": "Santé · lecture 2 min", "theme": "Santé",
 "slides": [
  {"type": "cover", "kicker": "Santé · Énergie", "title": "Manger trop peu<br>coûte cher",
   "lede": "En 2023, le Comité international olympique a mis à jour son consensus sur le REDs, le déficit énergétique relatif dans le sport. Les cyclistes sont concernés, hommes compris."},
  {"type": "text", "kicker": "La définition", "title": "Un écart<br>qui dure", "paras": [
    "Le REDs vient d'un écart prolongé entre l'énergie mangée et l'énergie dépensée à l'entraînement.",
    "Il touche plusieurs systèmes du corps : os, hormones, immunité, santé mentale. Et la performance."]},
  {"type": "stat", "kicker": "Qui est touché", "title": "Pas seulement<br>les femmes", "big": "15 à 80 %",
   "bigtxt": "des athlètes élite, selon le sport : c'est la fourchette de fréquence avancée par le CIO.",
   "paras": ["« Le REDs est fréquent chez les athlètes hommes et femmes, dans de nombreux sports. » Margo Mountjoy, autrice principale du consensus."]},
  {"type": "list", "kicker": "Les points clés 2023", "title": "Ce qui<br>est nouveau", "items": [
    ("Les glucides", "Un apport trop faible en glucides fait partie du problème, pas seulement les calories."),
    ("Le surentraînement", "Les deux se ressemblent et se chevauchent : la fatigue n'est pas toujours un excès d'entraînement."),
    ("Souvent invisible", "Ni l'athlète, ni l'entraîneur, ni le staff ne le repèrent facilement.")]},
  {"type": "text", "kicker": "Pour un cycliste", "title": "Le poids<br>ne dit pas tout", "paras": [
    "On peut manquer d'énergie sans perdre de poids. Les signes passent avant par la forme, l'humeur, les blessures et la santé osseuse.",
    "Une perte de poids se prépare avec un professionnel de santé, pas pendant un bloc chargé."]},
  {"type": "list", "kicker": "Les signaux", "title": "Quand<br>en parler", "items": [
    ("La forme stagne", "Malgré l'entraînement, ou des maladies à répétition."),
    ("Le corps alerte", "Fractures de fatigue, troubles du cycle, baisse de libido."),
    ("La tête aussi", "Irritabilité, obsession du poids ou de la nourriture.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Mountjoy M., Ackerman K.E., Bailey D.M., et al. 2023 International Olympic Committee's (IOC) consensus statement on Relative Energy Deficiency in Sport (REDs). Br. J. Sports Med. 2023;57(17):1073–1097. doi:10.1136/bjsports-2023-106994",
    "Comité international olympique, « IOC publishes new Consensus Statement on REDs », 28 septembre 2023."]},
  {"type": "end", "line": "Chez WAN, l'alimentation suit la charge. Le doute se règle avec un professionnel de santé.", "cta": END_CTA},
 ]},
{
 "dir": "v4-17-cafeine", "status": "nouvelle", "label": "Nutrition #02", "foot": "Nutrition · lecture 2 min", "theme": "Nutrition",
 "slides": [
  {"type": "cover", "kicker": "Nutrition · Caféine", "title": "Caféine :<br>quelle dose<br>pour rouler ?",
   "lede": "Deux méta-analyses récentes, en 2024 et en 2026, sur la caféine en cyclisme. Elles confirment l'effet. Elles ne disent pas la même chose sur la dose."},
  {"type": "stat", "kicker": "Méta-analyse · 2024", "title": "La dose<br>modérée gagne", "big": "4–6 mg/kg",
   "bigtxt": "15 études en contre-la-montre. À dose modérée, temps et puissance s'améliorent nettement. À 1–3 mg/kg, l'effet n'est pas significatif (Chen et al., JISSN, 2024)."},
  {"type": "stat", "kicker": "Méta-analyse · 2026", "title": "Même à petite<br>dose", "big": "17 / 17",
   "bigtxt": "études de contre-la-montre montrent une amélioration avec la caféine. 20 essais, 226 participants (Wu et al., Front. Nutr., 2026).",
   "paras": ["Ici, l'effet apparaît aussi à 3 mg/kg ou moins. Pas d'effet significatif sur la fréquence cardiaque ni sur l'effort perçu."]},
  {"type": "text", "kicker": "À nuancer", "title": "Presque<br>que des hommes", "paras": [
    "91,6 % des participants de la méta-analyse 2026 sont des hommes. Aucune étude seulement sur des femmes.",
    "La caféine a un coût : le sommeil. Une dose tardive peut gâcher la nuit qui suit."]},
  {"type": "list", "kicker": "En pratique", "title": "Ce qu'on<br>en fait", "items": [
    ("Tester d'abord", "À l'entraînement, jamais pour la première fois en course."),
    ("Commencer bas", "Les petites doses semblent déjà efficaces : on monte seulement si besoin."),
    ("Protéger la nuit", "Éviter la caféine en fin de journée, sauf course tardive.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Chen B., Ding L., Qin Q., Lei T.H., Girard O., Cao Y. Effect of caffeine ingestion on time trial performance in cyclists: a systematic review and meta-analysis. J. Int. Soc. Sports Nutr. 2024;21(1).",
    "Wu J., Xu K., Yin M., Ding X., Wang T., Zhang Q., Wu X., Xiao N. Effect of caffeine ingestion on cycling performance: a systematic review and meta-analysis. Front. Nutr. 2026;12:1745472. doi:10.3389/fnut.2025.1745472"]},
  {"type": "end", "line": "Chez WAN, un complément se teste à l'entraînement, avec une dose écrite.", "cta": END_CTA},
 ]},
{
 "dir": "v4-18-blocs", "status": "nouvelle", "label": "Séance #02", "foot": "Séance · lecture 2 min", "theme": "Séances",
 "slides": [
  {"type": "cover", "kicker": "Séances · Blocs", "title": "Une semaine<br>de choc :<br>seuil ou 30/15 ?",
   "lede": "Un essai norvégien de 2025 sur 22 cyclistes bien entraînés a comparé deux blocs d'une semaine. Les deux marchent. Pas sur la même chose."},
  {"type": "list", "kicker": "Les deux blocs", "title": "Même idée,<br>autre intensité", "items": [
    ("Bloc modéré · 6 séances en 7 jours", "De 7 × 10 min à 5 × 14 min, à un effort de 14–15 sur 20."),
    ("Bloc intense · 5 séances en 6 jours", "5 séries de 30 s fort / 15 s facile, 8 min 45 chacune."),
    ("Puis", "6 jours de récupération active après chaque bloc.")]},
  {"type": "bars", "kicker": "Le résultat · 2025", "title": "Deux gains<br>différents", "bars": [
    ("Puissance à 4 mmol · bloc modéré", 4.5, "+4,5 %", "hi"),
    ("Puissance à 4 mmol · bloc intense", 2.1, "+2,1 %", ""),
    ("Puissance max 15 min · bloc modéré", 4.9, "+4,9 %", "hi"),
    ("Puissance max 15 min · bloc intense", 2.8, "+2,8 %", "")],
   "note": "Seul le bloc intense augmente significativement la VO2max (+1,7 mL/kg/min). Rønnestad et al., EJSS, 2025."},
  {"type": "text", "kicker": "À nuancer", "title": "Un ordre<br>imposé", "paras": [
    "Le bloc modéré était toujours fait en premier, puis le bloc intense deux mois plus tard. Ce n'était pas tiré au sort.",
    "43 volontaires au départ, 22 à l'arrivée, surtout à cause d'infections respiratoires. Des coureurs de 19 ans en moyenne."]},
  {"type": "list", "kicker": "En pratique", "title": "Quand<br>l'utiliser", "items": [
    ("Choisir la cible", "Seuil et endurance : bloc modéré. VO2max : bloc 30/15."),
    ("Arriver frais", "Un bloc de choc se prépare, et ne tombe pas sur une période de courses clés."),
    ("Récupérer vraiment", "Les 6 jours qui suivent font partie du bloc.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Rønnestad B.R., Odden I.U., Solum K.S., Rustaden A.M., Hamarsland H., Hammarström D., Nygaard H., Mølmen K.S. Block Training With Moderate- or High-Intensity Intervals Both Improve Endurance Performance in Well-Trained Cyclists. Eur. J. Sport Sci. 2025;25(11):e70067. doi:10.1002/ejsc.70067"]},
  {"type": "end", "line": "Chez WAN, un bloc de choc a une cible, une date et sa récupération écrite.", "cta": END_CTA},
 ]},
{
 "dir": "v4-19-affutage", "status": "nouvelle", "label": "Science #09", "foot": "Vulgarisation · lecture 2 min", "theme": "Planification",
 "slides": [
  {"type": "cover", "kicker": "Planification · Affûtage", "title": "Les 2 semaines<br>avant l'objectif",
   "lede": "Réduire avant une course, oui. Mais de combien, pendant combien de temps, et quoi garder ? Une méta-analyse de 2023 donne des repères chiffrés."},
  {"type": "stat", "kicker": "La méta-analyse · 2023", "title": "Ce qu'on<br>a mesuré", "big": "14 études",
   "bigtxt": "sur des athlètes d'endurance. L'affûtage améliore le contre-la-montre et le temps jusqu'à l'épuisement (Wang et al., PLoS ONE, 2023).",
   "paras": ["Pas d'effet sur la VO2max ni sur l'économie : on ne construit plus, on révèle."]},
  {"type": "list", "kicker": "Les repères", "title": "La recette<br>qui marche", "items": [
    ("Volume", "Réduit de 41 à 60 %, de façon progressive ou par paliers."),
    ("Intensité et fréquence", "Inchangées : on garde les efforts, on en fait moins longtemps."),
    ("Durée", "Jusqu'à 21 jours. Moins de 7, 8–14 et 15–21 jours améliorent tous le contre-la-montre.")]},
  {"type": "text", "kicker": "Le détail", "title": "Charger<br>avant", "paras": [
    "Une phase de surcharge juste avant l'affûtage donne un effet plus net sur le contre-la-montre qu'un affûtage classique.",
    "Elle doit être dosée : on affûte une fatigue choisie, pas une fatigue subie."]},
  {"type": "text", "kicker": "À nuancer", "title": "Pas que<br>des cyclistes", "paras": [
    "Les 14 études mêlent plusieurs sports d'endurance. Le principe est solide, les détails pour le cyclisme moins.",
    "La meilleure durée dépend de la fatigue accumulée avant."]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Wang Z., Wang Y.T., Gao W., Zhong Y. Effects of tapering on performance in endurance athletes: A systematic review and meta-analysis. PLoS ONE 2023;18(5):e0282838. doi:10.1371/journal.pone.0282838"]},
  {"type": "end", "line": "Chez WAN, l'affûtage se calcule à partir de ta charge des semaines précédentes.", "cta": END_CTA},
 ]},
{
 "dir": "v4-20-mental", "status": "nouvelle", "label": "Science #10", "foot": "Vulgarisation · lecture 2 min", "theme": "Mental",
 "slides": [
  {"type": "cover", "kicker": "Mental · Fatigue", "title": "Entraîner<br>le cerveau<br>à l'effort",
   "lede": "Et si une partie de la fatigue se jouait dans la tête ? Deux essais randomisés publiés en 2023 sur des cyclistes de route ont testé un entraînement mental après les séances."},
  {"type": "list", "kicker": "Le protocole · 6 semaines", "title": "Deux<br>groupes", "items": [
    ("Les cyclistes", "Deux essais : 26 puis 24 cyclistes de route, le second de niveau entraîné à élite."),
    ("Groupe cerveau", "Après chaque séance vélo, une tâche cognitive exigeante. 5 fois par semaine."),
    ("Groupe contrôle", "Même entraînement vélo, puis des sons neutres.")]},
  {"type": "text", "kicker": "Le résultat · 2023", "title": "Même corps,<br>meilleur effort", "paras": [
    "Essai 1 : le temps jusqu'à l'épuisement progresse plus dans le groupe cerveau, avec un effort perçu plus bas.",
    "Essai 2 : le contre-la-montre de 20 min progresse plus. Pas de différence sur 5 min.",
    "Aucune différence physiologique entre les groupes (Staiano et al., JSAMS, 2023)."]},
  {"type": "text", "kicker": "Ce que ça veut dire", "title": "L'effort<br>perçu", "paras": [
    "Les auteurs pensent que la méthode change la façon dont l'effort est perçu, sans charge physique en plus pour le cœur et les muscles.",
    "Une piste pour un coureur qui stagne physiquement, pas une base."]},
  {"type": "text", "kicker": "À nuancer", "title": "Une piste<br>récente", "paras": [
    "Des hommes uniquement, deux petits essais. La méthode demande 5 séances par semaine pendant 6 semaines.",
    "À tester avec prudence, et jamais à la place du sommeil."]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "Staiano W., Marcora S., Romagnoli M., Kirk U., Ring C. Brain Endurance Training improves endurance and cognitive performance in road cyclists. J. Sci. Med. Sport 2023;26(7):375–385. doi:10.1016/j.jsams.2023.05.008",
    "University of Birmingham, « Cyclists improve their performance with brain endurance training », 9 juin 2023."]},
  {"type": "end", "line": "Chez WAN, le mental se travaille aussi, avec des méthodes testées.", "cta": END_CTA},
 ]},
{
 "dir": "v4-21-entraineurs", "status": "nouvelle", "label": "Paroles d'entraîneurs", "foot": "Témoignages · lecture 2 min", "theme": "Témoignages",
 "slides": [
  {"type": "cover", "kicker": "Témoignages · WorldTour", "title": "Ce que disent<br>les coachs<br>du WorldTour",
   "lede": "Trois entraîneurs de très haut niveau, cités mot pour mot dans la presse en 2024–2026. Ce sont des témoignages d'expérience, pas des études. On les confronte à la science."},
  {"type": "quote", "kicker": "Témoignage · le volume",
   "quote": "Au-delà de 31 heures par semaine avec des efforts, c'est trop, surtout si on le fait en continu.",
   "who": "Aritz Arberas Pampin", "role": "Entraîneur chez Lidl-Trek. Cyclingnews, 10 avril 2025. Il conseille 22 à 25 h à un jeune coureur WorldTour. Traduit de l'anglais."},
  {"type": "quote", "kicker": "Témoignage · le cycle",
   "quote": "Trois semaines d'entraînement complet en progression, une semaine à 75 % de la charge.",
   "who": "Aritz Arberas Pampin", "role": "Même interview. Et pour la salle : 2 à 3 h de musculation dans une semaine de 28 h."},
  {"type": "quote", "kicker": "Témoignage · la force",
   "quote": "La musculation, je pense que pour lui, ça a été la clé. Et il peut encore progresser.",
   "who": "Javier Sola", "role": "Entraîneur de Tadej Pogačar (UAE Team Emirates). Cyclingnews, 11 décembre 2024. Traduit de l'anglais."},
  {"type": "quote", "kicker": "Témoignage · la durabilité",
   "quote": "Dans le cas de Tadej, sa durabilité est exceptionnelle.",
   "who": "Jeroen Swart", "role": "Responsable de la performance, UAE Team Emirates. Interview Cyclingnews, rapportée par CyclingUpToDate, juillet 2026. Traduit de l'anglais."},
  {"type": "list", "kicker": "Et la science ?", "title": "Ce qui<br>converge", "items": [
    ("La force", "Méta-analyse 2026 : effet possible sur le contre-la-montre, certitude faible (Llanos-Lagos et al.)."),
    ("La durabilité", "Revue 2025 : l'intensité accumulée use plus que le volume (Sánchez-Jiménez et al.)."),
    ("Les volumes", "Ce sont des volumes de pros. À 8 h par semaine, on garde la logique, pas les chiffres.")]},
  {"type": "sources", "kicker": "Sources", "refs": [
    "§Témoignages",
    "Cole E. What does a pro cyclist's training plan look like? Cyclingnews, 10 avril 2025 (A. Arberas Pampin).",
    "Cyclingnews, « I think that he can still improve a little bit », 11 décembre 2024 (J. Sola).",
    "CyclingUpToDate, 3 juillet 2026, d'après une interview Cyclingnews (J. Swart).",
    "§Études",
    "Llanos-Lagos C. et al. Eur. J. Appl. Physiol. 2026;126(1):193–222. doi:10.1007/s00421-025-05883-2",
    "Sánchez-Jiménez J.L. et al. Eur. J. Appl. Physiol. 2025;126(1):163–179. doi:10.1007/s00421-025-05885-0"]},
  {"type": "end", "line": "Chez WAN, l'expérience des meilleurs et les études se lisent ensemble.", "cta": END_CTA},
 ]},
]
