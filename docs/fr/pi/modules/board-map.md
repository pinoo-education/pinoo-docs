---
icon: material/map-outline
---

# Plan de la carte Pinoo Pi

### À quoi sert le plan de la carte Pinoo Pi ?

Ce plan te permet de voir rapidement sur quel port brancher chaque module.

Regarder le plan avant de commencer un projet te facilite la tâche. Comme ça, tu as moins de risques de brancher un module sur le mauvais port.

### Comment lire le plan ?

* Regarde les numéros des ports.
* Vérifie les couleurs.
* Compare l'information de branchement de la page du module avec le plan.

### Des mots à ne pas confondre

* **Port analogique** — Utilisé pour les modules dont la valeur change progressivement.
* **Port numérique** — Utilisé pour les modules qui fonctionnent comme allumé-éteint.
* **Entrée/sortie** — Le fait que la carte reçoive ou envoie des données.

!!! info "Info"

    Si un module ne fonctionne pas, vérifie d'abord qu'il est branché sur le bon port.

![](../assets/pinoo-pi-sema.png){ loading=lazy }

!!! note "Les deux broches du port 3"
    Le port 3 est violet-vert : il a donc deux broches de signal, la **broche 2** (`PORT_3A`) et la **broche 3**. Pinoo Studio 3.4 utilise les deux (par exemple 3 pour trig et 2 pour echo avec le capteur de distance). Pour l'instant, le fichier de définition Arduino de la carte (`pins_arduino.h`) ne définit que `PORT_3A` ; pour la deuxième broche, écris directement `3` dans le code.
