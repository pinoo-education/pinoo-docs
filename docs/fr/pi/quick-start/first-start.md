---
icon: material/power
---

# 3. Brancher et allumer

Maintenant, nous allons tout assembler et allumer le Raspberry Pi pour la première fois.

!!! warning "Coupe l'alimentation pendant le branchement"
    Quand tu branches ou retires la Pinoo Pi, le Raspberry Pi et la Pinoo Pi doivent être **éteints**.

<div class="pinoo-steps" markdown>

### Mets la carte microSD

Mets la carte microSD sur laquelle tu as écrit Pinoo OS dans le lecteur de carte, sous le Raspberry Pi.

### Branche la Pinoo Pi sur le Raspberry Pi

Aligne le long connecteur sous la Pinoo Pi avec les **broches GPIO** du Raspberry Pi, puis enfonce-le doucement en appuyant de façon égale. Les broches ne doivent pas se tordre ; elles doivent toutes entrer dans le connecteur.

### Branche l'écran, le clavier et la souris

Branche l'écran sur la prise HDMI du Raspberry Pi, et le clavier et la souris sur les prises USB.

### Branche l'alimentation

Branche l'adaptateur **9V–12V DC** sur l'**entrée d'alimentation DC** de la Pinoo Pi. Pour plus de détails, regarde la page [Entrée DC](../onboard/dc-input.md).

Cet adaptateur **alimente aussi la Raspberry Pi 5** : pas besoin de brancher un câble d'alimentation USB-C séparé sur la Raspberry Pi.

### Premier démarrage

Le Raspberry Pi s'allume et Pinoo OS se charge. Au premier démarrage, l'**outil d'installation de Pinoo OS** s'ouvre. Tu verras ses étapes ci-dessous, dans l'ordre.

</div>

## L'outil d'installation de Pinoo OS

L'outil d'installation qui s'ouvre au premier démarrage prépare ta carte. Suis l'ordre indiqué à l'écran. Les captures d'écran montrent l'interface en turc ; les boutons s'affichent dans la langue que tu choisis.

<div class="pinoo-steps" markdown>

### Choisis ta langue

Clique sur **Türkçe**, **English** ou **Français**.

![Écran de choix de la langue : Türkçe, English, Français](../assets/pi-kurulum-01-dil-secimi.png){ width="420" loading=lazy }

### Clique sur Commencer

L'outil montre les étapes qu'il va suivre : région et langue, compte utilisateur, connexion à Internet, activation de l'appareil et mises à jour logicielles. Internet et l'activation ne servent que pour la **plateforme Pinoo IoT**. Sans Internet, tu peux quand même terminer l'installation.

![Écran d'accueil de l'outil d'installation de Pinoo OS](../assets/pi-kurulum-02-kurulum-araci.png){ width="420" loading=lazy }

### Crée ton compte utilisateur

Écris un nom d'utilisateur et un mot de passe. Saisis le mot de passe deux fois et note-le quelque part. Puis clique sur le bouton pour continuer.

![Écran de création du compte utilisateur (interface en turc)](../assets/pi-kurulum-03-kullanici-hesabi.png){ width="420" loading=lazy }

### Connecte-toi à Internet

Si tu n'as pas de connexion par câble, clique sur le bouton pour te connecter en Wi-Fi. Sans Internet, tu peux continuer quand même.

![Écran de connexion à Internet (interface en turc)](../assets/pi-kurulum-04-internet-baglantisi.png){ width="420" loading=lazy }

Choisis ton réseau Wi-Fi dans la liste et clique sur se connecter.

![Écran de choix du réseau Wi-Fi (interface en turc)](../assets/pi-kurulum-05-wifi-agi-sec.png){ width="420" loading=lazy }

Écris le mot de passe du réseau et clique de nouveau sur se connecter.

![Écran du mot de passe Wi-Fi (interface en turc)](../assets/pi-kurulum-06-wifi-sifresi.png){ width="420" loading=lazy }

### Vérifie les mises à jour

Si tu cliques sur le bouton de vérification des mises à jour, le système se met à jour. Cela peut prendre un peu de temps. Si tu n'en veux pas, clique sur passer.

![Écran des mises à jour logicielles (interface en turc)](../assets/pi-kurulum-07-yazilim-guncellemeleri.png){ width="420" loading=lazy }

</div>

## Pinoo Welcome

Quand Pinoo OS a démarré, l'écran d'accueil **Pinoo Welcome** s'ouvre. De là, tu accèdes rapidement à Pinoo Studio, à l'Arduino IDE et aux autres outils. Pour plus de détails : [Qu'est-ce que Pinoo Welcome ?](../basics/pinoo-welcome.md)

![Écran d'accueil de Pinoo Welcome (interface en turc)](../assets/pi-welcome-giris.png){ width="560" loading=lazy }

Dans l'onglet **d'accueil**, tu vois l'état de l'**activation** et d'**Internet**.

## Le panneau Pinoo Pi Hat

Sur le côté droit du bureau, le panneau **Pinoo Pi Hat** s'affiche. Il montre les 8 ports de la carte et ce qui est branché sur chacun. Un port vide affiche **boş** (« vide »). Les couleurs indiquent le type de port : **analogique**, **numérique** et **ultrason / I2C**. Avec le bouton **Pinoo Studio** en bas du panneau, tu peux ouvrir l'éditeur de blocs.

![Panneau d'état de la Pinoo Pi Hat (interface en turc)](../assets/pi-hat-durum-paneli.png){ width="240" loading=lazy }

!!! tip "Activation IoT"
    Pendant la première installation, tu peux faire l'**activation IoT** avec ton adresse e-mail. Comme ça, tu verras les données de la Pinoo Pi sur iot.pinoo.io. Les étapes : [Comment faire l'activation IoT avec Pinoo OS ?](../iot/iot-activation.md)

[:material-arrow-right-circle: Étape suivante : 4. Premier code avec Pinoo Studio](first-code-studio.md){ .md-button .md-button--primary }
