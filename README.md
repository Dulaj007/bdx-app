<p align="center"><img src="brand/bdx-logo.png" alt="BDX" width="420"></p>

<p align="center"><b>Browser &amp; Desktop eXtractor</b><br>Show BDX how a job is done once. Get the steps, a map of them, and a bot that does it again.</p>

<p align="center"><sub>Developed by <a href="https://ydulaj.com"><b>Yasitha Dulaj</b></a></sub></p>

<p align="center"><a href="https://github.com/Dulaj007/bdx-app/releases/latest"><b>⬇ Download BDX</b></a> · <a href="https://dulaj007.github.io/bdx-site/"><b>🌐 Website</b></a> · <a href="https://dulaj007.github.io/bdx-site/documentation/"><b>▶ Every button, with demos</b></a> · <a href="docs/HANDBOOK.md"><b>📖 Handbook</b></a> · <a href="docs/LIVE_TEST.md"><b>🎬 See it work</b></a> · <a href="CHANGELOG.md"><b>What's new</b></a></p>

---

## What is BDX?

BDX is a small window that sits beside a website or a Windows program while you work. Every click you make becomes a
**step**: which button, which box, which screen, and how to find each one again next time.

From those steps BDX can:

- ▶️ **play the job back** on its own, so you can see it works;
- 🗺️ **draw it as a flow map** you can rearrange: repeat a part in a loop, or say "if this message shows up, do that";
- 📁 **save it as a tidy folder** with plain-word instructions for a developer or an AI chat;
- 🤖 **build the bot for you**: a small, ordinary Python project with one file per step.

**It never records what you type.** Not passwords, not names, not numbers. Only *where* you typed.

<p align="center">
  <img src="docs/handbook/record-ready.png" alt="BDX ready to record" width="260">
  &nbsp;
  <img src="docs/handbook/capture-details.png" alt="A capture opened to show what was saved" width="260">
  &nbsp;
  <img src="docs/handbook/play-report.png" alt="The report of a play: what was done, what failed and why" width="260">
</p>

## Try it in two steps

1. Download **`bdx-0.2.14-windows-full.zip`** (about 75 MB, everything inside) from the
   [latest release](https://github.com/Dulaj007/bdx-app/releases/latest) and unzip it anywhere: your Desktop, a
   USB stick, or a shared network folder.
2. Double-click **`BDX.exe`**. If Windows SmartScreen asks, choose *More info*, then *Run anyway*.

BDX opens in about a second. No Python, no installing, no admin rights, no internet. Web recording is already built in
(keep the `packs` folder next to `BDX.exe`). Your recordings go in `Documents\BDX`. A short guided tour shows you around
the first time.

**You need:** Windows 10 or 11. For websites, Microsoft Edge (it comes with Windows).

**Only recording programs?** The smaller `bdx-0.2.14-windows.zip` (32 MB) is enough; for websites, run the
command in its `commands.txt` once, or let BDX install the web pack the first time you record a website.

## Which download?

| Download | Size | Records and plays | Needs |
|---|---|---|---|
| **`bdx-0.2.14-windows-full.zip`** | 75 MB | Windows programs **and** websites | nothing |
| `bdx-0.2.14-windows.zip` | 32 MB | Windows programs; websites after one command | the web pack: run the command in `commands.txt` |

Both hold `commands.txt` (what to run to install the web pack) and `requirements.txt` (what it installs).

## What you can do

| | |
|---|---|
| 🔴 **Record** | Websites (**Web**) and any Windows program (**Desktop**). Clicks and shortcuts are captured as they happen. |
| 🔍 **Check each capture** | A ⚠ on a capture a bot may not find again, with a count at the top, and a ▸ that draws its screen with the detected spot lit, and shows what was saved. |
| 🧩 **Steps and notes** | Group clicks into steps like *Sign in* and *Search*, and say what each one is for. |
| ⏸️ **Pause and wait** | Pause with Ctrl+Alt+P, add a wait with Ctrl+Alt+W. |
| 📋 **Tables** | A click in a row becomes "the row where *Order #* is ...", in websites, new programs and older ones. The bot finds that row again when the list has changed. |
| 🗂️ **Tabs and windows** | Work in several browser tabs, menus and pop-up windows is recorded in order, and played in the same ones. |
| 🖼️ **Click, and six image ways** | Click is on by itself. For what a click can't read: find it by its picture, its words, a place beside a label, the right screen, a change or a colour. Each way explains itself. |
| 💧 **Blur** | The windows behind BDX show through on Windows 11. One button turns it and all motion off; on slow computers and remote desktops it starts off. |
| 🗺️ **Flow map** | Drag cards into order, skip one, say what to do if something shows up, and see each screen drawn on its card with the spot that was detected. |
| 🔁 **Loops** | Sign in once, then do the middle part again and again: drag a line from a card back to an earlier one and say how many times. Play goes round, and the built bot has a real loop. |
| ▶️ **Play** | One button. BDX hides and a small player shows what is being done, one bar for each step, with stop, start again and the speed. Afterwards a report says what was done, what failed and why. |
| 🤖 **Build** | A complete Python bot. **Play** builds it by itself and runs its own code, so what you watch is what you get. |
| 📁 **Save and share** | Autosave, project folders and zips, and one icon that copies every step for an AI chat. |

Nothing can name a button? Pick an image way, press **Snip**, and mark it. BDX shows what the bot will look for before you save it:

<p align="center">
  <img src="docs/handbook/record-snip.png" alt="An image way chosen, with its Snip button" width="240">
  &nbsp;
  <img src="docs/handbook/snip-panel.png" alt="Snipping a picture: what the bot will look for, and what it does then" width="560">
</p>

While it plays, only this small player is on the screen:

<p align="center"><img src="docs/handbook/player.png" alt="The small player: the step being done, stop, start again and the speed" width="380"></p>

And the map shows the whole job at a glance:

<p align="center"><img src="docs/handbook/map-weak.png" alt="The flow map: each new screen is drawn on its card, with the detected spot lit" width="760"></p>

A part that is done again stands on a violet band, with the way back and how many times:

<p align="center"><img src="docs/handbook/map-loop.png" alt="A loop on the flow map: the part that repeats, the way back and the counter" width="760"></p>

Every feature is explained step by step, with pictures, in the **[handbook](docs/HANDBOOK.md)**.

## See it work

Before each release, a script with a real mouse and keyboard uses the finished `BDX.exe` on a clean Windows computer: it
records a job on a website and one in a Windows program, plays both back, changes things on purpose, and builds and runs the
bot. **[See the whole test, with pictures](docs/LIVE_TEST.md)**: what BDX does, what the test found, and what it does not cover.

<p align="center"><a href="docs/LIVE_TEST.md"><img src="docs/live/web_recorded.png" alt="BDX beside a website, with the whole job recorded" width="700"></a></p>

## Your privacy

- What you type is **never read**. The values Play needs are typed by you in a `.env` file that stays on your computer;
  BDX never shows, logs or copies them.
- Every label, heading, note and window title is **checked before it's kept**. Anything that looks like a name, an ID,
  a date, an email, a phone number or a password is dropped.
- **No full screenshots** are kept: only pictures you snip, and only after they're checked.
- Your **Windows user name is hidden** in every path BDX saves.

## Where to find everything

| | |
|---|---|
| **Downloads** | The [latest release](https://github.com/Dulaj007/bdx-app/releases/latest), and [every version before it](https://github.com/Dulaj007/bdx-app/releases) |
| **How to use it** | The [handbook](docs/HANDBOOK.md), from the first recording to the built bot |
| **Proof that it works** | The [live test](docs/LIVE_TEST.md), with pictures |
| **What changed** | The [changelog](CHANGELOG.md) |
| **Problems and ideas** | The [issues](https://github.com/Dulaj007/bdx-app/issues) |

The source code of BDX is kept in a separate private repository. Each version is tested there first, and the same files
are then published here.

## Questions and problems

Found a bug or have an idea? [Open an issue](https://github.com/Dulaj007/bdx-app/issues). The handbook's
[troubleshooting table](docs/HANDBOOK.md#17-when-something-goes-wrong) covers the common ones.

---

<p align="center"><sub>BDX is developed by <a href="https://ydulaj.com"><b>Yasitha Dulaj</b></a>. This repository holds the downloads and the handbook.</sub></p>
