---
icon: material/puzzle
---

# 2. Premier code avec des blocs

La façon la plus simple de coder, ce sont les **blocs**. Tu fais glisser des blocs et tu les empiles comme des pièces de puzzle : c'est ainsi que tu dis à la carte ce qu'elle doit faire. Pas besoin de taper une seule lettre ! Si tu as déjà utilisé Scratch, ces blocs te sembleront très familiers.

Dans cette étape, nous allons faire clignoter les deux lumières de la carte comme une **voiture de police**. :police_car:

<figure class="pinoo-video-dosya" markdown="0">
  <video controls preload="metadata" poster="../assets/video/studio-ilk-kod.jpg">
    <source src="../assets/video/studio-ilk-kod.mp4" type="video/mp4">
  </video>
  <figcaption>La vidéo de cette étape</figcaption>
</figure>

## Où allons-nous empiler les blocs ?

Tu as deux possibilités. Les blocs sont les mêmes dans les deux :

<div class="grid cards" markdown>

-   :material-web:{ .lg } **pinoocode.com**

    S'ouvre dans ton navigateur, **rien à installer**. Ouvre-le avec Chrome ou Edge.

    [:octicons-arrow-right-24: pinoocode.com](https://pinoocode.com){ target="_blank" }

-   :material-monitor-arrow-down:{ .lg } **Application Pinoo Studio**

    Pinoo Studio, installé sur ton ordinateur. Il fonctionne aussi sans Internet.

    [:octicons-arrow-right-24: Télécharger Pinoo Studio](https://pinoo.io/pages/pinoo-studio){ target="_blank" }

</div>

Nous avons testé les étapes de cette page avec l'application **Pinoo Studio**. Sur pinoocode.com, les blocs et les étapes sont les mêmes.

!!! note "À propos des captures d'écran"

    Les captures d'écran de cette page montrent Pinoo Studio en turc. Pour passer l'application en français, utilise le menu de langue de l'éditeur. Les noms des boutons dans ta langue peuvent être un peu différents de ceux écrits ici.

## Ouvrir l'éditeur

<div class="pinoo-steps" markdown>

### Choisis ta carte

Ouvre Pinoo Studio (ou va sur [pinoocode.com](https://pinoocode.com){ target="_blank" }). Clique sur **Pinoo ESP32** parmi les cartes.

### Ouvre les Blocs Verticaux

Clique sur l'onglet **Blocs Verticaux** en haut, puis sur le bouton **Lancer l'Éditeur** à droite.

![L'onglet Blocs Verticaux et le bouton Lancer l'Éditeur sur la page Pinoo ESP32](assets/studio-dikey-bloklar.png){ .ekran loading=lazy }

</div>

## Il y a deux modes : le Mode direct et le Mode de téléchargement

La barre du haut de l'éditeur a deux boutons, **Mode direct** et **Mode de téléchargement**. Ils fonctionnent différemment :

| | :material-cable-data: Mode direct | :material-upload: Mode de téléchargement |
| --- | --- | --- |
| **Comment ça marche ?** | Les blocs arrivent sur la carte **immédiatement**. Tu cliques sur un bloc, la carte l'exécute tout de suite. | Tous les blocs sont **transformés en code** puis **téléversés** sur la carte. |
| **Faut-il l'ordinateur ?** | **Oui.** Si le câble est débranché, la carte s'arrête. | **Non.** Une fois le téléversement terminé, tu peux débrancher le câble et la carte continue de fonctionner (si elle a une source d'alimentation). |
| **À quoi ça sert ?** | Essayer, explorer, jouer avec le personnage à l'écran (lutin). | Les projets qui fonctionnent tout seuls : un robot, une lampe intelligente, une alarme... |
| **Préparation** | Le **Logiciel de la carte** est téléversé une fois sur la carte (voir plus bas). | Aucune préparation. |

Dans ce guide, nous utiliserons le **Mode de téléchargement**, car ton projet reste alors dans ta carte. Clique sur **Mode de téléchargement** dans la barre du haut :

![L'éditeur Pinoo Studio en Mode de téléchargement](assets/studio-editor-program.png){ .ekran loading=lazy }

L'éditeur a trois parties :

* **Les catégories à gauche :** des boutons de couleur comme Contrôle, LED et buzzer, Capteurs. Clique sur l'un d'eux pour voir les blocs de ce groupe.
* **Les blocs au milieu :** les blocs de la catégorie choisie. Tu les fais glisser d'ici et tu les déposes à droite.
* **L'espace de travail à droite :** la zone vide où tu construis ton programme.

??? info "Si tu veux utiliser le Mode direct : le Logiciel de la carte"

    En Mode direct, la carte fait tourner un logiciel spécial qui écoute les commandes de l'ordinateur. Tu dois téléverser ce logiciel une fois sur la carte :

    1. Clique sur **Mode direct** dans la barre du haut.
    2. Appuie sur le bouton **Téléverser le logiciel de la carte** et attends la fin.

    Si tu téléverses **un autre code** sur la carte (avec le Mode de téléchargement ou l'Arduino IDE), ce logiciel est effacé. Quand tu reviens au Mode direct, tu dois téléverser à nouveau le Logiciel de la carte.

## Brancher ta carte

<div class="pinoo-steps" markdown>

### Branche le câble

Branche ta carte à l'ordinateur avec le câble micro-USB. La petite lumière rouge sur la carte doit s'allumer.

### Se connecter au tableau

Clique sur le bouton :material-link-variant: **Se connecter au tableau** dans la barre du haut. Dans la fenêtre qui s'ouvre, ta carte apparaît sous **Nom de l'appareil** (un nom comme `COM20` sous Windows). Appuie sur le bouton **Connecter** à côté.

Quand tu vois « Connecté », appuie sur **Aller à l'éditeur** pour revenir à l'éditeur.

</div>

!!! tip "La liste est vide ?"

    Appuie d'abord sur le bouton **Actualiser** en bas de la fenêtre. Si elle est toujours vide, ton ordinateur ne reconnaît peut-être pas la carte : il faut installer le pilote USB de la carte (CP210x). La page **Blocs Verticaux** de Pinoo Studio contient un lien pour télécharger le pilote. Les détails sont dans la [section « Le menu Port est vide » de l'étape 5](connect.md#portu-sec). Vérifie aussi que ton câble **peut transférer des données**.

## Empiler les blocs

Construisons maintenant notre programme. Nous appelons les deux lumières de la carte **Gauche** et **Droite**. Quand l'une est rouge, l'autre sera bleue, puis elles échangeront.

Une fois terminé, ton programme ressemblera à ceci :

![Le programme de gyrophare dans Pinoo Studio](assets/studio-polis-isigi-program.png){ .ekran loading=lazy }

!!! warning "Choisir une couleur ne suffit pas, il faut allumer la lumière"

    Le bloc **Régler la couleur de la LED RVB intégrée** ne fait que **préparer** la couleur. Pour que la lumière s'allume dans cette couleur, tu dois ajouter ensuite le bloc **LED RVB allumer**. Si tu oublies ce bloc, le téléversement réussit, mais les lumières ne s'allument jamais.

Construisons-le étape par étape :

<div class="pinoo-steps" markdown>

### Le bloc de départ

Clique sur **Blocs généraux** à gauche. Fais glisser le bloc **Télécharger sur le tableau Pinoo** et dépose-le dans l'espace de travail. Ton programme commence ici.

### Répéter indéfiniment

Clique sur **Contrôle**. Fais glisser le bloc **répéter indéfiniment** et accroche-le sous **Télécharger sur le tableau Pinoo**. Les blocs s'assemblent tout seuls quand ils se rapprochent.

### Les blocs de couleur

Clique sur **LED et buzzer**. Dépose le bloc **Régler la couleur de la LED RVB intégrée** à l'intérieur de **répéter indéfiniment**. **Gauche** est choisi dans la liste et la couleur est **rouge** ; laisse comme ça.

Ajoute un deuxième bloc identique et accroche-le sous le premier. Cette fois, choisis **Droite** dans la liste. Pour mettre la couleur en bleu, clique sur la case de couleur et fais glisser le curseur **Couleur** du haut vers la droite, jusqu'à environ **65**.

### Allumer les lumières

Dans **LED et buzzer**, ajoute le bloc **LED RVB allumer** sous les deux blocs de couleur. C'est ce bloc qui envoie les couleurs préparées aux lumières.

### Attendre

Dans **Contrôle**, ajoute le bloc **attendre secondes** et remplace le `1` à l'intérieur par `0.5`.

### Échanger

Fais un clic droit sur le premier bloc de couleur et choisis **Dupliquer**. Tous les blocs en dessous sont copiés aussi. Accroche la copie sous le bloc d'attente. Inverse les couleurs de la copie : **Gauche bleu**, **Droite rouge**.

</div>

!!! info "Le curseur de couleur"

    Le curseur **Couleur** va de 0 à 100 : **0 rouge**, environ **17 jaune**, **33 vert**, **65 bleu**, **80 violet**. Si tu fais glisser le curseur **Luminosité** vers la gauche, la lumière s'assombrit comme si elle s'éteignait.

## Téléverser sur la carte

Appuie sur le bouton :material-upload: **Télécharger le code** dans la barre du haut. Une fenêtre indiquant le téléversement s'ouvre. Pinoo Studio transforme d'abord tes blocs en code, puis l'envoie à la carte. Cela peut prendre 1 à 2 minutes.

Quand tu vois **Installation réussie**, appuie sur **D'accord**. Si tu veux, tu peux ouvrir le **Terminal** en bas pour voir les détails du téléversement.

## Que doit-il se passer ?

Les deux lumières de ta carte doivent clignoter **rouge-bleu, bleu-rouge**. Comme une voiture de police ! :police_car: :red_circle: :blue_circle:

Maintenant, si tu débranches le câble et que tu branches la carte sur une source d'alimentation (une batterie externe par exemple), les lumières clignotent toujours. C'est la force du Mode de téléchargement : le programme est maintenant dans ta carte.

Bravo, tu as fait ton premier programme en blocs ! :partying_face:

## Apprendre en expérimentant

??? example "Expérience 1 : d'autres couleurs"

    Choisis du vert, du jaune ou du violet dans les cases de couleur. Téléverse à nouveau le code et regarde le résultat.

??? example "Expérience 2 : plus vite, plus lentement"

    Change le nombre `0.5` dans les blocs **attendre secondes**. `0.1` fait clignoter très vite, `2` garde chaque couleur 2 secondes.

??? example "Expérience 3 : la face cachée du code"

    Clique sur l'onglet **C++** en haut de l'éditeur. Tu verras que tes blocs se transforment en réalité en ce texte ! Dans le code, le bloc **LED RVB allumer** correspond à la ligne `show()`. Si tu veux passer des blocs au code texte, tu peux continuer à partir de [l'étape 4](install.md).

## Un problème ?

??? question "J'ai appuyé sur Télécharger le code mais le téléversement n'a pas commencé"

    Vérifie d'abord que tu as connecté la carte avec **Se connecter au tableau**. Si la connexion a été perdue, débranche le câble, rebranche-le et reconnecte-toi.

??? question "Le téléversement s'est arrêté en cours de route ou a affiché une erreur"

    La carte n'est peut-être pas passée en mode de réception du code. Appuie de nouveau sur **Télécharger le code** et, dès que le téléversement commence, maintiens enfoncé le bouton **BOOT** de la carte ; relâche-le quand la progression démarre.

??? question "L'installation a réussi, mais la lumière ne s'allume pas"

    La cause la plus fréquente : le bloc **LED RVB allumer** manque. Les blocs de couleur préparent seulement la lumière, ils ne l'allument pas. Vérifie qu'il y a un bloc **LED RVB allumer** sous chaque paire de blocs de couleur.

    Vérifie aussi que **Télécharger sur le tableau Pinoo** est tout en haut et que les autres blocs y sont accrochés. Les blocs isolés ne sont pas envoyés à la carte. Si ça ne s'allume toujours pas, appuie une fois sur le bouton **EN** de la carte.

[:material-arrow-right-circle: Étape suivante : 3. Premier module avec des blocs](blocks-module.md){ .md-button .md-button--primary }
