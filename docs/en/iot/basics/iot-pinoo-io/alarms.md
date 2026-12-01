---
icon: material/alarm-light
---

# What Is an Alarm? How Do You Create One?

## What Is an Alarm?

An alarm is a warning that describes something unusual, or a specific condition, happening in a device, an asset or a system. Alarms automate watching and monitoring, so problems can be spotted early and handled quickly. When certain limit values are crossed or certain conditions come true, alarms can be created and users can be notified.

### **So how do you create one?**

- :material-arrow-right-circle: [What Is a Rule Chain? How Do You Create One?](rule-chains.md)

We covered how to create a rule chain in our rule chain guide. First, you need to have created a rule chain.

Once you've created the rule chain,

let's open our rule chain.

![](../../assets/image-98.png){ loading=lazy }

First, let's drag a **script** (code) node onto the screen.

A screen like the one in the picture will appear.

In this example, we'll use the code from our [Sending SMS](../../../esp32/iot-projects/phone-notifications.md) guide.

You can find more details in that guide.

![](../../assets/image-100.png){ loading=lazy }

We filled in the Script node as shown in the picture.

Here, the **return** statement stands for the answer the code gives back,

and the **msg** object lets us reach the variables of our connected devices (in our example guides we used the isikSiddeti and hareketVar variables).

With _**msg.hareketVar**_ we reach the value stored when motion is detected, and with **== true** we check that the answer is positive, meaning that motion really was detected.

With **;** we tell the Script node that our code is finished.

Let's press the Add button to create the script node.

![](../../assets/image-99.png){ loading=lazy }
![](../../assets/image-101.png){ loading=lazy }

You should get a view like the one in the picture.

Now let's connect the input node to the script node as shown in the picture.

The input node handles the data coming from the devices.

![](../../assets/20250713-1314-28-9296582-ezgif-com-video-to-gif-converter.gif){ loading=lazy }

Now let's find the node we need to create an alarm.

![](../../assets/image-102.png){ loading=lazy }

Search for "alarm" in the search box, then drag the "create alarm" node onto the screen.

![](../../assets/image-103.png)

You'll see a screen like this.

Here, let's give our node a name. "Motion Alarm" would be a good choice.

![](../../assets/image-104.png)

When we scroll down, the **"Alarm type"** field appears. It sets the **name of the alarm**, and **"Alarm severity"** sets **how important the alarm is**.

From most to least important, the alarm severities are Critical, Major, Minor, Warning and Indeterminate.

![](../../assets/image-105.png){ loading=lazy }
![](../../assets/image-106.png){ loading=lazy }

We named our alarm Motion Detected.

Let's press the Add button to add our node.

Let's connect the alarm node we added to our script node, as shown below.

![](../../assets/20250713-1402-14-9823945-ezgif-com-video-to-gif-converter.gif){ loading=lazy }

Press the check mark in the bottom right to save the rule chain.

And that's it: we've set up the system that will create the alarm.

When an alarm is created, you can see your alarms on the Alarms page.

![](../../assets/image-107.png){ loading=lazy }

Alarms that are created also reach you as notifications.
