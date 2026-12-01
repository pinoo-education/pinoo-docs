---
icon: material/information-outline
---

# Qu'est-ce que la Pinoo Pi ?

![](../assets/adsiz-tasarim-2.png){ loading=lazy }
 
![](../assets/pinoo-pi-kart-resmi-2-1.png){ loading=lazy }

### La Pinoo Pi en bref

La Pinoo Pi est une carte de développement conçue pour que tu montes tes projets plus facilement.

Elle fonctionne avec le Raspberry Pi. Elle te permet de brancher les capteurs, les moteurs et les modules de façon plus ordonnée.

Si tu veux, tu l'utilises avec le Raspberry Pi. Si tu préfères, tu la fais fonctionner seule grâce au contrôleur qui est sur la carte.

### À quoi sert la Pinoo Pi ?

Avec la Pinoo Pi, tu fais plus facilement ces choses :

* Brancher des capteurs
* Faire tourner des moteurs
* Créer des projets de codage

En résumé, la carte réduit l'emmêlement des câbles. Elle permet de monter un projet plus vite.

### Qu'y a-t-il sur la carte ?

* **Ports d'entrée** — Pour brancher facilement les modules.
* **Entrées moteur** — Pour brancher des moteurs DC et des moteurs pas à pas.
* **Entrée d'alimentation DC** — Pour alimenter la carte depuis l'extérieur.
* **Compatibilité GPIO** — Permet de communiquer avec le Raspberry Pi.
* **Microcontrôleur RP2040** — Permet à la carte de traiter les commandes.

### Des mots à ne pas confondre

* **Raspberry Pi** — Un petit ordinateur.
* **Microcontrôleur** — Une unité de contrôle petite mais rapide.
* **GPIO** — Les broches par lesquelles les cartes s'envoient des signaux.
* **Analogique** — La valeur change progressivement. Par exemple, le niveau de lumière.
* **Numérique** — Il y a en général deux états. Comme allumé-éteint.
* **Alimentation DC** — Le courant continu. Il vient de sources comme un adaptateur ou une pile.

### Comment les ports sont-ils répartis ?

* **Les ports 1 et 2** sont pour les modules analogiques.
* **Les ports 3, 4, 5, 6, 7 et 8** sont pour les modules numériques.
* **Les entrées moteur** sont pour les projets qui bougent.

!!! info "Info"

    Avant de brancher un module, vérifie l'information sur le port indiquée sur sa page. Si tu choisis le mauvais port, le module peut ne pas fonctionner.

### Comment l'utiliser ?

Voici l'ordre d'utilisation le plus courant :

1. Fixe la carte Pinoo Pi sur le Raspberry Pi.
2. Branche une alimentation adaptée.
3. Branche ton module sur le bon port.
4. Lance ton code avec Pinoo Studio ou l'Arduino IDE.

### Attention en branchant l'alimentation

Pour la Pinoo Pi, on utilise en général un **adaptateur DC entre 9 V et 12 V**. Si tu utilises des moteurs, choisis un adaptateur puissant et fiable.

Avant de brancher, vérifie les câbles. Ne te précipite surtout pas avec l'entrée d'alimentation.

### Étape suivante

Avant de continuer, ces pages vont te faciliter la tâche :

* [Qu'est-ce que le Raspberry Pi ?](what-is-raspberry-pi.md)
* [Qu'est-ce que Pinoo Studio ?](pinoo-studio.md)
* [Plan de la carte Pinoo Pi](../modules/board-map.md)
