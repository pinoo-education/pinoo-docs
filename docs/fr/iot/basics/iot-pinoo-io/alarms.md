---
icon: material/alarm-light
---

# Qu'est-ce qu'une alarme ? Comment la créer ?

## Qu'est-ce qu'une alarme ?

Une alarme est un avertissement qui signale une situation anormale ou une condition précise dans un appareil, un objet ou un système. Les alarmes automatisent la surveillance : elles permettent de repérer les problèmes tôt et de réagir vite. Quand une valeur dépasse un seuil choisi ou qu'une condition définie se produit, des alarmes peuvent être créées et les utilisateurs peuvent être prévenus.

### **Alors, comment la créer ?**

- :material-arrow-right-circle: [Qu'est-ce qu'une Rule Chain ? Comment la créer ?](rule-chains.md)

Nous avons vu comment créer une rule chain dans notre guide sur les Rule Chains. Tu dois d'abord avoir créé une rule chain.

Une fois la rule chain créée,

ouvrons notre rule chain.

![](../../assets/image-98.png){ loading=lazy }

D'abord, faisons glisser sur l'écran un nœud **script**, c'est-à-dire un nœud de code.

Un écran comme celui de l'image va apparaître.

Dans cet exemple, nous allons utiliser le code de notre guide [Envoyer un SMS](../../../esp32/iot-projects/phone-notifications.md).

Tu trouveras plus de détails dans ce guide.

![](../../assets/image-100.png){ loading=lazy }

Nous avons rempli le nœud Script comme sur l'image.

Ici, l'instruction **return** représente l'information que le code donne comme réponse,

et l'objet **msg** nous permet d'accéder aux variables de nos appareils connectés (dans nos guides d'exemple, nous avons utilisé les variables isikSiddeti et hareketVar).

Avec _**msg.hareketVar**_, on accède à la valeur enregistrée quand un mouvement est détecté, et avec **== true**, on vérifie que la réponse est positive, c'est-à-dire qu'un mouvement a vraiment été détecté.

Avec **;**, on dit au nœud Script que notre code est terminé.

Appuyons sur le bouton Add pour créer le nœud script.

![](../../assets/image-99.png){ loading=lazy }
![](../../assets/image-101.png){ loading=lazy }

Tu dois obtenir un écran comme celui-ci.

Maintenant, relions le nœud input au nœud script comme sur l'image.

Le nœud input traite les données qui viennent des appareils.

![](../../assets/20250713-1314-28-9296582-ezgif-com-video-to-gif-converter.gif){ loading=lazy }

Maintenant, trouvons le nœud dont nous avons besoin pour créer une alarme.

![](../../assets/image-102.png){ loading=lazy }

Après avoir cherché « alarm » dans la zone de recherche, faisons glisser le nœud « create alarm ».

![](../../assets/image-103.png)

Un écran comme celui-ci va s'ouvrir.

Donnons un nom à notre nœud. « Alarme mouvement » conviendra bien.

![](../../assets/image-104.png)

En descendant, tu verras la partie **« Alarm type »**, qui indique **le nom de l'alarme**, et **« Alarm severity »**, qui indique **le niveau d'importance de l'alarme**.

Les niveaux d'importance des alarmes sont, dans l'ordre : Critique (Critical), Majeur (Major), Mineur (Minor), Avertissement (Warning) et Indéterminé (Indeterminate).

![](../../assets/image-105.png){ loading=lazy }
![](../../assets/image-106.png){ loading=lazy }

Nous avons appelé notre alarme « Mouvement détecté ».

Appuyons sur le bouton Add pour ajouter notre nœud.

Relions le nœud d'alarme que nous venons d'ajouter à notre nœud script, comme ci-dessous.

![](../../assets/20250713-1402-14-9823945-ezgif-com-video-to-gif-converter.gif){ loading=lazy }

Pour enregistrer la rule chain, appuie sur la coche en bas à droite.

Et voilà, nous avons mis en place le système qui va créer l'alarme.

Quand une alarme se déclenche, tu peux voir tes alarmes sur la page Alarms.

![](../../assets/image-107.png){ loading=lazy }

Les alarmes déclenchées t'arrivent aussi sous forme de notifications.
