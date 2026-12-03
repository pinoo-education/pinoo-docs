---
icon: material/shield-check-outline
---

# Activation de Pinoo Moto

### Qu'est-ce que l'activation ?

L'activation **relie ta Pinoo Moto à ton compte iot.pinoo.io**. L'application **Pinoo Control Center** le fait pour toi :

* Elle lit le numéro de série de la carte,
* Elle relie la carte à ton adresse e-mail et crée ton appareil sur iot.pinoo.io,
* Elle écrit la **clé (token)** de l'appareil dans la carte.

Après l'activation, tu n'as pas besoin de copier-coller le token. Le module ESP-01 récupère le token auprès de la Pinoo Moto tout seul.

!!! info "L'activation se fait en Bluetooth"
    L'application se connecte à la carte par le **module Bluetooth intégré (JDY-23)** de la Pinoo Moto. Le Wi-Fi n'est pas utilisé pour l'activation ; il sert seulement à envoyer les données à iot.pinoo.io.

### De quoi as-tu besoin ?

* La Pinoo Moto et un câble USB
* Un téléphone ou un ordinateur avec Bluetooth
* **Pinoo Control Center** : l'application pour téléphone, ou la [version web](https://pinoo-education.github.io/pinoo-control-center/) dans **Chrome** ou **Edge** sur un ordinateur (Firefox et Safari ne prennent pas en charge le Bluetooth dans le navigateur)
* Une adresse e-mail dont tu peux lire les messages

<div class="pinoo-steps" markdown>

### Téléverse le logiciel dans la carte

Dans l'Arduino IDE, ouvre **Fichier > Exemples > Pinoo > Pinoo\_Moto > ThingsBoard\_ESP01 > PinooMoto\_ThingsBoard\_Client** et téléverse-le dans la Pinoo Moto. Le code complet et son explication sont sur la page [Afficher les données sur iot.pinoo.io](show-data-on-iot-pinoo-io.md).

!!! warning "Attention"
    **Retire le module ESP-01 de son support** pendant le téléversement par USB. Remets-le en place à la fin.

### Ouvre Pinoo Control Center

Sur la page d'accueil de l'application, touche **Activation de la carte**. À la question « Quelle carte actives-tu ? », choisis **Pinoo Moto** et appuie sur **Continuer**.

### Connecte-toi à la carte

Allume la Pinoo Moto. Appuie sur **Choisir la carte**. La carte apparaît dans la liste sous le nom **JDY-23** ; choisis-la.

Une fois connectée, l'application affiche le **numéro de série** de la carte. Appuie sur **Continuer**.

### Saisis ton adresse e-mail

Tape ton adresse e-mail et appuie sur **Envoyer le code**. Un code de vérification à 6 chiffres est envoyé à cette adresse. S'il n'arrive pas, regarde dans le dossier des courriers indésirables (spam).

### Saisis le code

Tape le code à 6 chiffres et appuie sur **Activer**. Si le code expire, tu peux en demander un nouveau avec **Envoyer un nouveau code**.

### Le token est écrit dans la carte

L'application enregistre le token dans la Pinoo Moto. **N'éteins pas la carte** pendant ce temps. Quand tu vois le message de fin (« La carte est reliée à ... »), l'activation est terminée.

</div>

### Après l'activation

1. Le module ESP-01 doit avoir **ESP01\_ThingsBoard\_Firmware**. La façon de l'installer est sur la page [Utilisation avec iot.pinoo.io](use-with-iot-pinoo-io.md).
2. Branche l'ESP-01 sur la Pinoo Moto et allume la carte. La Pinoo Moto envoie le token à l'ESP-01 toute seule.
3. Au premier démarrage, l'ESP-01 passe en mode de configuration Wi-Fi. Connecte ton téléphone au réseau **Pinoo\_Moto\_IoT\_XXXX**, choisis le Wi-Fi de ta maison sur la page qui s'ouvre et tape son mot de passe. **Laisse la case du token vide.**
4. Connecte-toi à [iot.pinoo.io](https://iot.pinoo.io) avec l'e-mail utilisé pour l'activation. Tes informations de connexion sont envoyées par e-mail. Sur la page **Actifs > Appareils** (*Varlıklar > Cihazlar* dans l'interface en turc), la colonne **État** de ta carte doit afficher **Actif**.

### Que signifie la lumière ?

Avec PinooMoto\_ThingsBoard\_Client installé, la lumière RVB de la Pinoo Moto montre l'état de l'ESP-01 :

| Lumière | Signification |
|---|---|
| **Orange** | L'ESP-01 est en mode de configuration Wi-Fi. Connecte ton téléphone au réseau `Pinoo_Moto_IoT_XXXX` et configure le Wi-Fi. |
| **Vert clignotant** | Connecté à iot.pinoo.io. |
| **Rouge clignotant** | La connexion a échoué ou a été coupée. Vérifie le Wi-Fi et la connexion Internet. |
| **Violet** | Il n'y a pas de token dans la carte. Fais l'activation. |

### Dépannage

| Problème | Que faire ? |
|---|---|
| **JDY-23** n'apparaît pas dans la liste | Vérifie que la carte est allumée. Si un autre téléphone ou ordinateur est connecté à la carte, déconnecte-le. Dans un navigateur, utilise Chrome ou Edge. |
| « La carte n'a pas envoyé son numéro de série » | PinooMoto\_ThingsBoard\_Client n'est peut-être pas installé. Refais l'étape 1. |
| « Cette carte appartient à un autre compte » | La carte a déjà été activée avec un autre e-mail. Si tu choisis **Oui, la déplacer**, le lien avec l'ancien compte et l'ancien token ne fonctionnent plus. |
| « Cet e-mail est déjà relié à une autre carte » | Chaque e-mail est relié à une seule carte. Essaie une autre adresse e-mail. |
| L'appareil apparaît **Inactif** sur le tableau de bord | Vérifie que l'ESP-01 est branché, qu'ESP01\_ThingsBoard\_Firmware est à jour et que le Wi-Fi est configuré. Regarde la couleur de la lumière. |
