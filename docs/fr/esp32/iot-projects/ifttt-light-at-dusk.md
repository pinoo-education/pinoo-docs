---
icon: material/weather-night
---

# Allume la lampe quand il fait nuit ! Qu'est-ce qu'IFTTT ?

![](../assets/image-20.png){ loading=lazy }

## Qu'est-ce qu'IFTTT ?

### Le système « Si ceci arrive → fais cela »

#### Que veut dire IFTTT ?

**« If This Then That »**, c'est-à-dire en français **« Si ceci arrive, alors fais cela »**.

C'est un système d'automatisation.<br>
Autrement dit, quand quelque chose se produit, il fait autre chose **sans que tu aies à t'en occuper**.

***

### À quoi sert IFTTT ?

Il fait **automatiquement à ta place** certaines choses que tu fais dans la vie de tous les jours.<br>
En plus, il **relie** différentes applications entre elles.

#### Exemples :

* **« S'il pleut → envoie une notification sur mon téléphone »**
* **« Quand je publie une photo sur Instagram → sauvegarde-la automatiquement sur Google Drive »**
* **« Quand il est 22 h → éteins la lumière et baisse le son de mon téléphone »**

Il automatise ce que tu aurais à faire grâce à des **règles fixées à l'avance**.

***

### Où utilise-t-on IFTTT ?

| Domaine                        | Exemple                                                            |
| ------------------------------ | ------------------------------------------------------------------ |
| **Maison intelligente**        | Les lumières s'allument quand un mouvement est détecté             |
| **Sécurité**                   | Un e-mail est envoyé quand la porte s'ouvre                        |
| **Réseaux sociaux**            | Une photo publiée sur Instagram est sauvegardée sur Google Drive   |
| **Agriculture**                | L'arrosage automatique démarre quand la terre devient sèche        |
| **IoT (Internet des objets)**  | Une action se déclenche quand la Pinoo ESP32 envoie des données de capteur |

***

## Mais comment fonctionne IFTTT ?

### Qu'est-ce qu'un applet ?

Les automatisations que tu crées sur IFTTT s'appellent des **« applets »**.<br>
Chaque règle « si ceci arrive → fais cela » est donc un **mini-programme**.

Un applet a deux parties :

#### 1. If This (Si ceci) :

Un **événement déclencheur** se produit<br>
Exemple : le capteur de température dépasse 30 °C

![](../assets/image-89.png){ loading=lazy }

#### 2. Then That (Alors fais cela) :

L'**action** à faire quand cet événement se produit<br>
Exemple : je reçois sur mon téléphone la notification « Il fait chaud ! »

![](../assets/image-90.png){ loading=lazy }

***

## Utiliser IFTTT avec la carte Pinoo

### Comment ajouter la Pinoo ESP32 ?

Ta carte Pinoo reçoit des données des capteurs et peut **les transmettre à IFTTT**.<br>
Ainsi, IFTTT peut aussi envoyer des commandes à ta carte.

#### Que peux-tu faire avec Pinoo + IFTTT ?

| Projet                     | Description                                          |
| -------------------------- | ---------------------------------------------------- |
| **Lampe intelligente**     | Allumer/éteindre la lampe avec un signal d'IFTTT     |
| **Système de sécurité**    | Envoyer un e-mail quand la porte s'ouvre             |
| **Suivi de la météo**      | Envoyer une notification quand l'humidité baisse     |
| **Alarme antivol**         | Faire sonner le téléphone quand un mouvement est détecté |

***

### Pourquoi faut-il un abonnement IFTTT Pro ?

Avec la version gratuite, tu ne peux créer qu'un nombre limité d'applets.<br>
Mais pour travailler avec **des appareils particuliers comme Pinoo**<br>
et utiliser les **Webhooks** (tes propres points de connexion),<br>
**il faut un abonnement IFTTT Pro.**

Avec Pro :

* Tu peux envoyer tes propres requêtes API
* Tu peux envoyer et recevoir des données de capteurs
* Tu peux créer plus d'automatisations

***

## Que gagnes-tu avec IFTTT ?

Automatisation → tu n'oublies plus rien, le système le fait à ta place<br>
Gain de temps → pas besoin de contrôler à la main<br>
Intégration → les appareils se parlent entre eux<br>
Contrôle à distance → où que tu sois dans le monde, tu peux piloter tes appareils

Tu trouveras des exemples de projets ci-dessous.

- :material-arrow-right-circle: [Disons « Hey Google, allume la lampe » ! Contrôler Pinoo avec l'Assistant Google](google-assistant.md)

- :material-arrow-right-circle: [Envoyons un message de Pinoo vers le téléphone !](phone-notifications.md)
