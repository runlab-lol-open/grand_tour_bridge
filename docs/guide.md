# GrandTourBridge user guide

[Back to the README](../README.md) | [繁體中文](guide.zh-TW.md) | English

Ride *Tour de France 2025* on your indoor trainer instead of a gamepad.

GrandTourBridge (called "the Bridge" below) is a free Windows program that sits
beside the game *Tour de France 2025* (PC, Steam). It connects your smart
trainer over Bluetooth or ANT+, or your power meter over Bluetooth, hands your
real watts to your rider in the game, can steer for you, and saves every ride
as a FIT file you can upload to the training site you use.

> **Unofficial.** This is a fan project. It is not made, endorsed or
> supported by Cyanide, Nacon, Amaury Sport Organisation (A.S.O.) or Société du
> Tour de France. "Tour de France" is their trademark. You need your own copy
> of *Tour de France 2025* bought on Steam.

**Version:** 0.9.0-beta.26 (beta). Please read [Known limits](#known-limits)
and [Why Windows or your antivirus may warn you](#why-windows-or-your-antivirus-may-warn-you)
before you install.

## Contents

- [What it does](#what-it-does)
- [Our principles](#our-principles)
- [What you need](#what-you-need)
- [Before you install: make sure the game works](#before-you-install-make-sure-the-game-works)
- [Install](#install)
- [Your first ride](#your-first-ride)
- [How much power AI difficulty 1.0 takes](#how-much-power-ai-difficulty-10-takes)
- [Where your rides are saved](#where-your-rides-are-saved)
- [Known limits](#known-limits)
- [Why Windows or your antivirus may warn you](#why-windows-or-your-antivirus-may-warn-you)
- [Troubleshooting](#troubleshooting)
- [Reporting a problem](#reporting-a-problem)
- [Let your AI agent help](#let-your-ai-agent-help)
- [Uninstall](#uninstall)
- [Licence and third-party software](#licence-and-third-party-software)

## What it does

- **Your pedalling moves your rider.** The watts measured by your trainer or
  power meter become your rider's power in the game.
- **sim road.** With a smart trainer, the resistance follows the slope, road
  surface, wind and drafting in the game by itself, so climbs feel like climbs.
  You only choose the trainer that sends your power; **RESISTANCE** uses the
  same trainer automatically. There is no separate mode to switch on.
  How it feels depends on your trainer; if slopes feel too light or too heavy,
  change **SLOPE FEEL**.
- **Normally no gamepad.** The Bridge panel takes you through stage choice and
  start, and shows the ride summary by itself after the finish. Complete
  the game's first-time setup with a controller of your choice first. For the
  few later screens that only accept a controller, use
  your own controller or the panel's on-screen controller
  (see [ViGEmBus](#the-optional-virtual-controller-vigembus)).
- **Auto steering.** Turn it on and the Bridge keeps your rider on the road so
  you can just pedal.
- **AI difficulty.** Slow the other riders down (1.0 is the game's own pace,
  lower values make them ride at that share of their power), so a rider of any
  level can race the full peloton. Time trials keep the game's own pacing.
  See [how much power AI difficulty 1.0 takes](#how-much-power-ai-difficulty-10-takes).
- **102 stages.** The stages and one-day races in the game's offline Quick
  Ride list, including individual and team time trials. Stage 82 needs a game
  DLC and is not in the Bridge's stage list.
- **A heads-up display** over the game: power, speed, slope, distance left, a
  route map and the stage profile, in metric or imperial units.
- **Every ride saved as FIT** on your own PC, with virtual GPS (once you have
  created the [route file](#route-data-from-the-game)) so that training sites
  can show distance, speed and elevation. If a ride is interrupted (a
  crash or power cut), it is recovered and saved automatically the next time
  you start the Bridge.
- **A personal best for every segment.** The Bridge times the whole stage, every
  named climb and every sector, and keeps your results on your PC. After the ride,
  click **SHOW SEGMENTS** on the summary: a segment you improved shows **NEW BEST**
  and by how much. A segment counts once you complete it without a pause, and
  the button appears only when there is one (needs the [route file](#route-data-from-the-game)).
- **Your body matters.** Save your height and weight once; they shape how
  fast your watts carry you, the way they would on a real road. Time trials,
  and one-day races for which the game has no reference rider, do not use
  them.

The Bridge is for **offline** play only (Quick Ride stages on your own PC). It
does not work in, and is not meant for, any online or multiplayer mode.

## Our principles

- **We respect the official rights** of the game's makers and of the Tour de
  France.
- **No cracking, no profit.** We do not crack, copy or redistribute the game,
  and we do not make money from this project.
- **Every player buys the game on Steam.**
- **Players come first** when interests conflict.
- **The Bridge must never be mistaken for a virus**: it must never do anything
  that would rightly make it look like one. Because some of what it does looks unusual to security software, we
  explain all of it [below](#why-windows-or-your-antivirus-may-warn-you).

## What you need

- **Windows 10 (version 1803 or later) or Windows 11, 64-bit.** The Microsoft
  runtime files it needs are included; there is nothing else to install.
- ***Tour de France 2025* on Steam.** The Bridge works only with **the game
  versions we have verified**: after a game update it will tell you if it is
  not compatible yet (see [Troubleshooting](#troubleshooting)).
- **A trainer or power meter**, any one of these:
  - a Bluetooth smart trainer that speaks **FE-C over Bluetooth** or **FTMS**
    (Fitness Machine Service);
  - a smart trainer that speaks **ANT+ FE-C**. This needs a USB ANT+ stick and
    the stick's Windows driver, which the installer does not include;
  - a Bluetooth **power meter** (Cycling Power Service): the game uses your
    watts, but there is no sim road, because sim road needs a smart trainer
    that both sends power and takes resistance commands.
- For Bluetooth devices, **Bluetooth** on your PC (built-in or a USB adapter).
- Optional: a Bluetooth **heart-rate** strap and **cadence** sensor. ANT+
  heart-rate straps are not supported yet.
- Optional: a game controller, or the free ViGEmBus driver for the on-screen
  controller, which you install yourself (see below).

We test on a real **ThinkRider X703** (see [Known limits](#known-limits)).

## Before you install: make sure the game works

The Bridge opens by itself once it is installed, so please get the game ready
first. You do this only once:

1. Buy and install *Tour de France 2025* on Steam.
2. Start the game from Steam yourself. If Steam asks you to pick up your
   controller, turn on the switch that stops this notice from being shown for the
   game again, then confirm.
3. In the game, read its licence terms and tick the box to accept them.
4. Play the tutorial or skip it; that is up to you.
5. Make sure you can really start a race, then exit the game.

These screens need a controller. Whether you use a real one or a virtual
controller you have set up yourself is your choice; for a virtual one, please
follow that software's own instructions.

## Install

1. Download `GrandTourBridge-Setup-0.9.0-beta.26.exe` from
   the [Releases page](https://github.com/runlab-lol-open/grand_tour_bridge/releases).
2. Check that the file is the one we published (optional, but we recommend
   it; see [How to check your download](#how-to-check-your-download)).
3. Run it. Because the installer is **not code-signed**, Windows
   SmartScreen may show "Windows protected your PC" with an unknown publisher. Click **More info**, check
   that the file name is right, then **Run anyway**. We explain why
   [below](#why-windows-or-your-antivirus-may-warn-you).
4. The installer:
   - installs for **your Windows user only**, into
     `%LOCALAPPDATA%\Programs\TDF Fitness Bridge`
     (for example `C:\Users\Alex\AppData\Local\Programs\TDF Fitness Bridge`);
   - does **not** ask for administrator rights and does **not** need a reboot;
   - adds a Start menu entry and, unless you untick it, a desktop shortcut.
5. If your PC does not have the ViGEmBus driver, the installer may show a
   note about it at the end. It is optional and not included (details below).
6. When the installation is finished, the Bridge opens by itself. Go on with
   [Your first ride](#your-first-ride).

If you installed a version under an earlier name (TDF 2025 Fitness Bridge or
RunLab Trainer Bridge), run the new installer to upgrade it. The program folder
keeps its earlier name, and your rides and settings are kept.

### The optional virtual controller (ViGEmBus)

A few game screens only accept a game controller. Once you use
the Bridge and have no controller at hand, its panel can show an **on-screen controller** you click with the mouse.
To create that controller, Windows needs **ViGEmBus**, a free, open-source
virtual controller driver by Nefarius Software Solutions.

- ViGEmBus is a **separate program**, with its own installer, its own licence
  (BSD-3-Clause) and its own entry in Settings > Apps.
- **The installer does not include ViGEmBus** and does not download or install
  it for you. If you need it, get version 1.22.0 from the
  [ViGEmBus GitHub page](https://github.com/nefarius/ViGEmBus/releases) and install it
  yourself. It is a driver, so Windows asks for administrator permission.
- Its author **retired ViGEmBus in 2023**; version 1.22.0 is its final release.
- **If you play with your own game controller, you do not need it.** Only the
  on-screen controller does.
- Uninstalling the Bridge does not remove the driver.

## Your first ride


**Have you not started the game yourself yet?** Please do
[Before you install: make sure the game works](#before-you-install-make-sure-the-game-works)
first.

1. **Start GrandTourBridge.** It opens by itself right after the installation;
   later, start it from the Start menu or desktop. From now on the Bridge starts
   the game for you.
2. **The first page.** The panel checks the installed game version and shows
   **COMPATIBILITY CHECK PASSED**. Then:
   - read the notice **GRANDTOURBRIDGE READS AND WRITES THE GAME'S MEMORY
     CONTENTS** and, if you agree, tick **I AGREE**. You do this only once;
   - under **CREATE A ROUTE FILE?** choose **CREATE ROUTE FILE**. The Bridge
     reads the routes from your own copy of the game in about 10 to 20 seconds.
     You can also choose **NOT NOW**; see
     [Route data from the game](#route-data-from-the-game) for the difference.
   - If your last ride was interrupted, a card says **YOUR LAST RIDE WAS
     INTERRUPTED — IT HAS BEEN SAVED**.
3. Click **START GAME**. The Bridge starts the game through Steam. If
   Steam shows a window, answer it there; with two screens, it may be on the other
   one. Meanwhile the Bridge is a small card at the bottom left, so it does not cover
   Steam's windows. If you chose **CREATE ROUTE FILE**, the card shows the progress
   of **READING ROUTES**, then **ROUTES READY**.
   - If the game is still on its language, terms of use or similar screens, its
     first-time setup is not finished. Complete it in the game, and click
     **CHECK AGAIN** once the main menu appears.
4. **Pair your devices** (if you are still on the page before, click **NEXT:
   PAIR DEVICES**). Wake your trainer with a few pedal strokes and make sure no
   other app (Zwift, a phone app and so on) is connected to it. On the **POWER
   SOURCE** card, search for your trainer or power meter, select it and click
   **CONNECT**. **RESISTANCE** uses the same trainer automatically. Optionally
   add **CADENCE** and **HEART RATE**. The Bridge remembers your devices and
   connects them by itself next time.
5. Click **LET'S GO**, **pick a stage** on the stage list, then click **NEXT //
   RIDE CONFIGURATION**.
6. **Ride configuration:**
   - **UNITS**: metric or imperial.
   - **PERSONAL PROFILE**: your height, body mass, bicycle mass and FTP. Click
     **SAVE PERSONAL PROFILE**. Your height and body mass only shape the ride
     once saved. Until you save them, sim road counts 70 kg for the rider and
     8 kg for the bicycle. FTP starts at 200 W and is used for BikeIntensity and
     BikeStress in the ride summary.
   - **AI DIFFICULTY**: 1.0 is the game's own pace and 0.1 the lowest; lower
     makes the other riders easier.
   - **SLOPE FEEL**: how much of the road's slope your trainer gives you, from
     50% to 200%. The default, 100%, sends the slope as it is in the game. It
     changes only your trainer, not your speed in the game. You can also change
     it while paused.
   - **AUTO STEERING**: ON lets the Bridge steer.
7. Click **START RIDE**. On the panel, yellow marks the selected button, the one
   Enter presses. Dark grey buttons with white text can be pressed too; faded
   ones cannot. The Bridge prepares the game and the race starts.
   Pedal!
8. **During the ride:** the HUD shows your numbers. The game
   itself shows distances about five times as long; that is normal, and the
   Bridge shows the kilometres you really ride. Press **Esc** to pause; the
   pause menu lets you continue (**RESUME RIDE**), reconnect devices
   (**RECONNECT DEVICES**) or end the ride (**END RIDE**). If your trainer drops
   out, the Bridge shows **TRAINER RECONNECTING - NO ACTION NEEDED** and
   continues when it is back.
9. **After the finish line** the Bridge shows the ride summary by itself. Click
   **SAVE & EXIT TO DESKTOP** to save; the Bridge and the game close together.
   To keep riding, click **SAVE & RIDE ANOTHER STAGE**.

## How much power AI difficulty 1.0 takes

At **AI DIFFICULTY 1.0** the other riders ride at the game's own pace, and
that pace is fast. We measured it on **Stage 33 (Paris-Nice)** with a rider of about
70 kg holding the same power for the whole ride, on our trainer emulator:

| Power | W/kg | Result |
| --- | --- | --- |
| 400 W | 5.7 | **At the front of the bunch:** 15th of 184, 20 s ahead of the main bunch, part of the time alone in front |
| 350 W | 5.0 | **Inside the bunch:** 167th, same time as the main bunch (+10 s to the winner) |
| 300 W | 4.3 | **Dropped:** last, 16 min behind the bunch |

For comparison, at **AI 0.5** a 200 W rider finishes inside the field (17th
to 42nd on four stages).

Please read these numbers as a rough guide only:

- one stage, and one ride at each power;
- we did not narrow down where between 300 W and 350 W you get dropped;
- mountain stages need more;
- your weight matters, so **W/kg** is the better guide than watts.

If you cannot hold about 5 W/kg, lower **AI DIFFICULTY** on the ride
configuration page.

## Where your rides are saved

Everything stays on your PC, in your own user folder:

| What | Where |
| --- | --- |
| Rides | `%USERPROFILE%\TDF Bridge\Activities\<one folder per ride>` |
| Route file (read from your game) | `%USERPROFILE%\TDF Bridge\Routes` |
| Diagnostics (only if something goes wrong) | `%USERPROFILE%\TDF Bridge\Diagnostics` |

Each ride folder holds:

- `activity.fit`: the ride, for Strava, Garmin Connect, intervals.icu,
  TrainingPeaks, GoldenCheetah or any app that imports FIT;
- `activity.json` and `description.txt`: a summary of the ride;
- PNG pictures of the game window, taken by themselves at the start, the foot
  and top of climbs, sprints, named places and the finish, with one every 5 km
  in between.

**About the GPS in the FIT file:** the game world has no real map
coordinates, so the Bridge writes **virtual GPS** that starts at a fixed,
deliberately empty spot in the South Pacific (Point Nemo). The shape, distance
and elevation follow the stage; the place on the map is not real. Training
sites will show your ride in the middle of the ocean; that is expected.

**GoldenCheetah:** after each ride the Bridge also puts a GoldenCheetah file in
`%USERPROFILE%\TDF Bridge\GoldenCheetah`. In GoldenCheetah, add a "Local Store"
cloud account once, choose this folder and turn on "Sync on startup"; new rides
then appear when you open GoldenCheetah.

The Bridge does not upload rides anywhere. You decide what to upload.

Your rides and settings are **not removed** when you uninstall or upgrade
the Bridge.

## Known limits

**How we test.** Important changes are checked with complete rides: start, finish,
saved FIT, clean exit of the Bridge and the game. Most of these run on one
Windows PC with a **trainer emulator** we built. On a real trainer, sim road has
been ridden on the ThinkRider X703 over both ANT+ and Bluetooth. The
installer has been installed and started in a fresh Windows test environment
(Windows Sandbox). We have **not** yet gone all the way from installing to a
finished ride on a clean PC.


**Installation and PC**

- The installer is **not code-signed**. Windows may show "Windows protected your PC". Check the SHA-256 we publish first, then choose "More info" and "Run anyway".
- You need 64-bit Windows 10 (version 1803 or later) or Windows 11.
- An ANT+ trainer needs a USB ANT+ stick and the stick's Windows driver. The installer does not include that driver.
- A few game screens only accept a controller. Without one, you can use the on-screen controller in the panel, but you first need to install the free ViGEmBus 1.22.0 driver yourself; the installer does not include it. It is a separate program, and its author stopped maintaining it in 2023.
- The panel and HUD are in English only for now.
- If the game window is very small on a screen with high display scaling (300%, for example), the pairing page has the wrong proportions.

**Game**

- Only offline, single-player rides in the Steam version of *Tour de France 2025* are supported. Online and multiplayer modes are not.
- Only the game versions we have verified are supported. After a Steam update, the Bridge may refuse to run until we release a matching version.
- The first time the game starts, you answer its language, terms and other setup screens yourself.
- Time trials do not support the AI difficulty setting and do not use your height and weight. A few one-day races do not use your height and weight either; the panel says so.
- **If the game does not start:** about 90 seconds after **START GAME**, the card at the bottom left says **THE GAME DID NOT START** and offers **RETRY**, **REPORT A PROBLEM** and **EXIT**. This card, the notice for a failed route read and the hint after about 20 seconds of stalled loading have passed automatic tests, but have not yet come up on a live PC.
- **Enter on the Ride Configuration page:** once your profile is saved, the yellow button is **START RIDE**, and Enter starts the ride. Starting with Enter, and where the yellow button is after you change a value without saving, have passed automatic tests but have not been confirmed by hand yet. Clicking **START RIDE** works as well.
- **If another program holds the Esc key,** **Esc** on the keyboard cannot pause the ride. Use the on-screen **MENU** instead.
- **The first START RIDE occasionally does not start the ride:** you are back on the ride settings page with **Ride setup cancelled**. Your settings are kept; press **START RIDE** again and the ride starts normally. A fix is prepared for the next version.
- **After finishing ahead of other riders, there is a short wait:** when you choose **SAVE & RIDE ANOTHER STAGE**, the game first finishes the race for the riders still on the road, then returns to its menu by itself. We measured about 15 to 35 seconds; the game decides how long, and it can take longer. **STOP // BACK TO SUMMARY** takes you back to the summary. If you leave during this wait, the Bridge and the game close only after the race has finished.
- **The game sometimes stops taking power for a moment:** during a ride it occasionally does not accept the power, for up to about 1.5 seconds in our measurements, and then recovers by itself. We do not know why yet.
- If the Bridge did not close normally (it was force-closed, for example), the game has to be restarted before you can ride again. The panel tells you, and what you already rode is kept.
- You can select 102 stages. Stage 82 needs a game DLC and is not in the Bridge's stage list.

**Route data**

- The installer contains no route file. On first start, the Bridge reads the routes from your own copy of the game. This takes about 10 to 20 seconds and never changes the game's files.
- If you choose **NOT NOW**, or the read fails, there is no route map, no climb profile and no GPS in the FIT file, and no pictures at summits, sprints and the finish. You can still ride and record. Sim road still follows the gradient, but headwind and tailwind count as 0. You can choose **CREATE ROUTE FILE** on the first page later; the routes are usable as soon as they are read, with no restart.
- The GPS in the FIT file is a **virtual position**, not the real place in France. Ride platforms will draw the route in the South Pacific.

**Trainers**

- The only real trainer we have tested is the **ThinkRider X703**. We have ridden it both through a USB ANT+ stick and over Bluetooth. FTMS has only been checked with a trainer emulator we built. Other brands may behave differently, especially on steep climbs.
- **How slopes feel depends on your trainer.** The Bridge sends the game's true slope, and the trainer decides how much resistance to give. At 100%, our X703 gives only about 60% to 70% of the calculated force (about 68% on the latest ride; worked out from the trainer's own power and speed, not checked with a separate power meter). If slopes feel too light or too heavy, change **SLOPE FEEL** (50% to 200%).
- The effect of wind and drafting also depends on the trainer. On the X703 over ANT+ we could not see them change the resistance.
- You can ride with only a power meter, but without sim road. Bluetooth power meters are supported through the standard protocol; we have not tested a real one yet.
- Over ANT+, only FE-C trainers are supported. Heart rate straps must connect over Bluetooth.
- An ANT+ search sometimes misses the trainer: on the X703, 2 of 75 searches did not find it (about 3%). We do not know why yet. Search again.
- If connecting a device by hand fails (it is switched off, for example), it takes about 2 minutes until the failure is shown. Make sure the device is on before you press **CONNECT**.
- With two ANT+ trainers nearby, the list shows only one at a time. If yours is not there, press **REFRESH / RESCAN**; it may take more than one try.
- **If the ANT+ signal drops:** the ride does not pause for a gap of up to about 10 seconds. After about 3 seconds the power in the game falls to 0, and it returns with the signal. After a gap of about 12 seconds, the Bridge sometimes reconnects once and then continues by itself. If the trainer really loses power, the ride pauses after about 14 seconds and continues by itself once the trainer is connected again.
- **If Bluetooth disconnects:** the ride pauses as soon as Windows reports it, and continues by itself once the trainer is connected again.
- **Cadence can read 0 after a pause:** after a pause, our X703 reported a cadence of 0 for about 15 seconds before it recovered. This is not a lost connection; keep pedalling.
- In sim road over FTMS, a resistance command that times out stops the resistance and the screen shows **SIM ROAD STOPPED**. Pause and resume to bring it back.

**Recording**

- A segment with a pause in it gets no segment result, so one pause during a ride removes the whole-stage result. The ride recording itself is not affected.
- After more than 2 hours of riding without a pause, the second-by-second diagnostic log of auto steering stops. Steering and the ride recording are not affected.

**Licence**

- The small program that reads the routes, `tdf_route_extract.exe`, is a separate program under GPL-3.0 or later. Its source code is on the same Release page as the installer: `GrandTourBridge-0.9.0-beta.26-route-reader-source.zip`.

## Why Windows or your antivirus may warn you

> **A word from the author: I would rather pedal with my feet than with my hands**
>
> We have to admit that loading libraries into *Tour de France 2025* and reading
> the game's memory is not a very elegant way to do this. But instead of pedalling
> with my hands on a gamepad, I would much rather feel every pedal stroke with my
> own two legs.
>
> The price is that Windows may tell you this is risky software, and an antivirus
> may mistake it for a virus.
>
> This is simply something made out of love for the Tour, to share a hobby. **I have
> no interest at all in your privacy or your system.** GrandTourBridge will never
> connect to your computer, and there is absolutely no malware in it.
>
> I am sure many people feel the same: they would rather pedal with their feet than
> with their hands.

We would rather explain this in full than ask you to "just trust us".

### Antivirus scan report

[VirusTotal report for this version](https://www.virustotal.com/gui/file/3b49e8df06d2a22569daa59a21a2505382641ad735d45880dbff432c335eef95), 31 December 2026: 67 of 68 engines,
including Microsoft, found nothing. One, SecureAge, flags the file as "Malicious" without naming a virus.
Reports change as engines are updated, and a scan is not an absolute guarantee of safety. When you open it, first check that the SHA-256 on the page matches the file you downloaded.

### The program is not code-signed

A code signature tells Windows who published a program. Without it, Windows
SmartScreen may show "Windows protected your PC" and an unknown publisher, and some
antivirus programs are stricter with unsigned files.

We do not buy a signing certificate. Instead, we tell you exactly what we did, and
you can check all of it yourself:

- **We had the installer scanned** on VirusTotal. The result and the link to the
  report are [above](#antivirus-scan-report).
- **We publish its SHA-256**, so you can [make sure](#how-to-check-your-download)
  you have the same file that we published and had scanned.
- **We say what the program does**, in the list below.

### What the Bridge does that security software may not like

To replace the gamepad and connect a trainer to a game that was never made for
trainers, the Bridge has to do things that are also done by game cheats and by
malware. Here is exactly what, and why:

1. **It reads and writes the game's memory.** The game does not offer any data for
   outside programs, so the Bridge reads values such as speed, distance left,
   slope and your position directly from the running game
   (`TDF-Win64-Shipping.exe`). Before it reads anything, it checks the game's
   program file against the versions it supports and refuses to attach
   to anything else.
2. **It loads two helper libraries into the game.** This is how it writes: to give your watts to
   your rider, to steer, and to apply the AI difficulty, the Bridge loads two
   small helper DLLs into the running game and redirects a few fixed places in
   the game's code to them. This happens **only in memory**, from when you
   start preparing a ride until the game closes: no game file on disk is
   changed, and the changes go away when the game closes. Security software calls this "process injection", and it is
   the most likely reason for a warning.
3. **It can create a virtual game controller** (only if you installed
   ViGEmBus), so that the panel can press buttons on controller-only screens.
4. **It uses keyboard shortcuts.** The panel keys (F1, Esc, the arrow keys
   and Enter) are registered only while the game window is active and
   released as soon as you switch to another window, so they never take
   those keys from other programs. One more shortcut, **Ctrl+Shift+F10**,
   stays registered for as long as the Bridge runs: it closes the Bridge's
   window, as an emergency exit.
5. **It takes pictures of the game window** at the start, summits, sprints,
   named places and the finish, for the ride folder.
6. **It starts the game through Steam** (a `steam://` link).
7. **It brings its own Python.** The Bluetooth part of the Bridge runs on an
   unmodified official Python 3.14 (embeddable package from python.org) that
   ships inside the program folder.
8. **It reads the game's installed files.** When you choose **CREATE
   ROUTE FILE**, the Bridge runs a separate program, `tdf_route_extract.exe`,
   that reads the routes from the game's files. It only reads; it does not
   change the game's files.

### What the Bridge does not do

- **It does not connect to the internet.** We found no code in the Bridge
  that talks to the internet. The only network connection in the code is to
  your own PC (`127.0.0.1`), used with our trainer emulator. There is no
  account, no analytics and no tracking. The problem report page tells
  you "NOTHING LEAVES THIS COMPUTER".
- **It does not upload anything.** Rides and diagnostics stay in your
  `TDF Bridge` folder until you choose to share them.
- **It does not need administrator rights.** The installer and the program
  run as your normal Windows user. (Only the optional ViGEmBus driver asks,
  through its own installer.)
- **It does not start with Windows** and installs no services or scheduled
  tasks.
- **It does not change the game's files.** It keeps its own game saves in a
  separate `FitnessBridge` save folder, so your own saves stay as they are.
- **It is not packed or obfuscated.**
  The program files carry normal version information (publisher "RunLab").
- **It does not touch online or multiplayer play.**

We have scanned the installer on VirusTotal ([the result is above](#antivirus-scan-report)). We have
**not** submitted it to Microsoft for a separate review. If your antivirus flags a
file you downloaded from us, please [tell us](#reporting-a-problem) which
product and which file, and do not turn off your protection for it unless you
have verified the download.

### Bluetooth devices nearby

Power meters, heart-rate straps and smart trainers talk over the standard
Bluetooth fitness profiles (cycling power, FTMS, heart rate). These profiles
are not encrypted and need no pairing code, by design; GoldenCheetah, Zwift
and other apps use them the same way. So the Bridge cannot prove that a
signal really comes from the device you picked.

What that means in practice: someone within Bluetooth range of your home
who imitates your device could, at most, make the power of that one ride
wrong, in the game and in your saved ride. Through the Bridge they cannot
make your real trainer harder (its commands would go to the fake device),
and they cannot reach your PC, your files or your accounts: the Bridge reads
incoming data only as numbers within fixed limits. Device names can be set
by anyone nearby, and the Bridge treats them as plain text.

What you can do: pick your own device on the pairing page, and check that
the numbers look like yours before you start the ride.

### How to check your download

We publish the SHA-256 checksum of every download on
the [Releases page](https://github.com/runlab-lol-open/grand_tour_bridge/releases), in `SHA256SUMS.txt`. To compare, open
PowerShell in your Downloads folder and run:

```powershell
Get-FileHash .\GrandTourBridge-Setup-0.9.0-beta.26.exe -Algorithm SHA256
```

The long number it prints must match ours exactly.

After installing, you can also check that **every file** in the program
folder is exactly the one we built. Open PowerShell and run:

```powershell
cd "$env:LOCALAPPDATA\Programs\TDF Fitness Bridge"
.\python\python.exe -I -B .\machine_handoff.py verify .
```

It compares each file with the SHA-256 list recorded when we built the
package and reports any file that was added or changed.

### Why some parts are not open source

The source code of the Bridge's panel, trainer connections and recording will be
published later in this repository under the Apache License 2.0.
The part that reads and talks to the game (the three files
`tdf_telemetry.dll`, `tdf_physiology_loader_helper.dll` and
`tdf_native_steering_helper.dll`) stays closed, out of respect for the game's
makers: it is built on knowledge of the game's internals that we do not want
to publish. Everything above describes what that part does.

### Route data from the game

The installer contains **no** route data from the game. When you choose
**CREATE ROUTE FILE**, the Bridge reads the route shapes and heights from your
own copy of the game, on your PC, and stores them in
`%USERPROFILE%\TDF Bridge\Routes`. This takes about 10 to 20 seconds, is normally
needed only once, does not change the game's files and sends nothing anywhere.

If you choose **NOT NOW**, there is no route map, no climb profile and no GPS in
the FIT file. You can still ride and record. Sim road still follows the
gradient, but headwind and tailwind count as 0. You can choose **CREATE ROUTE
FILE** on the first page later.

The program that does the reading, `tdf_route_extract.exe`, is a separate
program under GPL-3.0 or later (see
[Licence and third-party software](#licence-and-third-party-software)).

## Troubleshooting

**"BRIDGE INCOMPATIBLE" or the compatibility check fails after a game update.**
The game was updated and the Bridge does not support the new version yet.
Close the Bridge and the game, let Steam finish updating or verifying the
game, and check for a new Bridge version. Your saves, rides and settings are
kept. If it still fails, click **REPORT A PROBLEM** on that page and
[report it](#reporting-a-problem).

**My trainer is not found.**
Pedal to wake it, close any other app that may be connected to it (Zwift,
phone apps, a bike computer), make sure Bluetooth is on in Windows, and search
again. Many trainers accept only one Bluetooth connection at a time. Over ANT+,
check that the USB ANT+ stick is plugged in and its Windows driver is
installed.

**There are two ANT+ trainers and mine is not listed.**
The list shows only one at a time. Click **REFRESH / RESCAN** to look again; it
may take more than one try.

**The trainer disconnects during the ride.**
The Bridge reconnects by itself, with or without sim road (**TRAINER
RECONNECTING - NO ACTION NEEDED**). If it cannot, it pauses and asks for
attention: press **Esc** and use the pause menu to reconnect.

**"GAME IS NOT TAKING YOUR POWER".**
The game has stopped taking your watts for the moment. Your trainer is still
sending them, the Bridge keeps offering them, and the ride keeps recording.
If it does not clear by itself, end the ride (it is saved) and
[report it](#reporting-a-problem).

**The game does not go back to its menu after a ride.**
Try again. If it still does not work, exit the game and start it again, then
[report it](#reporting-a-problem). The report says `RETURN_TO_MENU_FAILED`.

**I cancelled while the ride was being prepared, and it takes a while.**
It can take a few minutes, because the game may have to finish loading first.
You do not need to do anything.

**I clicked START GAME, but the game did not open.**
See whether Steam or Windows shows a window, and answer it there. After about 90
seconds the card at the bottom left says **THE GAME DID NOT START**; then click
**RETRY**. With two screens, Steam's window may be on the other one. If you have
not started the game yourself yet, first
[make sure the game works](#before-you-install-make-sure-the-game-works).

**A game screen does not react to the mouse or keyboard.**
It is one of the controller-only screens. Use a controller, or click
**CONTROLLER** in the panel for the on-screen controller (needs ViGEmBus).

**Windows SmartScreen or my antivirus blocked the installer.**
See [Why Windows or your antivirus may warn you](#why-windows-or-your-antivirus-may-warn-you)
and [How to check your download](#how-to-check-your-download).

**The Xbox Game Bar keeps popping up.**
Stop pressing keys for a moment, then click the game window. You can turn
the Game Bar's controller shortcut off in Windows Settings > Gaming.

**My last ride is missing.**
If the Bridge or the PC stopped during a ride, start the Bridge again: it
recovers the ride, shows **YOUR LAST RIDE WAS INTERRUPTED — IT HAS BEEN
SAVED**, and **OPEN ACTIVITY FOLDER** takes you to it.

## Reporting a problem

Please report problems on our [GitHub issues page](https://github.com/runlab-lol-open/grand_tour_bridge/issues). Tell us:

- the Bridge version (shown in the panel) and your Windows version;
- your trainer or power meter model and how it connects;
- the stage, and what you did, expected and saw;
- for antivirus warnings: the antivirus product and the exact message.

**REPORT A PROBLEM** in the panel makes a report on your PC: error text you can
copy (**COPY TEXT**) and a file you can save (**SAVE REPORT FILE**, kept in
`%USERPROFILE%\TDF Bridge\Diagnostics\Reports`). Before saving, it removes your
Windows user and computer name, folder paths, device names and addresses, your
Steam account, your height, weight and FTP, and routes, GPS, ride files and
screenshots. The report holds the logs of this run and the one before it. **SEE WHAT'S INSIDE** shows you the contents first,
and **OPEN FOLDER** opens the folder it is saved in. The Bridge never
sends it; whether to share it is up to you.

## Let your AI agent help

Open this repository with Codex, Claude Code, Gemini CLI or another coding agent.
It reads [AGENTS.md](../AGENTS.md) and knows how to find a cause, write an issue for
you, check a trainer over Bluetooth and plan a fix. Issues are public, so the agent
is told to show you the full text and wait for your yes before it sends anything.

Riders with other trainers can help most: see
[Trainer compatibility](trainer-compatibility.md) and
[CONTRIBUTING.md](../CONTRIBUTING.md). You do not need to be a programmer.

## Uninstall

Use Windows Settings > Apps > Installed apps > **GrandTourBridge** >
Uninstall. This removes the program folder only. It keeps:

- your rides, settings and route file in `%USERPROFILE%\TDF Bridge`;
- the ViGEmBus driver, if you installed it (remove it separately in
  Settings > Apps if you no longer need it).

## Licence and third-party software

- **Using the Bridge**: see the [terms of use](../TERMS.md).
- **This repository** (documents, issue forms and `tools/`): Apache License 2.0,
  see [LICENSE](../LICENSE). It does not cover the installer, the closed core, the game or the game footage in `media/`.
- **Open parts of the program** (panel, trainer connections, recording): their
  source code will be published later under the Apache License 2.0. The trainer
  connection code (Python) can already be read in the program folder.
- **Closed core** (`tdf_telemetry.dll`, `tdf_physiology_loader_helper.dll`,
  `tdf_native_steering_helper.dll`): free to use with the Bridge, source not
  published.
- **Route reader** (`tdf_route_extract.exe`, contains ooz): a separate program
  under GPL-3.0 or later. The source code is on the
  same Release page as the installer:
  `GrandTourBridge-0.9.0-beta.26-route-reader-source.zip`.

The Bridge includes or uses, each under its own licence:

- Python 3.14 (Python Software Foundation License), with the Bluetooth, USB
  and serial libraries bleak, PyWinRT, PyUSB and pySerial;
- Dear ImGui (MIT) for the panel and HUD, and GeographicLib (MIT) for map
  calculations;
- ViGEmClient (MIT) for the on-screen controller. The ViGEmBus driver is not
  included;
- Microsoft Visual C++ runtime files (Microsoft redistribution terms);
- the Barlow and Chivo fonts (SIL Open Font License) and Material Symbols
  (Apache-2.0).

Their licence texts are in the program folder.
