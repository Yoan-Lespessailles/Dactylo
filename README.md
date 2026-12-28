
# Dactylo

## Présentation du projet

Dactylo est un programme d'entraînement à la frappe au clavier. L'objectif est de recopier un texte le plus rapidement possible tout en limitant le nombre d'erreurs.

Le projet comporte trois versions qui permettent de suivre l'évolution du programme, depuis une première implémentation en Python dans un terminal jusqu'au développement d'une interface web.

## Structure du projet

```text
Dactylo/
├── v1_python/
│   └── main.py
├── v2_python/
│   ├── main.py
│   └── texte.txt
├── v3_web/
│   ├── index.html
│   └── script.js
└── README.md
```

## Les différentes versions

### V1 — Première version Python

Cette première version repose sur une saisie dans le terminal. Le programme compare le texte saisi au texte de référence une fois la saisie terminée.

Fonctionnalités :

- Chronométrage de la saisie.
- Comptabilisation des erreurs.
- Identification des caractères sur lesquels des erreurs ont été commises.
- Signal sonore en cas d'erreur à la fin de la saisie.

### V2 — Analyse en temps réel

Cette deuxième version améliore l'interaction avec l'utilisateur en analysant chaque caractère au moment de sa saisie.

Améliorations :

- Détection des erreurs en temps réel.
- Signal sonore immédiat en cas d'erreur.
- Possibilité de corriger sa saisie.
- Externalisation du texte dans un fichier TXT.
- Classement des caractères par nombre décroissant d'erreurs.
- Possibilité d'interrompre l'exercice avec la touche Échap.

### V3 — Interface web

Cette troisième version transpose le programme dans une interface web afin d'améliorer son ergonomie et de faciliter son utilisation.

Fonctionnalités :

- Affichage du texte de référence.
- Zone de saisie dédiée.
- Compteur d'erreurs dynamique.
- Affichage détaillé des erreurs par caractère.
- Mise en forme de l'interface avec Bootstrap.

Cette version reste en cours de développement. Le chronomètre est présent dans l'interface, mais son fonctionnement n'est pas encore implémenté.

## Technologies utilisées

- Python
- HTML
- JavaScript
- Bootstrap

## Lancement du programme

Les commandes suivantes doivent être exécutées depuis la racine du projet.

### Version 1

```bash
python v1_python/main.py
```

### Version 2

```bash
python v2_python/main.py
```

Les deux versions Python nécessitent Windows, car elles utilisent les bibliothèques `winsound` et, pour la deuxième version, `msvcrt`.

### Version 3

Ouvrir le fichier `v3_web/index.html` dans un navigateur web.

Bootstrap étant chargé depuis un CDN, une connexion Internet est nécessaire pour bénéficier de sa mise en forme.

## Améliorations possibles

- Finaliser le chronomètre de la version web.
- Améliorer la gestion des erreurs et des corrections.
- Calculer la vitesse de frappe en mots par minute.
- Calculer le taux de précision.
- Proposer plusieurs textes et niveaux de difficulté.
- Enregistrer les résultats pour suivre la progression de l'utilisateur.
