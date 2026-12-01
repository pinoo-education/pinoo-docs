---
icon: material/toy-brick-plus-outline
---

# 3. Premier module avec des blocs

Tu as allumé les lumières de ta carte avec des blocs. Maintenant, nous allons **brancher des modules sur la carte** : une LED et un bouton. Quand tu appuies sur le bouton, la LED s'allume ; quand tu le relâches, elle s'éteint.

<figure class="pinoo-video-dosya" markdown="0">
  <video controls preload="metadata" poster="../assets/video/studio-ilk-modul.jpg">
    <source src="../assets/video/studio-ilk-modul.mp4" type="video/mp4">
  </video>
  <figcaption>La vidéo de cette étape</figcaption>
</figure>

## Comment brancher un module ?

Chaque module a un câble. Les deux bouts du câble ressemblent à une prise de câble téléphonique.

1. Branche un bout du câble sur le **module** et l'autre sur un **port de la carte**.
2. Le petit clip au bout ne rentre que dans un sens. Pousse jusqu'à entendre un **« clic »**.
3. Pour le retirer, appuie sur le clip, puis tire. Ne tire pas de force sur le câble.

!!! warning "Débranche le câble de la carte pendant que tu branches les modules"

    Le plus sûr est de débrancher le câble USB de la carte avant de brancher ou de retirer des modules. Rebranche le câble une fois terminé.

## Branchements

<div class="grid" markdown>

<div markdown>

**Ce qu'il te faut**

* Module LED
* Module bouton
* 2 câbles de module

**Branchements**

* Branche le module LED sur le **port 1**.
* Branche le module bouton sur le **port 2**.

</div>

```mermaid
flowchart LR
  B["Module bouton"] -- câble --> K2["Port 2"]
  K1["Port 1"] -- câble --> L["Module LED"]
  subgraph P["Pinoo ESP32"]
    K1
    K2
  end
```

</div>

## L'idée du programme

La carte va se poser sans arrêt une question : **« Le bouton est-il appuyé ? »**

* Si **oui** : allumer la LED.
* Si **non** : éteindre la LED.

Nous le faisons avec un bloc **si... alors... sinon**. Dans la vie de tous les jours, on raisonne aussi comme ça : *S'il pleut, prends un parapluie, sinon ne le prends pas.*

Une fois terminé, ton programme ressemblera à ceci :

![Le programme LED et bouton dans Pinoo Studio](assets/studio-butonlu-led-program.png){ .ekran loading=lazy }

!!! info "Que veulent dire 1 et 0 ?"

    Les cartes disent **1** et **0** au lieu de « allumé » et « éteint ». Quand le bouton est appuyé, il dit **1** ; sinon, il dit **0**. Donne **1** à la LED et elle s'allume, donne-lui **0** et elle s'éteint.

## Empiler les blocs

Le **Mode de téléchargement** doit être sélectionné dans l'éditeur. Pour effacer le programme précédent, tu peux faire glisser les blocs de l'espace de travail vers la liste de blocs à gauche.

<div class="pinoo-steps" markdown>

### Départ et répétition

Place **Télécharger sur le tableau Pinoo** depuis **Blocs généraux**, et dessous **répéter indéfiniment** depuis **Contrôle**.

### Si... sinon

Depuis **Contrôle**, dépose le bloc **si ... alors ... sinon** à l'intérieur de **répéter indéfiniment**.

### La question : le bouton est-il appuyé ?

Depuis **Opérateurs**, dépose le bloc vert **=** dans l'emplacement hexagonal à côté de **si**.

Depuis **Capteurs**, dépose le bloc **Lire la valeur du port du bouton** dans la case de gauche de **=**. Dans la liste du bloc, choisis le port **2**. Efface le `50` dans la case de droite de **=** et écris `1`.

### Allumer la LED

Depuis **Led et Buzzer**, dépose le bloc **Définir la valeur du port LED** dans la première ouverture de **si**. Il arrive avec le port **1** ; choisis **1** dans la liste **Valeur**.

### Éteindre la LED

Dépose un deuxième bloc identique dans l'ouverture de **sinon**. Laisse le port **1** et la valeur **0**.

### Téléverser

Vérifie que la carte est connectée (**Se connecter au tableau**) et appuie sur **Télécharger le code**. Quand tu vois **Installation réussie**, appuie sur **D'accord**.

</div>

## Que doit-il se passer ?

Quand tu appuies sur le bouton, la LED doit **s'allumer**, et quand tu le relâches, elle doit **s'éteindre**. :bulb:

Bravo ! Tu as fait un programme qui **perçoit** le monde autour de la carte (le bouton) et qui y **réagit** (la LED). Tous les robots et les appareils intelligents fonctionnent comme ça.

## Teste-toi

??? example "Mission 1 : inverser"

    Modifie le programme pour que la LED soit allumée normalement et s'éteigne quand tu appuies sur le bouton.

    ??? tip "Indice"

        Échange les valeurs dans **si** et **sinon** : `0` à la place de `1`, et `1` à la place de `0`.

??? example "Mission 2 : jouer avec le numéro de port"

    Branche le module LED sur le **port 3**. Que dois-tu changer dans le programme ?

    ??? tip "Indice"

        Mets `3` comme numéro de port dans les blocs **Définir la valeur du port LED**.

??? example "Mission 3 : ajouter un buzzer"

    Si tu as un module buzzer, branche-le sur le **port 4**. Avec le bloc **Régler la valeur du port du buzzer** de **Led et Buzzer**, fais sonner le buzzer en même temps que la LED quand tu appuies sur le bouton.

## Et ensuite ?

<div class="grid cards" markdown>

-   :material-keyboard-outline:{ .lg } **Le code texte**

    ***

    Si tu es à l'aise avec les blocs, passe au niveau suivant : contrôle ta carte en écrivant du code dans l'Arduino IDE.

    [:octicons-arrow-right-24: 4. Installer l'Arduino IDE](install.md)

-   :material-toy-brick-outline:{ .lg } **Les autres modules**

    ***

    Lumière, son, distance, température... Apprends à utiliser chaque module.

    [:octicons-arrow-right-24: Utiliser les modules](../modules/led.md)

-   :material-map-outline:{ .lg } **Les ports**

    ***

    Quel module va sur quel port, et que veulent dire les couleurs des ports ?

    [:octicons-arrow-right-24: Plan de la carte Pinoo ESP32](../basics/board-map.md)

</div>
