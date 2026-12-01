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

Le Raspberry Pi s'allume et Pinoo OS se charge. Au premier démarrage, quelques réglages te sont demandés (langue, heure, Wi-Fi). Suis les étapes à l'écran.

</div>

## Pinoo Welcome

Quand Pinoo OS a démarré, l'écran d'accueil **Pinoo Welcome** s'ouvre. De là, tu accèdes rapidement à Pinoo Studio, à l'Arduino IDE et aux autres outils. Pour plus de détails : [Qu'est-ce que Pinoo Welcome ?](../basics/pinoo-welcome.md)

!!! tip "Activation IoT"
    Pendant la première installation, tu peux faire l'**activation IoT** avec ton adresse e-mail. Comme ça, tu verras les données de la Pinoo Pi sur iot.pinoo.io. Les étapes : [Comment faire l'activation IoT avec Pinoo OS ?](../iot/iot-activation.md)

[:material-arrow-right-circle: Étape suivante : 4. Premier code avec Pinoo Studio](first-code-studio.md){ .md-button .md-button--primary }
