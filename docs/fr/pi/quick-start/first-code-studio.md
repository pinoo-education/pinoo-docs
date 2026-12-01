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

Ouvre **Pinoo Studio** depuis le bureau de Pinoo OS ou depuis l'écran Pinoo Welcome. Choisis **Pinoo Pi** parmi les cartes et ouvre l'éditeur de blocs.

### Répéter indéfiniment

Pose le bloc **répéter indéfiniment** dans la zone de travail. Place un bloc **si ... alors ... sinon** à l'intérieur.

### La question : est-ce qu'on appuie sur le bouton ?

Dans l'espace à côté de **si**, mets un bloc **=**. Dans sa case de gauche, mets le bloc **lire le bouton** et règle le port sur **3**. Dans la case de droite, écris `1`.

### Allume et éteins la LED

À l'intérieur de **si**, mets le bloc **allumer la LED**, avec le port **4** et la valeur **1**. À l'intérieur de **sinon**, mets un deuxième bloc pareil, avec la valeur **0**.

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
