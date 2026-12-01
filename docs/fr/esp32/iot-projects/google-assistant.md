---
icon: material/google-assistant
---

# Contrôler Pinoo avec l'Assistant Google

## Contrôler un relais Pinoo avec l'Assistant Google

***

### Comprenons le projet

Dans ce travail, notre objectif est :

d'allumer et d'éteindre un **relais** branché sur notre carte Pinoo ESP32<br>
avec une commande de l'**Assistant Google**<br>
**par Internet (via IFTTT)**

Tu peux l'imaginer comme ceci :

> Tu dis « Hey Google, activate relay » → Google transmet la demande à IFTTT →<br>
> IFTTT envoie une commande à la carte Pinoo via iot.pinoo.io →<br>
> Le relais s'allume

***

### 🔧 Outils nécessaires

* Un smartphone (avec l'Assistant Google installé)
* Un compte IFTTT
* Un compte iot.pinoo.io
* Un module relais et une carte Pinoo ESP32
* Une connexion Internet active

!!! info "Prépare d'abord la carte"
    Le code de la page [Rendons les objets intelligents avec Pinoo !](smart-objects.md) doit être téléversé sur ta carte. Ce code écoute la commande `roleKontrol` ; c'est exactement cette commande que l'Assistant Google va envoyer.

***

### 1. Créer une commande sur IFTTT

#### Va sur le site d'IFTTT → [https://ifttt.com](https://ifttt.com)

Connecte-toi à ton compte ou crée un nouveau compte.

#### La partie « If This » : Google Assistant

1. Clique sur le bouton « **Create** »
2. Appuie sur la partie « **If This** »
3. Tape « **Google Assistant** » dans la zone de recherche → sélectionne-le
4. Comme déclencheur, choisis l'option **Activate scene**

#### 🎙 Créer la scène :

* **Scene name** : `relay`<br>
  (nous l'appellerons en disant à l'assistant « Hey Google, activate relay »)
* Laisse les autres champs vides
* Appuie sur le bouton **Create trigger**

***

### La partie « Then That » : Webhook (envoyer une commande à Pinoo)

1. Tape **webhooks** dans la zone de recherche
2. Clique sur le bouton « **Make a web request** »

#### Remplis les champs comme ceci :

* **URL** :

```
https://iot.pinoo.io/api/plugins/rpc/twoway/<id-appareil>
```

Tu vas apprendre tout de suite comment obtenir la partie `<id-appareil>` !

* **Method** : `POST`
* **Content Type** : `application/json`
* **Body** :

```json
{
  "method": "roleKontrol",
  "params": true
}
```

Cela envoie à notre carte une commande appelée `"roleKontrol"` et, avec `"true"`, **allume** le relais.

***

### 2. Obtenir l'identifiant de l'appareil et le jeton JWT

#### Qu'est-ce que l'identifiant de l'appareil ?

L'identifiant de l'appareil est un code unique attribué à chaque appareil sur la plateforme IoT. Il sert à faciliter la communication avec les appareils et leur gestion. Il permet aussi de reconnaître l'appareil de façon sûre et garantit que le système communique avec le bon appareil.

#### Qu'est-ce qu'un jeton JWT ?

Le jeton JWT (JSON Web Token) est une clé de sécurité utilisée pour donner des autorisations à un utilisateur. On le reçoit en général du serveur après une connexion, puis on l'utilise dans les requêtes HTTP pour les opérations autorisées. Ce jeton vérifie l'identité de l'utilisateur et garantit aussi que les données transmises sont complètes et correctes.

#### Pour obtenir l'identifiant de l'appareil :

1. Connecte-toi au site [https://iot.pinoo.io](https://iot.pinoo.io)
2. Dans le menu de gauche, va dans l'onglet **Appareils** (**Devices**)
3. Clique sur ta carte avec le relais
4. Sur la page qui s'ouvre, clique sur le bouton « **Copier l'identifiant de l'appareil** » (**Copy device ID**)
5. **Colle cet identifiant à la place de `<id-appareil>` dans l'URL du Webhook IFTTT**

***

#### Pour obtenir le jeton JWT :

1. Sur iot.pinoo.io, clique sur l'icône de profil en haut à droite
2. Appuie sur le bouton « **Copy JWT Token** »
3. Sur l'écran Webhook d'IFTTT, écris ceci dans la case **Additional Headers** :

```
Authorization: Bearer COLLE_ICI_TON_JETON
```

!!! warning "Le jeton JWT expire"
    Le jeton JWT que tu as copié sur iot.pinoo.io n'est plus valable au bout d'un certain temps ; tu peux voir sa durée sur la page de profil, à côté du jeton. Quand il a expiré, la commande de l'Assistant Google ne fonctionne plus. Copie alors un nouveau jeton et mets à jour la case **Additional Headers** sur IFTTT.

***

### 3. Enregistrer et tester la commande

1. Après avoir rempli toutes les informations de l'écran Webhook :<br>
   → clique sur le bouton **Create action**<br>
   → puis sur **Continue**<br>
   → et enfin sur **Finish**

🎉 Ton premier applet est terminé !

***

### 4. Un deuxième applet pour éteindre le relais

Répète **exactement** les étapes ci-dessus, avec une seule différence :

#### Scene Name :

```
relay off
```

#### La partie Body :

```json
{
  "method": "roleKontrol",
  "params": false
}
```

Avec cette commande, tu **éteins** le relais.

***

### 5. L'associer à l'application Google Home

1. Télécharge l'application **Google Home** sur ton téléphone
2. Connecte-toi avec ton compte Google
3. Dans les réglages, trouve **l'option pour associer IFTTT** (dans la partie Appareils)
4. Relie ton compte IFTTT à ton compte Google
5. Teste les commandes vocales

***

### Et maintenant, que puis-je faire ?

Tu peux dire à l'Assistant Google :

* 👉 **« Hey Google, activate relay »** → relais ALLUMÉ
* 👉 **« Hey Google, activate relay off »** → relais ÉTEINT

🎉 Maintenant, tu contrôles une lampe, un ventilateur ou un moteur de la maison **rien qu'avec ta voix** !

***

### Note de sécurité

* Si tu contrôles un appareil en 220V avec le relais, utilise un **module relais isolé**
* Fais le câblage avec un expert
* Ne partage ton jeton avec personne dans les connexions Webhook
