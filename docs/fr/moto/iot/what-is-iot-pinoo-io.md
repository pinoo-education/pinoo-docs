---
icon: material/cloud-outline
---

# Qu'est-ce que iot.pinoo.io ?

### Qu'est-ce que iot.pinoo.io ?

![](../assets/ekran-goruntusu-2025-01-18-201441.png){ loading=lazy }

#### Qu'est-ce que iot.pinoo.io ?

**Reprenons depuis le début…**

Imaginons que tu as une carte **Pinoo ESP32** à la maison.<br>
Tu y as branché un **capteur de température, d'humidité, de lumière ou de mouvement**.<br>
Ces capteurs fonctionnent, mais…<br>
**« Comment vas-tu voir les données ? »**<br>
**« Comment seras-tu prévenu quand quelque chose se passe ? »**

C'est là que **iot.pinoo.io** entre en jeu !

Grâce à ce site, tu peux :

* **voir les données en direct** de ta carte,
* **créer des règles**,
* **recevoir des alertes**,
* et tout contrôler **depuis un seul tableau de bord**.

***

![](../assets/image-74.png){ loading=lazy }

**1. Le tableau de bord (Dashboard)**

> C'est un peu ta **salle de contrôle**.

Ici, tu peux voir **sous forme de graphiques** les données qui viennent de ta carte :

* **la température**,
* **l'humidité**,
* **la lumière**,
* **le mouvement**,
* et bien d'autres encore.

Par exemple :

* La température de la pièce atteint 30 degrés → une alerte rouge s'allume sur le tableau de bord.
* Le capteur de lumière détecte l'obscurité → le message « La pièce a peut-être besoin de lumière » apparaît.

Tu suis tout **en direct**, avec **des cases et des jauges colorées**.

***

![](../assets/image-75.png){ loading=lazy }

**2. L'onglet Alarmes**

> C'est l'endroit où tu dis : « Si la carte remarque quelque chose, préviens-moi. »

C'est toi qui fixes les règles :

* **« Préviens-moi si l'humidité descend sous 20 % »**,
* **« Allume une lumière rouge si un mouvement est détecté »**,
* **« Envoie un e-mail si la température atteint 35° »**, par exemple.

Quand une alarme se déclenche :

* une notification apparaît sur le tableau de bord,
* tu peux recevoir un e-mail,
* et ta carte peut même lancer une action.

Autrement dit, le système **réfléchit et réagit à ta place**.

***

![](../assets/image-76.png){ loading=lazy }

**3. L'onglet Appareils**

> C'est la liste de tes cartes Pinoo.

Si tu as plusieurs cartes, elles apparaissent toutes ici.

* Tu peux **donner un nom** à chacune (« Capteur du salon », « Carte du balcon »…)
* Tu peux voir l'état de la connexion (en ligne ou déconnectée ?)
* Quels capteurs sont branchés, que mesurent-ils ? Tout est listé ici.

Pour ajouter un nouvel appareil :

* va dans l'onglet Appareils,
* clique sur « Ajouter un appareil »,
* donne-lui un nom et entre les informations de connexion.<br>
  Et c'est prêt !

***

![](../assets/image-77.png){ loading=lazy }

**4. Rule Chains (chaînes de règles)**

> Cette partie est le **cerveau caché** du système.

Ici, tu construis des **chaînes de règles intelligentes**.

Par exemple, tu peux créer cette logique :

1. Le capteur d'humidité est-il descendu sous 20 % ?
2. Oui → créer une alarme
3. En même temps → démarrer la pompe de l'appareil
4. Ensuite → envoyer l'alarme au tableau de bord
5. Et → envoyer un e-mail

Tu crées ces règles **par glisser-déposer**.<br>
Pas besoin d'écrire du code !<br>
Tu vois chaque étape sous forme de cases.<br>
En quelque sorte, tu construis un **système d'automatisation intelligent**.

***

**Comment tout cela s'assemble-t-il ?**

1. Ta **carte Pinoo** mesure les données.
2. Ces données sont envoyées à **iot.pinoo.io**.
3. Le **tableau de bord** te montre tout en direct.
4. Les **alarmes** te préviennent dans les situations que tu as choisies.
5. Dans l'**onglet Appareils**, tu vois l'état de chaque appareil.
6. Grâce aux **Rule Chains**, tu automatises tout.

***

**Exemple de projet**

> Imaginons que tu travailles dans une serre.<br>
> Il y a un **capteur d'humidité** dans la terre,<br>
> et un **capteur de température** à l'intérieur de la serre.

Le système que tu as construit fait ceci :

* Quand l'humidité descend sous 25 % → alarme → la pompe s'allume
* Quand la température atteint 35 degrés → alarme → le ventilateur se met en marche
* Tout cela s'affiche sur le tableau de bord
* En même temps, tu reçois une notification

Et toi, tu surveilles tout ce système simplement **depuis iot.pinoo.io.**

***

**Conclusion**

**iot.pinoo.io** est un super centre de contrôle conçu pour que tu puisses **connecter ta carte Pinoo à Internet**,<br>
**collecter des données**,<br>
**créer des automatismes** et<br>
**tout gérer depuis un seul endroit**.
