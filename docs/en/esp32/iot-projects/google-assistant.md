---
icon: material/google-assistant
---

# Controlling Pinoo with Google Assistant

## Pinoo Relay Control with Google Assistant

***

### Let's Understand the Project

In this activity, our goal is to:

turn a **relay** connected to our Pinoo ESP32 board on and off<br>
with a **Google Assistant** command<br>
**over the internet (through IFTTT)**

You can think of it like this:

> You say “Hey Google, activate relay” → Google passes it to IFTTT →<br>
> IFTTT sends a command to the Pinoo board through iot.pinoo.io →<br>
> The relay turns on

***

### 🔧 What You Need

* A smartphone (with Google Assistant installed)
* An IFTTT account
* An iot.pinoo.io account
* A relay module and a Pinoo ESP32 board

!!! info "Prepare the board first"
    Your board must have the code from the [Let's Make Things Smart with Pinoo!](smart-objects.md) page uploaded. That code listens for the `roleKontrol` command, and this is exactly the command Google Assistant will send.
* An active internet connection

***

### 1. Creating a Command on IFTTT

#### Go to the IFTTT website → [https://ifttt.com](https://ifttt.com)

Log in to your account or create a new one.

#### The "If This" Part: Google Assistant

1. Click the “**Create**” button
2. Press the “**If This**” part
3. Type "**Google Assistant**" in the search box → select it
4. Choose **Activate scene** as the trigger

#### 🎙 Creating the scene:

* **Scene name**: `relay`<br>
  (We'll call it by saying “Hey Google, activate relay” to the Assistant)
* Leave the other fields empty
* Press the **Create trigger** button

***

### The "Then That" Part: Webhook (Sending a Command to Pinoo)

1. Type **webhooks** in the search box
2. Click the “**Make a web request**” button

#### Fill in the fields like this:

* **URL**:

```
https://iot.pinoo.io/api/plugins/rpc/twoway/<device-id>
```

You're about to learn how to get the `<device-id>` part!

* **Method**: `POST`
* **Content Type**: `application/json`
* **Body**:

```json
{
  "method": "roleKontrol",
  "params": true
}
```

This sends a command named `"roleKontrol"` to our board, and `"true"` **turns the relay on**.

***

### 2. Getting the Device ID and the JWT Token

#### What Is a Device ID?

The device ID is a unique identifier given to each device on the IoT platform. It is used to make communication and management between devices easier. It also lets the device be recognized securely and makes sure the system talks to the right device.

#### What Is a JWT Token?

A JWT (JSON Web Token) is a security key used for user authorization. It is usually received from the server after you log in, and it is used in HTTP requests for actions that need permission. While this token confirms who the user is, it also guarantees that the data sent is complete and correct.

#### To get the device ID:

1. Log in to [https://iot.pinoo.io](https://iot.pinoo.io)
2. Go to the **Devices** tab in the left menu
3. Click your board with the relay
4. On the page that opens, click the "**Copy device ID**" button
5. **Paste this ID in place of `<device-id>` in the IFTTT Webhook URL**

***

#### To get the JWT token:

1. On iot.pinoo.io, click the profile icon at the top right
2. Press the "**Copy JWT Token**" button
3. On the Webhook screen in IFTTT, write this in the **Additional Headers** box:

```
Authorization: Bearer PASTE_YOUR_COPIED_TOKEN_HERE
```

!!! warning "The JWT token expires"
    The JWT token you copy from iot.pinoo.io stops working after some time; you can see when it expires on the profile page, next to the token. When it expires, the Google Assistant command won't work. Then copy a new token and update the **Additional Headers** box in IFTTT.

***

### 3. Save and Test the Command

1. After filling in all the details on the Webhook screen:<br>
   → Click the **Create action** button<br>
   → Then **Continue**<br>
   → And finally **Finish**

🎉 Your first applet is done!

***

### 4. A Second Applet to Turn the Relay Off

Repeat the steps above **exactly**, with only this difference:

#### Scene Name:

```
relay off
```

#### Body part:

```json
{
  "method": "roleKontrol",
  "params": false
}
```

With this command, you **turn the relay off**.

***

### 5. Pair with the Google Home App

1. Download the **Google Home** app to your phone
2. Log in with your Google account
3. In the settings, find the **option to link IFTTT** (in the Devices section)
4. Link your IFTTT account to your Google account
5. Test the voice commands

***

### What Can I Do Now?

You can say this to Google Assistant:

* 👉 **“Hey Google, activate relay”** → Relay ON
* 👉 **“Hey Google, activate relay off”** → Relay OFF

🎉 Now you control a lamp, a fan or a motor at home **just with your voice**!

***

### Safety Note

* If you control a 220V device through the relay, use an **isolated relay module**
* Work with an expert on the wiring
* Don't share the token in your webhook connections with anyone
