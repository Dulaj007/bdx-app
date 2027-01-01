<p align="center"><img src="../brand/bdx-logo.png" alt="BDX" width="360"></p>

<h1 align="center">The BDX Handbook</h1>

<p align="center">Everything BDX does, explained simply, with pictures and examples.<br><sub>Version 0.2.14 · Developed by <a href="https://ydulaj.com"><b>Yasitha Dulaj</b></a></sub></p>

---

This handbook walks you through every part of BDX, with a picture of each one and a worked example you can copy.
You don't need to know anything about code.

## Contents

1. [BDX in one minute](#1-bdx-in-one-minute)
2. [Install and start](#2-install-and-start)
3. [A tour of the window](#3-a-tour-of-the-window)
4. [Your first recording: a website](#4-your-first-recording-a-website)
5. [Recording a Windows program](#5-recording-a-windows-program)
6. [Steps: keeping the work in order](#6-steps-keeping-the-work-in-order)
7. [Extra tools while you record](#7-extra-tools-while-you-record)
8. [Tables and lists](#8-tables-and-lists)
9. [Ways to capture: Click and the image ways](#9-ways-to-capture-click-and-the-image-ways)
10. [The flow map](#10-the-flow-map)
11. [Play: watch BDX do the work](#11-play-watch-bdx-do-the-work)
12. [Build: get a bot of your own](#12-build-get-a-bot-of-your-own)
13. [Saving and sharing](#13-saving-and-sharing)
14. [Your privacy](#14-your-privacy)
15. [Window options](#15-window-options)
16. [Keyboard shortcuts](#16-keyboard-shortcuts)
17. [When something goes wrong](#17-when-something-goes-wrong)

---


## 1. BDX in one minute

You do a job on a website or in a Windows program, like signing in and checking an order. BDX sits beside you
and writes down each thing you click, as a **step**.

When you're done, BDX can:

| | What you get |
|---|---|
| ▶️ **Play** | BDX does the job again by itself while you watch, then gives you a report of every step. |
| 🗺️ **Flow map** | Your steps as cards you can move around. Do a part again in a **loop**, or say what to do if something shows up. |
| 📁 **Project folder** | A neat folder with plain-word instructions a developer, or an AI chat, can turn into a bot. |
| 🤖 **Build** | The bot itself: a small Python project that does the job on its own. |

> **The one rule BDX never breaks:** it records *where* you typed, never *what* you typed. Your passwords, names
> and numbers are never saved. [Section 14](#14-your-privacy) explains how.

## 2. Install and start

**You need:** Windows 10 or 11. Nothing to install.

**Which download?**

| Download | Size | Records and plays | Needs |
|---|---|---|---|
| **`bdx-0.2.14-windows-full.zip`** | 75 MB | Windows programs **and** websites | nothing |
| `bdx-0.2.14-windows.zip` | 32 MB | Windows programs only (the desktop edition) | nothing; for websites, run the command in its `commands.txt` |


1. Download **`bdx-0.2.14-windows-full.zip`** (about 75 MB, everything inside) from the [Releases page](https://github.com/Dulaj007/bdx-app/releases). Only recording programs? The smaller `bdx-0.2.14-windows.zip` (32 MB) is enough.
2. Unzip it anywhere: your Desktop, a USB stick, or a shared network folder.
3. Double-click **`BDX.exe`**. If Windows SmartScreen asks, choose *More info*, then *Run anyway*.

BDX opens in about a second. Your recordings and settings go in **`Documents\BDX`**, never next to `BDX.exe`, so one
copy on a network share works for everyone.

**For recording websites** BDX uses Microsoft Edge, which comes with Windows, driven by the **web pack** (Playwright,
about 120 MB). The **full** download already has it inside (the `packs` folder next to `BDX.exe`: keep it there), so
there is nothing to install. With the smaller download, the first time you record or play a website BDX asks to install it:

- **Install** downloads it from PyPI and checks every file before using it. It takes a minute or two, once.
- **From a command prompt:** `commands.txt`, next to `BDX.exe`, has the command that installs it (`start /wait BDX.exe
  --web-pack`), and another way with Python's pip for when that is blocked.
- **No internet?** Use the **full** download.

Recording programs, snips and playing programs need nothing extra.

**Is everything working?** Run `BDX.exe --check` (or `BDX.bat --check`). It tests each part and writes the result to
`Documents\BDX\bdx-check.txt`.

The first time BDX opens, a short **guided tour** shows you around. Each tour opens once. **Don't show tips again**
turns them all off; the **?** menu still has every one.

<p align="center">
  <img src="handbook/tour-welcome.png" alt="The welcome tour" width="300">
  &nbsp;
  <img src="handbook/tour-step.png" alt="A step of the tour" width="300">
</p>

## 3. A tour of the window

<p align="center"><img src="handbook/record-ready.png" alt="BDX ready to record" width="340"></p>

From top to bottom:

| Part | What it does |
|---|---|
| **Name, 🗑** | The recording's name (*Recording 1*, *Recording 2*... until you click it and type your own), and the bin that deletes the whole recording. |
| **?** | Guided tours. Pick any one to see it again. |
| **Book** | The documentation, with a demo of every button. It opens in your browser. |
| **Drop** | The blur: the windows behind BDX show through ([section 15](#15-window-options)). |
| **Pin** | Keeps BDX on top of other windows, so it never hides behind your work. |
| **The round button** | Starts and stops recording. It blinks slowly while recording, with the time beside it. The small button on it pauses. |
| **Web / Desktop** | What you're recording: a website or a Windows program. |
| **Steps / Free** | Steps puts clicks into named steps. Free keeps one simple list. |
| **Address or program box** | The website's address, or the program's `.exe` file. |
| **Click, Picture, Words...** | Shows while recording: how things are captured ([section 9](#9-ways-to-capture-click-and-the-image-ways)). **Click** is on by itself. |
| **Captured** | Everything recorded so far, newest at the bottom, with how many there are. |
| **⚠ and a number** | How many captures are weak. Press it to see why. |
| **Step 1 ▾, +** | The step new captures go into, and the button that starts the next one. |
| **Copy icon** | Copies every step in plain words, for an AI chat or a message. |
| **Report icon** | Shows after a play: what was done, what failed and why. |
| **Auto-saved** | When it was last saved, and where. Click it to open the folder. |
| **Open, Map, Build, Play, Save** | Open an earlier recording, see this one as a map, make its bot, play it, save it all in one folder. |

<p align="center"><img src="handbook/help-menu.png" alt="The help menu with every guided tour" width="300"></p>

## 4. Your first recording: a website

**The example:** you sign in to a company portal and look up an order's status. Let's record it.

**Step 1: type the address.** Pick **Web**, paste the portal's address, and leave **Steps** on.

<p align="center">
  <img src="handbook/record-needs-address.png" alt="Typing the address" width="300">
  &nbsp;
  <img src="handbook/record-recording.png" alt="Recording" width="300">
</p>

If you press the round button before typing an address, BDX reminds you: the browser only opens once it knows where to
go.

**Step 2: press the round button.** A fresh browser opens at the portal. The button blinks slowly and the time counts beside it.

**Step 3: do the job as you normally would.** Type your user name, your password, click **Sign in**. Each action
appears in **Captured** the moment it happens:

```
Typed into "Username"
Typed into "Password"
Clicked "Sign in"
Read "Status: Complete"
```

Look closely: BDX wrote *Typed into "Username"*, not what you typed. That's the privacy rule at work.

**Step 4: start a new step for the next part.** Press **+** and BDX starts *Step 2*. Search for the order, then click
the status. Now the list has two groups, one per step.

<p align="center"><img src="handbook/record-two-steps.png" alt="Two steps recorded" width="300"></p>

**Step 5: press the round button again to stop.** BDX asks for a name, a description and where to save it. Not now? Your
recording is already kept (BDX saves after every click), and the line under the bottom bar shows where.

**What to do next:**
- **Play** it to check it works ([section 11](#11-play-watch-bdx-do-the-work)).
- **Map** it to tidy the order ([section 10](#10-the-flow-map)).
- **Build** it to get a bot ([section 12](#12-build-get-a-bot-of-your-own)).

## 5. Recording a Windows program

Pick **Desktop**. Then either:

- type or **Browse** to the program's `.exe` and BDX starts it for you, or
- leave the box empty and just click in a program that's already open.

Press the round button and work as usual. BDX records every click on the screen, in any program: buttons, boxes,
menus, tabs and list rows.

<p align="center"><img src="handbook/record-desktop.png" alt="Desktop mode" width="300"></p>

**Tips**

- **A path copied from Explorer** ("Copy as path") works as it is, quotes and all.
- **Programs run as administrator** hide their buttons from a BDX that isn't. BDX warns you once. Start BDX the same
  way as the program if you need it.
- **Java programs** are read through Java's own accessibility bridge when it's turned on.
- **BDX ignores itself.** Clicks on BDX's own window are never recorded.

## 6. Steps: keeping the work in order

A **step** is one part of the job, like *Sign in*, *Search* or *Save*. Steps make a recording easy to read and give the
built bot one file per step.

- **New step:** press **+**. BDX numbers it *Step 2*, *Step 3* and so on. Use the pencil on the step to say what it
  is, for example "Find the order" ([notes](#notes)).
- **Switch step:** pick it from the drop-down. New clicks go into the step you pick.
- **Delete a step:** press the bin on the step's own line in the list, then press it again to confirm. Its captures go with it, but BDX keeps a copy in
  the recording's `removed.json`, so nothing is lost by accident.
- **Remove one capture:** press the **×** on it.
- **Delete the whole recording:** press the bin beside its name. BDX asks first, then moves the recording's folder to the
  Recycle Bin. **Keep it, start a new one** leaves it where it is and gives you an empty list.

<p align="center"><img src="handbook/record-delete-recording.png" alt="Deleting a recording asks first" width="300"></p>

<p align="center"><img src="handbook/record-delete-step.png" alt="Deleting a step asks you to click again" width="300"></p>

**Steps or Free?**

| | Steps | Free |
|---|---|---|
| **Good for** | A job you'll turn into a bot | Quick looks, trying things out |
| **Steps** | Yes, named steps | One list |
| **On the web** | A fresh browser each time | The browser stays open between recordings, so you stay signed in |

## 7. Extra tools while you record

### Pause

Need to do something that shouldn't be recorded, like reading an email? Press the small **pause** button on the round
button, or **Ctrl+Alt+P** from anywhere. BDX says *Paused* and nothing is captured. Press it again to carry on.

<p align="center"><img src="handbook/record-paused.png" alt="Paused" width="300"></p>

### Wait steps

Some screens need a moment, like a "Loading..." spinner or a "Saved" message. Point at it with the mouse (don't click)
and press **Ctrl+Alt+W**. BDX records a **wait step**, and you choose what the bot should do:

- **Wait until it shows**, for example until "Saved" appears;
- **Wait until it goes away**, for example until the spinner is gone;
- **Check it's showing now**, which fails at once if it isn't.

### Keyboard shortcuts

Just use them. While recording, BDX captures shortcuts on their own: Ctrl+S, F2, Ctrl+Shift+N, or Alt then F then S
one after the other. Each one shows up in the list with what the program calls it when it can tell ("Ctrl+S (Save)").
Use the pencil to add a note on what it does.

Plain typing (letters and numbers on their own) is never recorded. Tab, Enter and Esc are recorded with the box they
moved to. Pressing a shortcut while BDX's own window is in front isn't recorded.

### Notes

Notes explain *why*. They help whoever builds the bot later.

- **The pencil** on a step's title: about that step.
- **The pencil** on a capture: about one click ("Signs in; the dashboard opens next").

Type it right there and press **Enter** (or the tick). **Esc** leaves it as it was. What the whole recording is for goes in
the **description** when you save it.

<p align="center"><img src="handbook/record-notes.png" alt="Notes on a step and a capture" width="300"></p>

Notes are checked like everything else. A note that looks like it holds a name or a number is refused, and BDX tells
you why, so you can write it again.

### "What goes here?"

On a box you typed into, you can describe *the kind* of value, never the value itself: "order number, 8 digits".
Play and the built bot show this hint when they ask for the value.

### Everything else is automatic

You don't need to do anything special for these. BDX records them as they happen:

- right-clicks and double-clicks;
- Tab, Enter and Esc, with the box they moved to;
- scrolling, once it stops;
- pointing at a menu that opens without a click;
- drag and drop (what was dragged, and where it was dropped);
- pop-ups, browser questions ("Are you sure?" is answered yes), downloads (only the file type);
- new tabs: each capture remembers the tab it was made in, and Play goes back and forth between them the same way;
- what each click opened: a menu, a list, a dialog or a new window.

### What was captured? The ▸ and the ⚠

Most captures need nothing from you: what BDX saved matches exactly that thing. One that a bot may not find again has a
**⚠** beside it. The same sign beside the captured count says how many there are; press it for the reasons.

| Sign | Means |
|---|---|
| **⚠** amber | Weak. Several things matched, or it couldn't be checked. Capture it again, or add a note saying which one. |
| **⚠** red | Nothing named it; only its place on the screen is known. Try reaching it with Tab, or use an image way ([section 9](#9-ways-to-capture-click-and-the-image-ways)). |

Press the **▸** (or the sign) to open the capture right there in the list. It shows:

- **a drawing of its screen**, with the spot BDX detected lit in amber (a drawing of the controls, never a picture of the
  screen);
- **how it was found** (UI Automation, win32, a page selector, a picture, or only a point);
- **around it**: the window, then each control it sits in, down to the one you clicked;
- **where you clicked** and the element's box on the screen;
- **every field BDX saved**, readable, and **Show the saved file** for the exact JSON in the recording.

<p align="center"><img src="handbook/capture-details.png" alt="A capture opened up" width="300"></p>

If you clicked *Account* and the capture says something else, you'll see it here while you can still record it again.

## 8. Tables and lists

When you click a row in a table, BDX asks itself: *next time, which row should the bot pick?* It records a rule, not
the row's contents:

- **"the row where *Order #* is the value you give"**, the most useful kind;
- the first row, the last row, or the row at the same place.

<p align="center">
  <img src="handbook/record-drag-table.png" alt="A table click and a drag in the list" width="300">
  &nbsp;
  <img src="handbook/record-table-row.png" alt="Choosing how a row is found" width="300">
</p>

Change the rule from the drop-down under the capture. When Play runs, it asks for the order number and finds that row
even if the list has changed. If no row matches, or several do, Play stops rather than guess. Steps on two different
rows ask for two values. In a cell with several buttons, BDX remembers which one you pressed.

**A table BDX can't see into?** Some programs draw their own grids, and a click there tells BDX nothing about rows or
columns (the capture says so). Select the table and press **Ctrl+C** while recording. BDX reads the copy, keeps only
the column headings and the number of rows, and lets the rest go: no cell is ever kept. If the copy holds no table,
snip it instead (section 9).

## 9. Ways to capture: Click and the image ways

While you record, a card shows the ways BDX can capture something. Press the **i** beside a way to read when to use it and
how it goes, step by step.

<p align="center">
  <img src="handbook/record-ways.png" alt="Click is chosen by itself while recording" width="300">
  &nbsp;
  <img src="handbook/record-ways-info.png" alt="The i button explains a way, step by step" width="300">
</p>

### Click: always on

**Click** is chosen from the start and there is nothing to press. Work as usual: BDX captures every click, double-click,
right-click, drag, list, tick, menu and new window. The keyboard works too: shortcuts like Ctrl+S or F2, and moving with
Tab. What you type is never captured, only which box it went in.

For each click BDX tries these in order and keeps the surest:

1. **Its name:** the name the page or program gave that button or box.
2. **Its words:** what is written on it, or the label beside it.
3. **Where it belongs:** its row in a table, its tab, its window.
4. **Its place on the screen:** only when nothing else works. The capture gets a **⚠**: use one of the image ways instead.

### The image ways: when a click can't read it

Some screens tell BDX nothing about their buttons: remote desktops, old programs, pictures of buttons. For those, you show
BDX what to look for. All six image ways find a thing by how the screen looks:

| Way | What it does | Use it when |
|---|---|---|
| **Picture** | Finds a button or an icon by how it looks | A click got a **⚠**, or the program draws its own buttons |
| **Words** | Reads the screen, finds the words you choose and clicks them | The thing to click is only text, like a menu or a link |
| **Beside** | Finds a label, then works in the place next to it | A box has no name of its own, but always has the same label beside it |
| **Screen** | Checks that the right screen is open before going on | The next step must never happen on the wrong screen |
| **Change** | Waits until a part of the screen changes, or stops changing | A result takes a while, or a spinner has to finish |
| **Colour** | Checks for a colour, like a green light that means ready | A status is shown only by its colour |

Pick a way, then press **Snip** (or **Ctrl+Alt+S**). BDX hides itself and freezes the screen, so you can mark things
calmly. The snip goes into the current step like any other capture, Play finds it on the screen, in web recordings too,
and the card goes back to **Click**. Your clicks are captured all the time, whichever way is chosen.

<p align="center"><img src="handbook/record-snip.png" alt="An image way chosen, with its Snip button" width="300"></p>

**How a snip works (Picture, as an example).** The bar at the top asks for one thing at a time:

1. **Click the window** the button is in. BDX remembers the window, not the whole screen.
2. **Draw a tight box** around the button. Keep it small and unique.
3. **Click where to press** inside it.
4. **Say what the bot does** (click, double-click, right-click or type), **name it** ("Save button"), and save.

A wrong mark? The arrow in the bar, or **Backspace**, takes it back. **More options** holds what you rarely need: how alike
it must be, a comment, and a picture of the area.

<p align="center">
  <img src="handbook/snip-window.png" alt="Pick the window" width="420">
  &nbsp;
  <img src="handbook/snip-region.png" alt="Mark where to look" width="420">
</p>
<p align="center"><img src="handbook/snip-panel.png" alt="Name it and save" width="720"></p>

**Then press it yourself**, so the job goes on. That press is the snip you just made: BDX does not write it down a second
time. (A snip that only checks or waits is not a press, so what you click after it is a step as usual.)

Before a picture is kept, Windows' own text reader reads it and BDX checks nothing private is in it. You also tick a
box to say you looked at it yourself. The picture is saved small, never as a whole screen.

**Keeping a picture of the area too (optional).** The small picture is what the bot looks for. If you want whoever reads
the recording later to see *where* it is, open **More options** and tick **Also keep a picture of the area around it**.
Save becomes **Next: black out** and opens a small editor showing that area:

- Lines BDX reads as personal (a name, a number, a date) are already blacked out.
- Drag to add a black box. Click a box to take it away. The arrow (**Ctrl+Z**) takes back the last one, the bin all of them.
- Tick **I looked: every personal detail is black**, then **Save both**.

BDX blacks out your boxes itself, on the frozen screen, and reads the result again. If it can still read anything that
looks personal, it blacks that out too, outlines it in red and asks you to look again. Nothing is saved until the area
reads clean and you ticked the box. The area picture is saved as `snippets/NNN_area_<name>.png`, for people only: the bot
never uses it. Leave the tick off and nothing more is kept.

<p align="center"><img src="handbook/snip-blackout.png" alt="Blacking out the area picture" width="720"></p>

<p align="center">
  <img src="handbook/snip-words.png" alt="Snipping words" width="420">
  &nbsp;
  <img src="handbook/snip-colour.png" alt="Snipping a colour" width="420">
</p>

Image steps show up in the list like any other step:

<p align="center"><img src="handbook/image-items.png" alt="Image steps in the list" width="300"></p>

## 10. The flow map

Press **Map** to see your recording as cards, step by step. The arrows are the order a bot follows, and a light runs
along them from the first card to the last. A long step goes on a next line, so everything stays large enough to read. Where
the flow comes to a new screen, a drawing of it stands on the card, with the spot that was detected lit in amber.

<p align="center"><img src="handbook/map-opened.png" alt="The flow map" width="760"></p>

**Moving around:** drag the floor to move, use the wheel to zoom, and drag with the right button to turn. The buttons are
icons; point at one to see what it does.

| Bar at the bottom | |
|---|---|
| **Fly through** | Travels along the flow card by card, every way included: a nice way to check it reads right. |
| **Screens** | Hides the drawings of the screens, and shows them again. |
| **Tilt** (**T**) | Looks at the map from the side, and back. |
| **Show all** (**F**) | Brings every card into view. |
| **−** and **+** | Zoom. |

| At the top right | |
|---|---|
| **?** | A short tour. |
| **Clock** | Puts every card back in the order you recorded. |
| **Arrow back** | Undoes what you have not saved. |
| **</>** | Builds the bot. |
| **Save** | Keeps the flow. It lights up when there is something to save. |

<p align="center"><img src="handbook/map-tilted.png" alt="The map tilted, with the screens standing on their cards" width="760"></p>

**Changing the flow**

- **Move a card:** drag it.
- **Join two cards:** drag from a card's blue dot to the card that comes next.
- **Do a part again:** drag the blue dot back to an earlier card (see [Loops](#loops-do-a-part-again)).
- **If something shows up:** drag the amber dot to the card to go to then (see [below](#if-something-shows-up)).
- **Remove an arrow:** click it.
- **Skip a card:** click it, then press the crossed circle in its panel (or **S**). A bot leaves it out.
- **More:** right-click a card, for example to move it to another step.

<p align="center"><img src="handbook/map-menu.png" alt="Right-click a card" width="760"></p>

**Saving.** Changes are a draft until you press **Save** (or **Ctrl+S**). BDX checks the flow first. If a card is left
hanging or the arrows go round in a circle, those cards turn red and a note says how to fix them.

<p align="center">
  <img src="handbook/map-problem.png" alt="A problem found before saving" width="420">
  &nbsp;
  <img src="handbook/map-saved.png" alt="Saved" width="420">
</p>

### Loops: do a part again

Most jobs do one part over and over: sign in **once**, then look up one order after another. Record that part once, and
show the map where it begins and ends:

1. Drag the blue dot of the part's **last** card back to its **first** card. While you drag, the cards that would be done
   again light up.
2. Say **how many times**, and what each round is for if you like: *order*.
3. Press **Add**, then **Save**.

<p align="center">
  <img src="handbook/map-loop-ask.png" alt="How many times, and what each round is for" width="420">
  &nbsp;
  <img src="handbook/map-loop.png" alt="A loop on the map" width="420">
</p>

The cards in a loop lie on a violet band, with the way back drawn under them and how often it is done. Click that label to
change the loop or remove it. You can also click a card and press **L**.

- **Play uses the same values every round.** You fill in the `.env` once, as before. A loop of 3 is a good test: it shows
  that the job finds its way back.
- **End where you began.** The last card has to leave the screen where the first one needs it: press *Clear*, *Back* or
  *New search* while you record. BDX tells you when the two screens differ.
- **The built code is a real loop**, with comments that say what repeats, which values belong to one round, and where your
  own list goes. See [Build](#12-build-get-a-bot-of-your-own).
- A loop can't lie inside another one. A map can have up to ten, one after the other.

### If something shows up

Real work has surprises, like a "Duplicate order" warning that only shows sometimes. Drag the **amber** dot under a card to
the card the bot should go to **when that happens**, then fill in the sentence:

> After *Submit*, look for the *Duplicate order* dialog. If it **shows up** within **5** seconds, go to *Close*. Do this at
> most **3** times.

The box at the bottom says what the bot will do both ways: when it shows up, and when it does not (then it goes on as
usual). On the map these are amber dashed arrows. One may also go back, even to the first card: *if the sign-in page shows
up, sign in again*.

<p align="center">
  <img src="handbook/map-branch.png" alt="What to look for, where to go, and what happens either way" width="420">
  &nbsp;
  <img src="handbook/map-branch-saved.png" alt="The amber arrow on the map" width="420">
</p>

> **Loop or amber arrow?** A loop **always** goes back, a set number of times. An amber arrow is taken **only** when
> something shows up (or does not).

### Screens

The drawing on a card shows the screen it was on: buttons blue, tables green, and the detected spot in amber. Click a card
to see it larger. For a table row, this is also where you change how the row is found.

<p align="center">
  <img src="handbook/map-screen.png" alt="A card's screen" width="420">
  &nbsp;
  <img src="handbook/map-row-rule.png" alt="Changing a row rule on the map" width="420">
</p>

A weak card (**⚠**) always has its screen, with an amber frame, so you can see at a glance where the click landed. If BDX
could read nothing in the window, it draws the window itself and the place in it. The side panel says what is weak and
what to do about it. On a map you arranged, a drawing only stands where it covers no other card; click the card to see it.

<p align="center"><img src="handbook/map-weak.png" alt="A weak click: where on its window it was detected, and why it is weak" width="760"></p>

Play, the saved folder and the built bot all follow the saved map.

## 11. Play: watch BDX do the work

Press **Play** in the bar at the bottom. That's all: BDX takes the recording as it is now, builds the bot's code and runs
it. Still recording? Play stops the recording first. For an older recording, press **Open**, then **Play**.

**The small player.** BDX's window hides while it plays, so nothing covers the page or the program. A very small player
stays in the corner:

<p align="center">
  <img src="handbook/player.png" alt="The small player while it plays" width="380">
  &nbsp;
  <img src="handbook/player-failed.png" alt="The small player after a step failed" width="380">
</p>

| Part | What it does |
|---|---|
| **The top** | What is being done, how many steps are done, which round of a loop it is in, and the name of the step. Drag it to move the player. |
| **The bars** | One for each step: green when it is done, red where it failed. |
| **■** | Stops. After that it is **▶**: play again. |
| **↻** | Starts again from the first step. |
| **Speed** | From a quarter to four times. It works while it plays, and BDX remembers it. |
| **Report** | Shows when it has ended: every step, what failed and why. |
| **×** | Back to BDX's window. It stops the playing if it is still going. |

The player never takes a click meant for your program: the bot moves it to the other end of the screen first, and it is
left out of the pictures image steps look at.

**Fill in the values.** BDX never kept what you typed, so Play needs it from you: the user name, the password, the order
number. You don't type them in BDX's window. BDX makes a small file called `.env` and opens it in Notepad. Type each value
after its `=`, save the file, and press **Play**.

<p align="center"><img src="handbook/play-values.png" alt="The values the .env still needs, by name" width="300"></p>

The window shows each value's name and whether it is *filled in* or *blank*, never the value itself. The file stays in the
recording's `bot` folder, so you fill it in once. **Play without them** skips the boxes that are blank.

If the website's address had a private number in it, the file also has a `PORTAL_URL` line for the address to open.

> **Sending a recording to someone?** Use **Save**: it leaves the `.env` out. If you zip a recording's folder by
> hand, delete `bot\.env` first.

**The report.** If something can't be found, Play stops at that step and nothing after it runs. The report says which step,
why, and the file and line. It also lists every other step: done (and how long it took), skipped, or not reached. Open it
from the player, or later with the small report icon beside the captured list; a red dot on it means the last play failed.
The copy icon in the report copies it as text.

<p align="center"><img src="handbook/play-report.png" alt="The report of a play that failed" width="300"></p>

## 12. Build: get a bot of your own

Press **Build** in the bar at the bottom (the flow map has the same button). It makes the bot without playing it; Play
makes it by itself. BDX writes a complete bot in a `bot` folder inside
your recording's folder and makes the `.env` its values go in.

<p align="center"><img src="handbook/code-built.png" alt="The bot was built" width="300"></p>

**What you get,** using the order example from section 4:

```
bot/
  main.py                   run this to do the whole job
  tasks/t01_sign_in.py      one file per step you recorded
  tasks/t02_find_the_order.py
  locators.toml             how each thing on the screen is found
  .env                      the values the bot types: you fill this in
  .env.example              the same list, blank, to share
  config.toml               how fast to go, how long to wait
  runtime/                  the engine, copied in so the bot runs on its own
  tests/                    a quick check
```

Each task reads almost like the list in BDX's window:

```python
def run(bot: Bot) -> None:
    bot.web.fill("order_number", bot.value("STEP2_ORDER_NUMBER"))  # Typed into "Order number"
    bot.web.click("search")  # Clicked "Search"
    bot.web.read("status")  # Read "Status" (use what it returns; never log it)
```

And `.env` lists every value, grouped by task, with your hints:

```ini
# Where the portal opens.
PORTAL_URL=https://portal.example.test/login

# ---- Task 1: Sign in ----
# Username
STEP1_USERNAME=
# Password
# A password: keep .env private.
STEP1_PASSWORD=

# ---- Task 2: Find the order ----
# Order number: order number, 8 digits
STEP2_ORDER_NUMBER=
```

**To run the bot:** fill in the blanks in `.env`, save it, and run `python main.py`.

**Changed a file in the bot?** Build again and BDX keeps your version, writing its own new version beside it as
`<file>.new` for you to compare.

## 13. Saving and sharing

- **You never lose work.** BDX saves after every click, in its `autosave` folder: one folder per recording, with
  its steps, its pictures, a readable report and its bot.
- **Save** asks for a name and a description, and saves everything in one tidy folder: the recording, the pictures and the
  bot's code. The place is already picked (`Documents\BDX\saved`); **Change...** picks another. It can make a zip to send.
  Your values (`.env`) are never in it.
- **The copy icon** beside the captured count copies every step in plain words, ready to paste into an AI chat and say
  "build me a bot from this". The copy button on a single capture copies just that one.
- **Open** brings back an earlier recording: add to it, change it or play it. Pick the `recording.txt` in its folder.

<p align="center">
  <img src="handbook/save-folder.png" alt="Save with a name and a description" width="300">
  &nbsp;
  <img src="handbook/save-done.png" alt="Saved" width="300">
</p>

## 14. Your privacy

BDX was built for work where screens show private details. These promises hold everywhere:

1. **What you type is never read.** BDX only notes *that* you typed into a box. The values Play and
   the bot need are typed by you in a `.env` file that stays on your computer. BDX reads it when playing starts and never
   shows, logs or copies a value. Save and its zip leave it out.
2. **Every piece of text is checked before it's kept.** Labels, headings, menu items, window titles, notes and step
   names all go through a privacy check. Anything that looks like a person's name, an ID number, a date, an email, a
   phone number or a password is dropped.
3. **No full screenshots are kept.** A picture is only saved when you snip it, and only after it's been checked. An area
   picture is kept only when you ask for it, after you black out what is personal and BDX reads it clean.
4. **Your Windows user name is hidden** in every path BDX saves.
5. **Web addresses lose their private parts.** Numbers and IDs in an address become `:id`, and the part after `?` is
   never kept.

## 15. Window options

- **Blur** (the drop button): on Windows 11 the windows behind BDX show through, softly blurred. Off means solid, no
  motion, and a flow map that stands still. BDX turns it off by itself on remote desktops, virtual machines and computers
  with few processor cores. Press the button to choose yourself; BDX remembers.
- **Pin** keeps BDX above every other window.
- **A short screen?** The list gets shorter; nothing else is squashed.

## 16. Keyboard shortcuts

| Keys | What they do | Where |
|---|---|---|
| **Ctrl+Alt+P** | Pause or resume recording | Anywhere |
| **Ctrl+Alt+W** | Record a wait step for what's under the mouse | Anywhere, while recording |
| **Ctrl+Alt+S** | Open the Snip tool | Anywhere, while recording |
| **Ctrl+S** | Save the flow | Flow map |
| **T** | Tilt the map, and back | Flow map |
| **F** | Show every card | Flow map |
| **S** | Skip the selected card, or keep it | Flow map |
| **L** | Do a part again, from the selected card | Flow map |
| **B** | If something shows up, after the selected card | Flow map |

## 17. When something goes wrong

| What you see | What to do |
|---|---|
| BDX feels slow | Turn the blur off (the drop button). |
| "A package is missing" (source folder) | Run `Setup BDX.bat` again. `BDX.bat` tells you when the requirements changed. |
| "Install the web pack" | Press **Install**, or run the command in `commands.txt`. With no internet, use the full download. |
| Python "could not set up" (source folder) | `Setup BDX.bat` needs to write to `%LOCALAPPDATA%\BDX`. Or use `BDX.exe`, which needs no setup. |
| The browser doesn't open | Make sure you typed an address and Edge is installed. Run `BDX.exe --check` to see what's missing. |
| A capture has a **⚠** | Press it to see what was saved and why. Usually a note, a different row rule, or a snip fixes it. |
| Clicks in a program aren't recorded properly | The program may be running as administrator. Start BDX as administrator too. |
| Play stops in the second round of a loop | The loop's last card doesn't come back to where its first one is done. End the loop with *Back*, *Clear* or *New search*. |
| Play stops at a step | Open the report: it says why, and where in the code. The page may have changed; record that step again, or fix it on the map. |
| A snip is refused | The picture may show private text, or this PC has no Windows text reader. Snip a tighter area. |
| "Not reopened: ... open in another program" | A sync app or virus scanner has the file open. Wait a moment, then reopen. |

---

<p align="center"><sub>BDX · Browser &amp; Desktop eXtractor · developed by <a href="https://ydulaj.com"><b>Yasitha Dulaj</b></a></sub></p>
