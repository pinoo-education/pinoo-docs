---
icon: material/download
---

# Comment installer Pinoo OS ?

### Installation de Pinoo OS

Sur cette page, tu vas écrire Pinoo OS sur une carte microSD et l'installer sur le Raspberry Pi.

Si c'est la première fois, pas de problème. Suis les étapes dans l'ordre.

### À préparer avant de commencer

* Raspberry Pi 5
* Carte microSD
* Lecteur de cartes
* Ordinateur
* Raspberry Pi Imager

!!! info "Info"

    Il est conseillé d'utiliser une carte microSD d'au moins `16 GB`.

### Les mots de cette page

* **Fichier image** — Un fichier de système d'exploitation prêt à être installé.
* **Carte microSD** — La carte mémoire sur laquelle le système d'exploitation sera installé.
* **Écriture** — L'étape qui copie le système sur la carte mémoire pour l'installation.

<div class="pinoo-steps" markdown>

### Télécharge Raspberry Pi Imager

<a href="https://www.raspberrypi.com/software/" class="button primary" data-icon="download">Télécharger Raspberry Pi Imager</a>

Installe le programme sur ton ordinateur. Tu vas l'utiliser dans un instant pour préparer la carte.

### Télécharge le fichier Pinoo OS

<a href="https://dev.proteales.com.tr/pinoo/2026-05-06-pinooos-2026-arm64.zip" class="button primary" data-icon="download">Télécharger l'image Pinoo OS</a>

Enregistre le fichier à un endroit de ton ordinateur où tu le retrouveras facilement.

### Branche la carte microSD sur l'ordinateur

Branche la carte sur l'ordinateur avec le lecteur. L'installation se fera sur cette carte.

### Choisis le fichier image

Ouvre Raspberry Pi Imager.

Ensuite, suis cet ordre :

1. Dans la partie **Appareil** (**Device**), choisis **Raspberry Pi 5**.
2. Dans la partie **Choix de l'OS** (**Operating System**), ouvre l'option **Utiliser une image personnalisée** (**Use Custom**).
3. Choisis le fichier Pinoo OS que tu as téléchargé.
4. Clique sur le bouton **Suivant** (**Next**).

### Choisis la carte microSD et lance l'écriture

Choisis la bonne carte microSD dans la liste. Puis clique sur le bouton **ÉCRIRE** (**WRITE**).

!!! warning "Attention"

    Cette opération efface toutes les données de la carte. Vérifie bien que tu as choisi la bonne carte.

### Mets la carte dans le Raspberry Pi

Quand l'écriture est terminée, retire la carte. Ensuite, suis ces étapes :

1. Insère la carte microSD dans le Raspberry Pi.
2. Place la carte Pinoo Pi sur les broches GPIO.
3. Branche l'alimentation.
4. Quand l'appareil s'allume, termine les premiers réglages.

</div>

### Que se passe-t-il quand l'installation est finie ?

Pinoo OS démarre. Les outils compatibles avec Pinoo sont prêts à l'emploi.

Ensuite, tu peux faire l'activation IoT et commencer à utiliser Pinoo OS.

* [Comment faire l'activation IoT avec Pinoo OS ?](../iot/iot-activation.md)
