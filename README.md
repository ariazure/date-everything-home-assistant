<p align="center">
  <img src="assets/banner.png" alt="Icons of an HVAC fan, dishwasher, washer, dryer, thermostat and light bulb with hearts, speech bubbles and pink sunglasses, under the title D.A.T.E. your appliances! Unofficial fan-made kit for Home Assistant." width="100%">
</p>

<h1 align="center">D.A.T.E. your appliances!</h1>

<p align="center">
  Make your real appliances talk like their <a href="https://store.steampowered.com/app/2201320/"><b><i>Date Everything!</i></b></a> characters.<br>
  No Dateviators required. <img src="assets/sunglasses.svg" width="20" alt="pink sunglasses">
</p>

<p align="center">
  <a href="https://www.home-assistant.io/"><img src="https://img.shields.io/badge/Home%20Assistant-blueprints-41BDF5?logo=homeassistant&logoColor=white" alt="Home Assistant blueprints"></a>
  <a href="https://store.steampowered.com/app/2201320/"><img src="https://img.shields.io/badge/fan%20project-Date%20Everything!-b48cff" alt="Fan project for Date Everything!"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-ff5c93" alt="MIT license"></a>
  <a href="https://www.reddit.com/user/AriAzure/"><img src="https://img.shields.io/badge/made%20by-u%2FAriAzure-FF4500?logo=reddit&logoColor=white" alt="Made by u/AriAzure"></a>
</p>

<p align="center">
  <a href="#step-0-get-home-assistant-skip-if-you-have-it"><b>Get started</b></a> ·
  <a href="#step-3-add-the-characters"><b>Add the characters</b></a> ·
  <a href="#connect-your-speakers"><b>HomePod and Nest speakers</b></a> ·
  <a href="#what-it-costs"><b>What it costs</b></a> ·
  <a href="#questions"><b>Questions</b></a> ·
  <a href="#made-by"><b>Made by</b></a>
</p>

> [!NOTE]
> **Unofficial fan project.** I'm not affiliated with, endorsed by, or connected to Sassy Chap Games, Team17 or *Date Everything!* in any way. I'm just a fan who wanted their dishwasher to flirt back. All characters, voices and names belong to their owners.

## What's new (December 2026)

- **Samsung now charges for the SmartThings API.** Home Assistant's SmartThings connection needs a paid plan ($4.99/month) since December 15, 2026. I switched my appliances to [**LocalThings**](#samsung-appliances-localthings-free), which is free and stays on your home Wi-Fi.
- **I switched to Apple HomePods.** My Nest speakers are gone, and so is most of Google. Only my Nest thermostat and cameras are still in Google Home. There are full steps for [HomePods](#apple-homepod) and for [Nest speakers](#google-nest-speakers).
- **The blueprints work with both kinds of setup.** They understand LocalThings and SmartThings, and HomePods and Nest speakers. HomePods start a clip about 3 seconds late, which used to make one line cut off another. That's fixed.
- **New options:** Lux can react to Siri and the Apple Home app, and Hector only talks while his fan is running unless you say otherwise.
- **Cleaning the washer is quiet now.** Washford used to say the laundry was done after a Self Clean. With LocalThings they stay silent for it.

**Already using this kit?** See [Updating from an older version](#updating-from-an-older-version).

## Meet the cast

| | Character | Your device | What they say |
|:---:|---|---|---|
| <img src="assets/dishy.svg" width="72" alt="Dishwasher icon"> | **Dishy** | Dishwasher | An intro and a start line when a wash starts, the Lime Dawn line when the door pops open to dry, a victory line when it's done |
| <img src="assets/washford.svg" width="72" alt="Washing machine icon"> | **Washford** | Washer | Start lines (heavy loads, cold water and delayed starts get their own), washing and spinning lines, finished lines |
| <img src="assets/drysdale.svg" width="72" alt="Dryer icon"> | **Drysdale** | Dryer | Start, cooling down, wrinkle care, finished. And he and Washford **talk to each other** when the wet clothes move over. |
| <img src="assets/hector.svg" width="72" alt="HVAC fan icon"> | **Hector** | Range hood | Fan on and off, smoky kitchen, air cleared, filter full, filter cleaned. He can also ask to be turned on when it gets smoky. |
| <img src="assets/airyn.svg" width="72" alt="Thermostat icon"> | **Airyn** | Thermostat | Heat/cool switches, too dry or humid, offline and back, filter reminders. Kept quiet on purpose. |
| <img src="assets/lux.svg" width="72" alt="Light bulb icon"> | **Lux** | Lights | On, off, brighter, dimmer, and complaints when a light is offline. You pick what sets them off: Siri and Apple Home, Google or Alexa voice commands, or everything. |

Every character has an on/off switch for each kind of line, stays quiet at night (you pick the hours, with a later start on weekends), and picks a random line each time.

**See it in action:** watch Dishy, Hector, Airyn and Washford talk in [my post on r/DateEverything](https://www.reddit.com/r/DateEverything/comments/1x8lg1o/now_i_get_to_date_my_appliances_no_dateviators/)!

## How it works

The appliances don't talk themselves. **Home Assistant**, a free smart home manager app, does the talking:

1. Your smart appliances already know what they're doing ("cycle started", "door opened", "filter full").
2. Home Assistant connects to them, either straight over your Wi-Fi or through the brand's app, so it hears every update in one place.
3. When something happens, a rule in Home Assistant picks a matching voice line and plays it on your smart speaker in that room.

This kit gives you those rules (as Home Assistant "blueprints", which are fill-in-the-blanks automations) and a tool to make the voice clips.

## What you need

- **Smart appliances that already work in their own app.** I use Samsung appliances and a **Google Nest** thermostat. If you can see your dishwasher's cycle in its app, you're probably good. Other brands can work too, they just weren't tested.
- **A smart speaker.** **Apple HomePod** (what I use now) and **Google Nest / Google Home** speakers (what I used before) both have full steps below. **Apple TV**, **Sonos**, Chromecast speakers and most other speakers that can connect to Home Assistant should work too. (Sorry, Alexa fans: **Amazon Echo speakers don't work.** Amazon doesn't let Home Assistant play your own sound clips on them.)
- **Home Assistant**, the free app that ties it all together. Don't have it yet? Step 0 walks you through it.
- **A computer** (Mac, Windows or Linux) for about 15 minutes to make the voice clips.

## What it costs

The kit and Home Assistant itself are **free**. Some of the connections to your devices aren't:

| What | Cost | Who needs it |
|---|---|---|
| **LocalThings** | **Free** | Samsung appliances (Dishy, Washford, Drysdale, Hector). This is what I use. |
| **Samsung SmartThings API** | **$4.99/month** plus tax ([Samsung's plans](https://developer.smartthings.com/smartthingsapi)). It used to be free. | Samsung appliances, only if LocalThings doesn't work with yours |
| **Music Assistant** | **Free** | Apple HomePods |
| **Google Nest Device Access** | **$5 one time**, paid to Google ([details](https://www.home-assistant.io/integrations/nest/)) | Google Nest thermostats (Airyn) |
| **Home Assistant Cloud** | **$6.50/month** or $65/year, 31-day free trial ([pricing](https://www.nabucasa.com/pricing/)) | Only if you want Lux to react to "Hey Google" or Alexa voice commands. Siri doesn't need it. Optional, and it supports the Home Assistant project. |
| **A box to run Home Assistant on** | About **$199** for a Home Assistant Green, or free on a computer you already have | Everyone who doesn't have Home Assistant yet (see Step 0) |

**About the SmartThings fee:** the SmartThings *app* is still free. What costs money is letting Home Assistant read your appliances through Samsung's cloud. Without a paid plan, that connection [stopped working on December 15, 2026](https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942). LocalThings skips Samsung's cloud and talks to the appliances over your own Wi-Fi.

## Step 0: Get Home Assistant (skip if you have it)

Home Assistant is a free app that runs on a computer that stays on at home all the time, like your Wi-Fi router does. That's what talks to your appliances and speakers, so it has to live in your house and stay on.

### Pick how you want to run it

You don't need to build anything. Pick whichever sounds easiest for you:

**Option 1: Buy the ready-made box (easiest, no tech skills)**
[**Home Assistant Green**](https://www.home-assistant.io/green/) is a little box made by the Home Assistant team with everything already installed. It's about **$199 USD**. In the box: the hub, a power plug and a network cable.
- Plug it into power, plug the cable into your internet router, and wait. That's the whole setup. ([Setup guide](https://support.nabucasa.com/hc/articles/24737667232413))
- Where to buy: the [Home Assistant Green page](https://www.home-assistant.io/green/) lists official stores for your country (in the US: Amazon, ameriDroid, Seeed Studio, CloudFree and others).

**Option 2: Use a computer you already have (free)**
Home Assistant can run inside a free program on a **Windows PC** or **Mac**, a bit like an app in its own window. The catch: that computer has to **stay on and awake all the time**, or your characters go quiet. Good for trying it out, or if you have a desktop that's always on.
- [Windows guide](https://www.home-assistant.io/installation/windows)
- [Mac guide](https://www.home-assistant.io/installation/macos)

**Option 3: You already have a home server or NAS (Synology, Unraid and so on)**
Most of them can run Home Assistant too. [Guide for other systems](https://www.home-assistant.io/installation/alternative)

**Option 4: For tinkerers**
A **Raspberry Pi 4 or 5** ([guide](https://www.home-assistant.io/installation/raspberrypi)), or an old laptop or mini PC turned into a dedicated Home Assistant box ([guide](https://www.home-assistant.io/installation/generic-x86-64)). Cheaper if you already own the hardware, but you'll be copying Home Assistant onto a memory card or drive yourself.

Not sure? **Get the Green.** Every option is also on the [official installation page](https://www.home-assistant.io/installation/).

### Set it up

1. Wait about 5 to 20 minutes after plugging it in (the first start is slow).
2. On a phone or computer on the **same Wi-Fi**, open **http://homeassistant.local:8123** in your web browser. You can also get the **Home Assistant** app for [iPhone](https://apps.apple.com/app/home-assistant/id1099568401) or [Android](https://play.google.com/store/apps/details?id=io.homeassistant.companion.android), which finds it for you.
3. Click **Create my smart home**, make an account (just for your house, it doesn't leave your home), and set your location.
4. Home Assistant shows devices it already found on your Wi-Fi. Add the ones you want.

### Connect your appliances

In Home Assistant, a connection to another app or brand is called an **integration**. You add each one like this: **Settings** (bottom left) > **Devices & services** > **Add integration** (bottom right) > type the brand name > follow the steps. Often it already shows up at the top under **Discovered**, and you only click **Add**.

| You have | Add this integration | Notes |
|---|---|---|
| Samsung dishwasher, washer, dryer or range hood (Dishy, Washford, Drysdale, Hector) | **LocalThings** | Free. [Steps below](#samsung-appliances-localthings-free). |
| Google Nest thermostat (Airyn) | **Google Nest** | The trickiest one. Google charges a one-time **$5** fee and makes you set up a "developer" project. Follow the [official Nest guide](https://www.home-assistant.io/integrations/nest/) step by step, it takes about 30 minutes. |
| Ecobee, Honeywell or other thermostat (Airyn) | Search the brand name | Most popular thermostats have one. |
| Smart lights (Lux) | Search the brand name (Philips Hue, Lutron, TP-Link Kasa, and so on) | If your lights already work with Apple Home, Google Home or Alexa, there's usually one. |

#### Samsung appliances: LocalThings (free)

[**LocalThings**](https://github.com/mbillow/localthings) is a free, open-source integration made by a volunteer. It works with most Samsung appliances from about 2022 and later, and some older ones.

1. Set up each appliance in Samsung's free **SmartThings app** first, if you haven't yet. That's what puts it on your Wi-Fi. **Leave it in the app afterwards.** If you remove an appliance from SmartThings, it forgets your Wi-Fi.
2. Install [**HACS**](https://hacs.xyz/docs/use/), the free store for community integrations, if you don't have it.
3. In **HACS**, search for **LocalThings**, click **Download**, then restart Home Assistant (**Settings > System**, power button at the top right).
4. Find the appliance's **IP address** (it looks like `192.168.1.50`). Your router's app or web page lists every device with its address. While you're there, **reserve** that address for the appliance so it doesn't change later.
5. In Home Assistant: **Settings > Devices & services > Add integration > LocalThings**, and type in the IP address.
6. Repeat step 5 for each appliance.

If it says the appliance needs a token or a certificate, or it can't connect, look at the [LocalThings guide](https://github.com/mbillow/localthings#readme). Some older models need extra steps.

<details>
<summary><b>I'd rather pay for SmartThings</b></summary>

That works too, the blueprints understand both. You need Samsung's paid **Developer** plan ([$4.99/month](https://developer.smartthings.com/smartthingsapi)), then add the **SmartThings** integration in Home Assistant and follow the [official guide](https://www.home-assistant.io/integrations/smartthings/). Samsung doesn't sell the plan in every country.
</details>

<details>
<summary><b>I'm moving from SmartThings to LocalThings. What changes?</b></summary>

Some sensors have new names. Open each character's automation and pick the new ones:

| Character | In SmartThings | In LocalThings |
|---|---|---|
| Dishy, Washford, Drysdale | Machine state | **Machine state** |
| Dishy, Washford, Drysdale | Job state | **Progress** |
| Dishy | Completion time | **Estimated finish** (LocalThings also has a "Completion time", but that's a number of minutes and won't work) |
| Hector | Air quality | **Clean level** |
| Hector | PM2.5 health concern | **PM2.5 air quality** |

The words inside the sensors changed too (`run` became `active`, for example). The blueprints handle that for you. If you made your own automations, check them.
</details>

### Connect your speakers

#### Apple HomePod

Home Assistant can't play your own sound clips on a HomePod by itself. **Music Assistant**, a free add-on for it, can. It sends the clips over AirPlay.

1. **Let your network play to the HomePod.** On your iPhone, open the **Home** app, tap **...** > **Home Settings** > **Speakers & TV**, and pick **Everyone on the same network** (or **Everyone**). With "Only people sharing this home", the characters stay silent. Don't set a password.
2. **Install Music Assistant.** In Home Assistant go to **Settings > Apps** (called "Add-ons" in older versions), find **Music Assistant** in the store, install it and press **Start**. No Apps page? Then your Home Assistant runs in Docker, so follow the [Music Assistant guide](https://www.music-assistant.io/installation/).
3. **Open Music Assistant** and finish its short setup. You don't need to add any music service.
4. **Check that your HomePods are there.** Look under **Settings > Players** in Music Assistant. They show up on their own. If they don't, make sure the **AirPlay** provider is on, and that Home Assistant and the HomePods are on the same network (not a guest Wi-Fi). If one says **Pairing required**, press **Start setup**.
5. **Connect it to Home Assistant.** Go to **Settings > Devices & services**. **Music Assistant** shows up under **Discovered**, so click **Add**. If not, add it like any other integration.
6. **Fix the volume.** In Music Assistant, open each HomePod's settings and find **Announcements**. By default it makes announcements louder than your normal volume. Pick **Do not adjust volume** if you don't want to jump out of your skin.
7. **Put each speaker in its room.** In Home Assistant, open the speaker under **Settings > Devices & services > Music Assistant** and set its **Area**. Lux uses that to find the right room.
8. **Test it.** In Home Assistant open **Media**, pick the HomePod at the bottom right, and play any clip (you'll have some after Step 2 below).

Good to know:

- When you fill in a character, pick the HomePod that comes from **Music Assistant**. The same HomePod can show up twice if you also use Home Assistant's **Apple TV** integration, and that copy isn't the one you want.
- A **stereo pair** is one speaker. If an **Apple TV** plays its sound through HomePods, pick the Apple TV's Music Assistant speaker instead.
- HomePods take about 3 seconds to start. That's normal.
- Keep Music Assistant **up to date**. Recent versions fixed problems with playing to newer HomePod software.

#### Google Nest speakers

This is what I used before the HomePods. It's quicker to set up, and you don't need Music Assistant.

1. **Set the speaker up in the Google Home app** first, on the same Wi-Fi as Home Assistant.
2. In Home Assistant go to **Settings > Devices & services**. **Google Cast** usually shows up under **Discovered**, so click **Add**. If not, click **Add integration** and search for **Google Cast**. All your Nest, Google Home and Chromecast speakers come in at once.
3. **Put each speaker in its room.** Click the speaker and set its **Area**. Lux uses that to find the right room.
4. **Check the address.** Go to **Settings > System > Network** and look at the **Home Assistant URL** for your local network. Nest speakers can't open `homeassistant.local` addresses. If you hear the "connected" sound and then nothing, change it to your Home Assistant's IP address, like `http://192.168.1.20:8123`, and reserve that address in your router.
5. **Test it.** In Home Assistant open **Media**, pick the speaker at the bottom right, and play any clip (you'll have some after Step 2 below).

When you fill in a character, pick the speaker that comes from **Google Cast**. The volume is whatever the speaker is set to.

#### Other speakers

| You have | Add this integration | Notes |
|---|---|---|
| Sonos | **Sonos** | Usually discovered on its own. |
| Apple TV and other AirPlay speakers | **Music Assistant** | Same steps as the HomePod. An Apple TV asks you to pair it with a code. |
| Amazon Echo | Not supported | Amazon blocks custom sound clips on Echo speakers. Use any other speaker for the characters. |

### Voice commands (for Lux)

Lux can react when you ask for the lights. For that, the voice assistant has to control your lights *through* Home Assistant.

**Siri and Apple Home (free):**

1. In Home Assistant: **Settings > Devices & services > Add integration > HomeKit Bridge**, and pick **Light** (and **Switch** if you want).
2. A code shows up under **Notifications**. On your iPhone, open the **Home** app, tap **+** > **Add Accessory**, and scan it. ([Guide](https://www.home-assistant.io/integrations/homekit/))
3. If your lights were already in Apple Home, remove the old copies. Otherwise Siri may use those, and Lux won't notice.
4. In the Lux settings, set **Who makes Lux talk** to **Only Siri and the Apple Home app**. Home Assistant can't tell a Siri command from a tap in the Home app, so Lux reacts to both.

**"Hey Google" or Alexa:** the easy way is **Home Assistant Cloud** (a paid subscription that also supports the project): **Settings > Home Assistant Cloud**, sign up, then turn on **Google Assistant** or **Alexa**. ([Guide](https://www.nabucasa.com/config/google_assistant/)) In the Lux settings, pick **Only Google or Alexa voice commands** and fill in the user ID.

**No voice assistant?** Pick **Voice, Siri, the apps and automations** and Lux talks when you use the Home Assistant app.

### Check that it worked

Go to **Settings > Devices & services > Devices** and click your dishwasher (or washer, range hood, thermostat). You should see things like **Machine state** and **Progress** (called **Job state** in SmartThings) changing when you run it. If you see those, you're ready for Step 1.

## Step 1: Make the voice clips

The clips aren't in this repo because the voices belong to the game and its voice actors. Instead there's a list of exactly where each line starts and stops in these "All Voice Lines" videos by [**illblux2748**](https://www.youtube.com/channel/UCNfvgU0e7OwQipFRsy32lyQ) on YouTube, and a tool that cuts them out for you:

| Character | Voiced by | Video |
|---|---|---|
| Dishy | Eric Bauza | [Watch on YouTube](https://youtu.be/ZjMNDCZjNKE) |
| Washford | David Sobolov | [Watch on YouTube](https://youtu.be/zZ9o5hCB8lw) |
| Drysdale | Neil Newbon | [Watch on YouTube](https://youtu.be/uRDZY6H8508) |
| Hector | Christian Navarro | [Watch on YouTube](https://youtu.be/v_IfG6CpSd0) |
| Airyn | Mary Elizabeth McGlynn | [Watch on YouTube](https://youtu.be/_MCr0tZJPkE) |
| Lux | Michael Lorz | [Watch on YouTube](https://youtu.be/uc6YdoorwGk) |

This step uses a few typed commands. You don't need to know any coding: copy each gray box, paste it, press **Enter**, and wait for it to finish. Every gray box on this page has a copy button in its top right corner.

**Where you type them:**
- **Mac:** the **Terminal** app. Press **Command + Space**, type `Terminal`, press **Enter**.
- **Windows:** **PowerShell**. Click Start, type `PowerShell`, press **Enter**.

**1. Install the free tools** (one time only). They're well-known, safe programs: one saves a video's sound, one cuts audio.

On a **Mac**, first install [Homebrew](https://brew.sh) (copy the one line on its home page into Terminal and follow what it says), then paste:

```
brew install ffmpeg yt-dlp
```

On **Windows**, paste this, then close PowerShell and open it again:

```
winget install ffmpeg yt-dlp.yt-dlp Python.Python.3.12
```

**2. Download this kit.** At the top of this page, click the green **Code** button, then **Download ZIP**. Open the ZIP so you get a folder called `date-everything-home-assistant-main`, and leave it in your **Downloads** folder.

**3. Go into that folder** in Terminal / PowerShell by pasting:

```
cd ~/Downloads/date-everything-home-assistant-main
```

**4. Save the sound from the videos.** This puts them in a new `downloads` folder inside the kit. It takes a few minutes.

```
yt-dlp -x -o "downloads/%(id)s.%(ext)s" https://youtu.be/ZjMNDCZjNKE https://youtu.be/zZ9o5hCB8lw https://youtu.be/uRDZY6H8508 https://youtu.be/v_IfG6CpSd0 https://youtu.be/_MCr0tZJPkE https://youtu.be/uc6YdoorwGk
```

Only want some characters? Delete the other characters' links from the line before pressing Enter (the table above shows which link is who). Please keep the clips for your own home.

**5. Cut the voice lines.** On a **Mac**:

```
python3 tools/make_clips.py downloads
```

On **Windows**:

```
python tools/make_clips.py downloads
```

You'll see each clip's name scroll by. When it says **Done**, there's a new `date_everything` folder inside the kit with 172 short voice clips, all at the same volume.

<details>
<summary>Only want some characters, or a clip sounds cut off?</summary>

- Only some characters: add `--only` and their names, for example `python3 tools/make_clips.py downloads --only dishy,lux`. Names: `dishy`, `washford`, `drysdale`, `duo` (Washford and Drysdale talking together), `hector`, `airyn`, `lux`.
- A clip starts a hair late or cuts off a word: run it again with `--shift -0.05` (or `--shift 0.05`) at the end.

</details>

## Step 2: Put the clips in Home Assistant

1. In Home Assistant, open **Media** in the sidebar, then **My media**.
2. Click **Create folder** (the folder icon) and name it `date_everything`.
3. Open the folder, click **Upload**, and select all the MP3s from the `date_everything` folder you made.
4. Play one on your speaker: pick the speaker at the bottom right of the **Media** page, then click a clip. If you hear it, the hard part is over. If not, go back to [Connect your speakers](#connect-your-speakers).

## Step 3: Add the characters

Click a button to add that character's blueprint to your Home Assistant:

| | Character | Add it |
|:---:|---|---|
| <img src="assets/dishy.svg" width="48" alt=""> | **Dishy** | [![Import Dishy](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fariazure%2Fdate-everything-home-assistant%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fdishy.yaml) |
| <img src="assets/washford.svg" width="48" alt=""> | **Washford & Drysdale** | [![Import Washford and Drysdale](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fariazure%2Fdate-everything-home-assistant%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fwashford_drysdale.yaml) |
| <img src="assets/hector.svg" width="48" alt=""> | **Hector** | [![Import Hector](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fariazure%2Fdate-everything-home-assistant%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fhector.yaml) |
| <img src="assets/airyn.svg" width="48" alt=""> | **Airyn** | [![Import Airyn](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fariazure%2Fdate-everything-home-assistant%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fairyn.yaml) |
| <img src="assets/lux.svg" width="48" alt=""> | **Lux** | [![Import Lux](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fariazure%2Fdate-everything-home-assistant%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flux.yaml) |

The buttons don't work for you? In Home Assistant go to **Settings > Automations & scenes > Blueprints > Import blueprint** and paste the link to the file in [`blueprints/automation`](blueprints/automation).

Then for each one:

1. Go to **Settings > Automations & scenes > Blueprints**, click the character, and you get a new automation to fill in.
2. Pick your appliance's sensors and your speaker. For Samsung appliances, the sensors are called **Machine state** and **Progress** in LocalThings, or **Machine state** and **Job state** in SmartThings. The text under each field says which one it wants.
3. Look through **Options** and turn off anything you don't want. The **Voice lines** section lists which clips play when. You can delete or add file names there.
4. **Save.** Now run your dishwasher (or turn on your range hood) and listen.

### Notes per character

- **Dishy:** add the finish time sensor too, or he can't say the Lime Dawn line when the door opens. It's **Estimated finish** in LocalThings and **Completion time** in SmartThings. He starts talking a minute into the wash, because the dishwasher can name the wrong cycle at first. Pre Blast stays silent once you add the finish time or the **Cycle** select. Self Clean needs the **Cycle** select. LocalThings shows cycles as codes (`90` is Pre Blast on mine), and yours may differ. If Home Assistant restarts mid-wash, that wash is quiet.
- **Washford & Drysdale:** the "handoff" duo plays when the dryer starts within 90 minutes of the washer finishing. If both run at once, they flirt. With LocalThings, add **Delay end** (washer) and **Wrinkle prevent active** (dryer) for the delayed start and wrinkle care lines. With LocalThings, Washford stays silent while the drum cleans itself. SmartThings doesn't say when a cycle is a cleaning one, so there you may still hear them. If you start the dryer within 90 minutes of a cleaning cycle, the handoff can still play.
- **Hector:** the smoky-air lines need the range hood's air quality sensors (**Clean level** and **PM2.5 air quality** in LocalThings). Without them he only talks for fan on/off and running long. He stays quiet about smoke while the fan is off, unless you turn on **Ask to be turned on when it's smoky**.
- **Airyn:** for filter reminders, create a **Date** helper (Settings > Devices & services > Helpers > Create helper > Date and/or time, date only) and set it to when you last changed the filter. Add a **Button** helper too, and press it after each new filter. She stays quiet while the thermostat is off or in Eco mode.
- **Lux:** they talk on the speaker in the light's room. That's the speaker in the same area, or a speaker with the room's name in its name ("Living Room speaker"). **Who makes Lux talk** decides what sets them off, see [Voice commands](#voice-commands-for-lux). With **Only Google or Alexa voice commands**, add the user ID (the field explains where to find it).

### Updating from an older version

1. Go to **Settings > Automations & scenes > Blueprints**. For each character, open the **three dots** menu and pick **Re-import blueprint**. Your clips and settings stay.
2. Open each character's automation once and look through the settings. If you moved to LocalThings or to HomePods, pick the new sensors and speakers there.
3. **Save.**

Two things work differently now: Hector no longer asks to be turned on unless you switch that on, and Airyn is also quiet while the thermostat is off.

## My setup now

In case it helps to see what a working house looks like:

- **Appliances:** Samsung dishwasher, washer, dryer and range hood, all through **LocalThings**. No Samsung API plan.
- **Speakers:** Apple HomePods, through **Music Assistant**. No Google speakers left.
- **Thermostat:** a Google Nest, through the **Google Nest** integration. The thermostat and my cameras are the only things still in Google Home.
- **Who talks where:** Dishy and Hector in the kitchen, Washford and Drysdale in the kitchen and the basement, Airyn in the living room, and Lux in whichever room the light is in.

My own automations started as these blueprints and grew from there, so they're not exactly the same.

## How the clips were made

Each video is up to 50 minutes of lines back to back. Speech recognition found where every line starts and ends, each cut was nudged into the quiet gap between lines, and every finished clip was transcribed again to check it. Those start and end times are what's in [`clips/cutlist.csv`](clips/cutlist.csv). `make_clips.py` cuts at those times, evens out the volume so every character is equally loud, and adds a tiny pause before and after each line.

I left out the dating, spicy and insulting lines, so the house stays family-friendly(ish). Lux still curses.

## Questions

<details>
<summary><b>Does this cost anything?</b></summary>

The kit and Home Assistant are free. So are LocalThings (for Samsung appliances) and Music Assistant (for HomePods). Samsung's SmartThings API plan, Google's one-time Nest fee, the optional Home Assistant Cloud and a box to run it on cost money. See [What it costs](#what-it-costs) for the full list.
</details>

<details>
<summary><b>My appliances suddenly went quiet in December 2026. Why?</b></summary>

If they were connected through SmartThings, that's Samsung's new fee. Home Assistant's SmartThings connection needs a paid plan since December 15, 2026. Switch to [LocalThings](#samsung-appliances-localthings-free) (free) or pay for the plan.
</details>

<details>
<summary><b>I hear nothing on my HomePod. What do I check?</b></summary>

1. In the Home app, **Speakers & TV** access has to be **Everyone on the same network** or **Everyone**.
2. The character has to use the HomePod from **Music Assistant**, not the one from the Apple TV integration.
3. Play a clip from **Media** in Home Assistant. If that works, the speaker is fine, so check the character's quiet hours and sensors.
4. Update Music Assistant.
</details>

<details>
<summary><b>Do I need to get rid of Google like you did?</b></summary>

No. Nest speakers still work with this kit, and you can mix them with HomePods.
</details>

<details>
<summary><b>My appliances aren't Samsung. Will it work?</b></summary>

Maybe. The laundry and dishwasher characters expect the machine state and progress that Samsung appliances report. Hector works with any range hood or fan that Home Assistant can see (the smoky-air lines need air quality sensors). Airyn works with most thermostats, and Lux with almost any smart light.
</details>

<details>
<summary><b>Can I use my Alexa / Amazon Echo?</b></summary>

Sorry, no. Amazon doesn't let Home Assistant play your own sound clips on Echo speakers. Apple HomePod, Google Nest, Sonos and most other speakers work.
</details>

<details>
<summary><b>Will they talk at 3 in the morning?</b></summary>

No. Each character has quiet hours you set yourself, with a later start on weekends. By default they talk from 9 AM (11 AM on weekends) until 3 AM.
</details>

<details>
<summary><b>Can I pick which lines they say?</b></summary>

Yes. Every character has a **Voice lines** section listing the clip file names for each moment. Delete the ones you don't like, or move a line to a different moment. The full list of clips is in <a href="clips/cutlist.csv">clips/cutlist.csv</a>.
</details>

<details>
<summary><b>Why aren't the voice clips included?</b></summary>

They belong to the game and its voice actors, so the kit only shares the timestamps and a tool that cuts them from the YouTube videos for your own use.
</details>

## Credits

- [***Date Everything!***](https://store.steampowered.com/app/2201320/) is made by **Sassy Chap Games** and published by **Team17**. This is an unofficial fan project: I'm not affiliated with, endorsed by or sponsored by Sassy Chap Games or Team17. All character voices belong to the game and its wonderful voice cast. Go play it!
- Voice line videos: [**illblux2748**](https://www.youtube.com/channel/UCNfvgU0e7OwQipFRsy32lyQ) on YouTube. Thank you!
- Icons: [Material Design Icons](https://pictogrammers.com/library/mdi/) by the [Pictogrammers](https://pictogrammers.com/) community, used under the [Apache License 2.0](assets/mdi/LICENSE). It's the same open-source icon set Home Assistant uses.
- Banner fonts: [Crayonest](https://www.dafont.com/crayonest.font) by Maulana Creative, [KG She Persisted](https://www.kimberlygeswein.com) by Kimberly Geswein and [Bugbear](https://www.1001freefonts.com/bugbear.font) by Hanoded, the same fonts the game uses, all free for personal use. The font files aren't included in this repo.

## Made by

**Ari Azure** (Ari Barmore-Genc).

- Reddit: [u/AriAzure](https://www.reddit.com/user/AriAzure/)
- GitHub: [ariazure](https://github.com/ariazure)
- Everything else: [linktr.ee/ariazure](https://linktr.ee/ariazure)

Questions or ideas? [Open an issue](https://github.com/ariazure/date-everything-home-assistant/issues) here, comment on [the Reddit post](https://www.reddit.com/r/DateEverything/comments/1x8lg1o/now_i_get_to_date_my_appliances_no_dateviators/) or message me on Reddit.

The code and blueprints in this repo are MIT licensed (see [LICENSE](LICENSE)). That covers the code only, not the game's audio.
