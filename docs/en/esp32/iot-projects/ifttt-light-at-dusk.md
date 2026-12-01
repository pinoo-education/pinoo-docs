---
icon: material/weather-night
---

# Turn On the Lamp When It Gets Dark! What Is IFTTT?

![](../assets/image-20.png){ loading=lazy }

## What Is IFTTT?

### The “If This Happens → Do That” System

#### What IFTTT stands for:

**"If This Then That"**, in other words **“If this happens, do that”**.

It's an automation system.<br>
That means when something happens, it does something else **without you lifting a finger**.

***

### What Is IFTTT For?

It does some of the things you do every day **automatically, for you.**<br>
And it **connects** different apps to each other.

#### Examples:

* **“If it's rainy → Send a notification to my phone”**
* **“When I post a photo on Instagram → Back it up to Google Drive automatically”**
* **“When it's 22:00 → Turn off the light and turn my phone's sound down”**

It automates the things you would do, using **rules set in advance**.

***

### Where Is IFTTT Used?

| Area                           | Example                                                          |
| ------------------------------ | ---------------------------------------------------------------- |
| **Smart Home**                 | Lights turn on when motion is detected                           |
| **Security**                   | An email is sent when the door opens                             |
| **Social Media**               | A photo posted on Instagram is backed up to Google Drive         |
| **Farming**                    | Automatic watering starts when the soil dries out                |
| **IoT (Internet of Things)**   | An action is done when a Pinoo ESP32 sensor sends data           |

***

## So How Does IFTTT Work?

### What Is an Applet?

The automations you make on IFTTT are called **"applets"**.<br>
So every "if this happens → do that" rule is a **mini program.**

An applet has these two parts:

#### 1. If This:

A **trigger event** happens<br>
Example: The temperature sensor went above 30°C

![](../assets/image-89.png){ loading=lazy }

#### 2. Then That:

The **action** to do when this event happens<br>
Example: My phone gets a “It's hot!” notification

![](../assets/image-90.png){ loading=lazy }

***

## Using IFTTT with the Pinoo Board

### How Does the Pinoo ESP32 Join In?

Your Pinoo board gets data from sensors and can **pass this data to IFTTT.**<br>
This way, IFTTT can also send commands to your board.

#### What Can You Do with Pinoo + IFTTT?

| Project              | Description                                     |
| -------------------- | ----------------------------------------------- |
| **Smart Lamp**       | Turn the lamp on/off with a signal from IFTTT   |
| **Security System**  | Send an email when the door opens               |
| **Weather Tracking** | Send a notification when humidity drops         |
| **Burglar Alarm**    | Make the phone ring when motion is detected     |

***

### Why Do You Need IFTTT Pro?

With the free version, you can only create a limited number of applets.<br>
But to work with **special devices like Pinoo**<br>
and to use **Webhooks** (your own connection points),<br>
**you need IFTTT Pro.**

With Pro:

* You can make your own API requests
* You can send and receive sensor data
* You can create more automations

***

## What Do You Gain with IFTTT?

Automation → you don't forget things, the system does them for you<br>
Saving time → no need to check things by hand<br>
Integration → devices talk to each other<br>
Remote control → you can manage your devices from anywhere in the world

You can find example projects below.

- :material-arrow-right-circle: [Let's Say 'Hey Google, Turn On the Lamp'! Controlling Pinoo with Google Assistant](google-assistant.md)

- :material-arrow-right-circle: [Let's Send a Message from Pinoo to a Phone!](phone-notifications.md)
