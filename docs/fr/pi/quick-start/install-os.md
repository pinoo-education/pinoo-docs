---
icon: material/download
---

# 2. Installer Pinoo OS

Pour fonctionner, le Raspberry Pi a besoin d'un système d'exploitation. Nous allons utiliser **Pinoo OS** : Pinoo Studio, l'Arduino IDE et les outils Pinoo y sont déjà prêts.

Tu vas faire cette étape sur **un autre ordinateur**. Tu vas écrire Pinoo OS sur la carte microSD, puis mettre la carte dans le Raspberry Pi. Tu ne fais ça **qu'une seule fois**.

<div class="pinoo-steps" markdown>

### Télécharge et installe Raspberry Pi Imager

Télécharge **Raspberry Pi Imager** sur [raspberrypi.com/software](https://www.raspberrypi.com/software/){ target="_blank" } et installe-le sur ton ordinateur. Ce programme écrit le système d'exploitation sur la carte microSD.

### Télécharge Pinoo OS

Télécharge le fichier avec le lien [Télécharger l'image de Pinoo OS](https://dev.proteales.com.tr/pinoo/2026-05-06-pinooos-2026-arm64.zip){ target="_blank" } et enregistre-le à un endroit où tu le retrouveras facilement.

### Branche la carte microSD sur l'ordinateur

Branche la carte sur ton ordinateur avec le lecteur de carte.

### Choisis Pinoo OS dans Imager

Ouvre Raspberry Pi Imager et suis cet ordre :

1. Dans **Appareil**, choisis **Raspberry Pi 5**.
2. Dans **Choix de l'OS**, choisis **Utiliser une image personnalisée** et indique le fichier Pinoo OS que tu as téléchargé.
3. Clique sur **Suivant**.

### Écris

Choisis **la bonne carte microSD** dans la liste et clique sur **ÉCRIRE**. L'écriture prend quelques minutes.

!!! warning "Attention"
    Cette opération efface tout ce qu'il y a sur la carte. Vérifie bien que tu as choisi la bonne carte.

</div>

Quand l'écriture est terminée, retire la carte microSD de l'ordinateur.

Pour des explications plus détaillées, regarde les pages [Comment installer Pinoo OS ?](../basics/install-pinoo-os.md) et [Qu'est-ce que Raspberry Pi Imager ?](../basics/raspberry-pi-imager.md).

[:material-arrow-right-circle: Étape suivante : 3. Brancher et allumer](first-start.md){ .md-button .md-button--primary }
