---
icon: material/puzzle
---

# 4. Premier code avec Pinoo Studio

La façon la plus simple de coder, ce sont les **blocs**. Tu fais glisser les blocs et tu les assembles comme des pièces de puzzle. Dans cette étape, nous allons faire **une LED qui s'allume quand tu appuies sur un bouton**.

## Branche les modules

!!! warning "Coupe l'alimentation pendant que tu branches les modules"
    Le plus sûr est de couper l'alimentation de la carte avant de brancher ou de retirer des modules.

* Branche le **module bouton sur le port 3**.
* Branche le **module LED sur le port 4**.

```mermaid
flowchart LR
  B["Bouton<br/>Port 3"] -- "appuyé ?" --> E["Pinoo Pi<br/>décide"]
  E -- "allumer / éteindre" --> L["LED<br/>Port 4"]
```

## L'idée du programme

La carte va poser sans arrêt cette question : **« Est-ce qu'on appuie sur le bouton ? »**

* Si **oui** : allumer la LED.
* Si **non** : éteindre la LED.

Pour ça, nous utilisons un bloc **si ... alors ... sinon**.

## Assemble les blocs

<div class="pinoo-steps" markdown>

### Ouvre Pinoo Studio

Ouvre **Pinoo Studio** depuis le bureau de Pinoo OS ou depuis l'écran Pinoo Welcome. Sur l'écran des cartes, choisis **Pinoo Pi Hat**, passe à l'onglet **Dikey Bloklar** (blocs verticaux) et clique sur **Editörü Başlat** (démarrer l'éditeur). L'éditeur se connecte tout seul à la carte via le Raspberry Pi : pas besoin de choisir un port, de brancher un câble USB ni d'installer un pilote.

![Pinoo Studio, carte Pinoo Pi Hat : onglet Blocs verticaux et bouton Démarrer l'éditeur](../assets/pi-studio-dikey-bloklar.png){ width="560" loading=lazy }

### Bloc de départ

Dans le groupe **Olaylar** (Événements), glisse le bloc **🏴 tıklandığında** (quand le drapeau vert est cliqué) dans la zone de travail. Le programme démarre de ce bloc quand tu cliques sur le drapeau vert.

### Répéter indéfiniment

Accroche le bloc **sürekli tekrarla** (répéter indéfiniment) sous le bloc **tıklandığında**. Place un bloc **eğer ... ise ... değilse** (si ... alors ... sinon) à l'intérieur. Utilise la zone de recherche à gauche pour trouver les blocs.

### La question : est-ce qu'on appuie sur le bouton ?

Dans l'espace à côté de **eğer** (si), mets un bloc **=**. Dans sa case de gauche, mets le bloc **Buton Kapı [3] Değeri Oku** (lire le bouton) et règle le port sur **3**. Dans la case de droite, écris `1`.

### Allume et éteins la LED

À l'intérieur de **eğer**, mets le bloc **LED Kapı [4] Değeri [1] Ayarla** (régler la LED) : port **4**, valeur **1**. À l'intérieur de **değilse** (sinon), mets un deuxième bloc pareil, avec la valeur **0**.

![Le programme terminé dans Pinoo Studio : drapeau vert, répéter indéfiniment, si bouton = 1 alors LED 1, sinon LED 0](../assets/pi-studio-program.png){ width="700" loading=lazy }

### Téléverse

Téléverse le code sur la carte. Pinoo Studio transforme les blocs en code et l'envoie à la Pinoo Pi.

</div>

!!! info "Que veulent dire 1 et 0 ?"
    Les cartes disent **1** et **0** au lieu de « allumé » et « éteint ». Quand on appuie sur le bouton, il dit **1**. Si tu donnes **1** à la LED, elle s'allume ; si tu lui donnes **0**, elle s'éteint.

## Que doit-il se passer ?

Quand tu appuies sur le bouton, la LED doit **s'allumer**, et quand tu le relâches, elle doit **s'éteindre**. :bulb:

Si tu passes à la vue **code** dans Pinoo Studio, tu verras que les blocs se transforment en fait en code écrit. À l'étape suivante, nous ferons la même chose de cette façon, en écrivant.

Bravo, tu as fait ton premier programme en blocs avec la Pinoo Pi ! :partying_face:

[:material-arrow-right-circle: Étape suivante : 5. Premier code avec l'Arduino IDE](first-code-arduino.md){ .md-button .md-button--primary }
