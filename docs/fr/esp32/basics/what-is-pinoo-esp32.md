---
icon: material/information-outline
---

# Qu'est-ce que la carte Pinoo ESP32 ?

![Carte Pinoo ESP32 (Shield V1.2)](../assets/pinoo-esp32-v1-2.png){ width="563" loading=lazy }

### **Qu'est-ce que la carte Pinoo ESP32 ?**

La **Pinoo ESP32** est une carte de développement qui permet de réaliser facilement des projets avec des capteurs, des moteurs, des écrans et d'autres modules. Elle est construite autour d'un **microcontrôleur ESP32** qui gère le Wi-Fi et le Bluetooth. Cette carte convient particulièrement aux **cours de programmation et aux projets IoT**.

***

### **Caractéristiques générales :**

* **Microcontrôleur ESP32** (avec Wi-Fi + Bluetooth)
* Programmation par USB (Arduino IDE, Pinoo Studio, etc.)
* 10 ports de connexion (type RJ11)
* Régulation 5V et gestion de l'alimentation intégrée
* Prise en charge de l'I2C (pour l'écran LCD, etc.)
* Capteurs et modules prêts à l'emploi (grâce aux ports de couleur)

***

### **Les ports**

La carte a **10 ports**. Ils sont de différents types : numérique, analogique et I2C :

* **Ports 1 à 4 :** numériques (modules comme la LED, le bouton ou le capteur de mouvement). Les modules à deux signaux, comme le capteur à ultrasons, se branchent sur le port 3, 4, 6, 7 ou 8.
* **Ports 5 et 9 :** des ports qui peuvent seulement lire (modules comme le bouton, le capteur de lumière ou le potentiomètre).
* **Ports 6 à 8 :** à la fois numériques et analogiques.
* **Port 10 :** I2C (écran LCD).

Tu trouveras à quelle broche chaque port est relié, et sur quel port brancher chaque module, sur la page [Plan de la carte Pinoo ESP32](board-map.md).
