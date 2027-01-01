# BDX 0.2.14, tried from start to end

This page shows what BDX does by using all of it, once, for real. It is a test and a tour at the same time.

A script with a **real mouse and keyboard** used the finished `BDX.exe`, built the same way as the download, on a clean Windows computer, the way a person
would:
it opened BDX for the first time, recorded a job on a website and one in a Windows program, let BDX play both back, changed
things on purpose, built the bot, saved it and opened it again. After every step it checked that the right thing had happened.
The pictures are of that computer's screen, taken while it ran.

**80 checks, all passed.** The website, the program, the names and the numbers in the pictures are made up for this test.

| Part | What was tried | Checks |
|---|---|---:|
| [Opening](#opening-bdx-for-the-first-time) | The first start, the tour, the buttons at the top, and what each choice shows | 13 |
| [A website](#recording-a-job-on-a-website) | Recording, looking at the steps, playing, playing when things changed | 25 |
| [Map, bot and folder](#the-flow-map) | The flow map, the bot's code, saving, opening, deleting, a free recording | 20 |
| [A Windows program](#recording-a-job-in-a-windows-program) | Menus, windows, tables, shortcuts and dragging | 7 |
| [Pictures](#finding-things-by-how-they-look) | The six ways to find something by how it looks | 15 |

---

## Opening BDX for the first time

No installing: unzip, double-click. A short tour starts by itself and points at each part of the window.

<table><tr><td align="center" valign="top" width="33%"><img src="live/opening_tour.png" alt="The tour starts by itself the first time." width="270"><br><sub>The tour starts by itself the first time.</sub></td><td align="center" valign="top" width="33%"><img src="live/opening_window.png" alt="The window: one card to record, one list, one bar." width="270"><br><sub>The window: one card to record, one list, one bar.</sub></td><td align="center" valign="top" width="33%"><img src="live/opening_desktop.png" alt="Desktop: pick a program, or use one that is open." width="270"><br><sub>Desktop: pick a program, or use one that is open.</sub></td></tr></table>

<details>
<summary>The 13 checks of this part</summary>

- ✅ BDX checks itself and finds every part working
- ✅ The tour shows ten things, one at a time, and ends
- ✅ The help button lists every tour
- ✅ The blur button changes the look of the window
- ✅ Pressed again it is back as it was
- ✅ The window stays on top of the others from the start
- ✅ The pin lets it go behind other windows
- ✅ Pressed again it stays on top
- ✅ Recording a website asks for its address first, and opens no browser
- ✅ Desktop shows the program's box with Browse, and the snip tools
- ✅ Free takes the steps away
- ✅ The recording's name can be typed before anything is recorded
- ✅ Nothing went wrong behind the window: its log has no error

</details>

## Recording a job on a website

The job: sign in, search the orders, tick one, open another in a second tab, change its amount, open a report from a menu,
drag a card, approve, wait for the answer, and download the list. BDX sits beside the browser and writes down each step.

<p align="center"><img src="live/web_typing.png" alt="Typing in the website. BDX notes which box, never what was typed." width="860"><br><sub>Typing in the website. BDX notes which box, never what was typed.</sub></p>

<p align="center"><img src="live/web_recorded.png" alt="The whole job: a second tab, a menu, dragging, a question the browser asks, a wait and a download." width="860"><br><sub>The whole job: a second tab, a menu, dragging, a question the browser asks, a wait and a download.</sub></p>

Nothing typed is kept. After the recording the test searched every file BDX had written for the user name, the password and
the amount: none of them was there.

<table><tr><td align="center" valign="top" width="33%"><img src="live/web_paused.png" alt="Paused with Ctrl+Alt+P: nothing done now is recorded." width="270"><br><sub>Paused with Ctrl+Alt+P: nothing done now is recorded.</sub></td><td align="center" valign="top" width="33%"><img src="live/web_details.png" alt="Open a step to see how a bot finds it again." width="270"><br><sub>Open a step to see how a bot finds it again.</sub></td><td align="center" valign="top" width="33%"><img src="live/web_note_refused.png" alt="A note with personal details in it is refused." width="270"><br><sub>A note with personal details in it is refused.</sub></td></tr></table>

## Playing it back

Play builds the bot and runs it. First it asks for the values that were typed. They go in a small text file on your own
computer, and only the bot reads them.

<p align="center"><img src="live/web_values.png" alt="What goes in each box is typed in Notepad, once. BDX only shows what is still blank." width="860"><br><sub>What goes in each box is typed in Notepad, once. BDX only shows what is still blank.</sub></p>

BDX then gets out of the way. A very small player shows the step, with stop, start again and a speed bar. It keeps itself out
of screen pictures, so a bot that looks at the screen never sees it. (This picture was taken from inside the player.)

<p align="center"><img src="live/web_player.png" alt="The small player while a bot works" width="380"></p>

<table><tr><td align="center" valign="top" width="50%"><img src="live/web_report.png" alt="Afterwards: every step, and how long it took." width="270"><br><sub>Afterwards: every step, and how long it took.</sub></td><td align="center" valign="top" width="50%"><img src="live/web_report_failed.png" alt="When something is wrong: which step, and why." width="270"><br><sub>When something is wrong: which step, and why.</sub></td></tr></table>

The website kept its own list of what was done to it. The bot's list was **the same as the person's**, line for line. Then the
test made it harder:

- **The table was in another order.** The bot still ticked and opened the right orders, because it looks for the order
  number, not for the fourth row.
- **The Approve button was hidden.** The bot stopped there, said *"It is on the page, but it is hidden"*, and did nothing
  after it.

<details>
<summary>The 25 checks of this part</summary>

- ✅ Pressing the big button opens the browser at the address and starts recording
- ✅ A second step was started and the new captures went into it
- ✅ While it is paused nothing is captured
- ✅ The same keys go on recording
- ✅ The portal heard the whole job from the person
- ✅ Stopping closes the browser and keeps the recording
- ✅ Nothing that was typed is in any file BDX wrote
- ✅ A capture opens and tells how it is found
- ✅ A note with personal details in it is refused
- ✅ A plain note is kept with the capture
- ✅ A box can say what kind of value belongs in it
- ✅ One capture can be copied
- ✅ The whole recording can be copied, for a developer or a chat with an AI
- ✅ A row in a table is found by a value in it, not by its place
- ✅ Play asks for exactly the values that were typed
- ✅ Back in BDX every value is marked as filled in
- ✅ BDX's window hides and the small player is there instead
- ✅ Stop stops it
- ✅ The speed changes while it plays
- ✅ Started again, it plays to the end
- ✅ The bot did in the portal exactly what the person did
- ✅ The report says every step was done
- ✅ With the table in another order it still picks and opens the right orders
- ✅ When a button is gone it stops there and says which step
- ✅ Nothing after that step was done

</details>

## The flow map

Every step is a card. Cards can be skipped and put in another order. A part can be done again in a loop, and the bot can go
somewhere else *if something shows up*.

<p align="center"><img src="live/map_open.png" alt="The whole recording as a map: 22 cards in three steps, in the order the bot follows." width="860"><br><sub>The whole recording as a map: 22 cards in three steps, in the order the bot follows.</sub></p>

<p align="center"><img src="live/map_screen.png" alt="Click a card to see its screen, drawn from what was recorded, with the detected spot lit." width="860"><br><sub>Click a card to see its screen, drawn from what was recorded, with the detected spot lit.</sub></p>

<p align="center"><img src="live/map_menu.png" alt="Right-click a card to skip it, start a loop, say what to do if something shows up, or move it to another step." width="860"><br><sub>Right-click a card to skip it, start a loop, say what to do if something shows up, or move it to another step.</sub></p>

<p align="center"><img src="live/map_loop_asks.png" alt="A line dragged back to an earlier card: which part is done again, and how many times." width="860"><br><sub>A line dragged back to an earlier card: which part is done again, and how many times.</sub></p>

<p align="center"><img src="live/map_loop.png" alt="Saved: the part that repeats lies on a violet band, with the way back and the counter." width="860"><br><sub>Saved: the part that repeats lies on a violet band, with the way back and the counter.</sub></p>

Played with that loop, the bot did the part twice with the same values, and the rest once. The small player says which round it is:

<p align="center"><img src="live/web_player_round.png" alt="The small player in the second round of a loop" width="380"></p>

<p align="center"><img src="live/map_branch.png" alt="If something shows up: what to look for, for how long, where to go then, and what happens when it does not." width="860"><br><sub>If something shows up: what to look for, for how long, where to go then, and what happens when it does not.</sub></p>

<p align="center"><img src="live/map_fly.png" alt="Fly through: from card to card along the flow." width="860"><br><sub>Fly through: from card to card along the flow.</sub></p>

## The bot, the folder, and back again

**Build** writes a small Python project with one file per step. The test ran that bot on its own, without BDX, and it did the
same job again. **Save** puts the recording, plain instructions, the pictures and the bot in one folder, and in a `.zip` if
you want to send it. The file with your values is never in the `.zip`.

<table><tr><td align="center" valign="top" width="33%"><img src="live/save_form.png" alt="Save asks for a name and what the job is for." width="270"><br><sub>Save asks for a name and what the job is for.</sub></td><td align="center" valign="top" width="33%"><img src="live/save_done.png" alt="One folder, and a .zip to send." width="270"><br><sub>One folder, and a .zip to send.</sub></td><td align="center" valign="top" width="33%"><img src="live/delete.png" alt="Deleting asks first, and uses the Recycle Bin." width="270"><br><sub>Deleting asks first, and uses the Recycle Bin.</sub></td></tr></table>

<p align="center"><img src="live/free.png" alt="Free: one plain list, for when you do not need steps." width="860"><br><sub>Free: one plain list, for when you do not need steps.</sub></p>

<details>
<summary>The 20 checks of this part</summary>

- ✅ The map shows a card for every capture a bot does
- ✅ With all of them in view, a card is still large enough to read
- ✅ Each new screen is drawn on a card, with the detected spot on it
- ✅ The changed flow is saved
- ✅ One press puts the recorded order back
- ✅ A line dragged back to an earlier card makes that part a loop
- ✅ Played, the part in the loop is done twice with the same values, and the rest once
- ✅ Build writes a Python project with one file per step
- ✅ The bot runs on its own, without BDX, and does the same job
- ✅ The bot's own test passes
- ✅ The folder and the .zip hold the recording, the instructions and the bot
- ✅ The .env with the values is not in the .zip
- ✅ Still nothing that was typed is in any file BDX wrote
- ✅ New recording empties the window and keeps the last one
- ✅ Opened again from its folder, every step is back
- ✅ One capture can be taken out
- ✅ Deleted, the window is empty
- ✅ Free records in a browser that stays open
- ✅ Free makes one plain list
- ✅ Nothing went wrong behind the window: its log has no error

</details>

## Recording a job in a Windows program

The program is an ordinary order form with a menu, a second window, a table and an area it draws itself.

<p align="center"><img src="live/desktop_recorded.png" alt="Boxes, a list, a menu, a window that opened and closed, a row of a table, Ctrl+S and a drag." width="860"><br><sub>Boxes, a list, a menu, a window that opened and closed, a row of a table, Ctrl+S and a drag.</sub></p>

<p align="center"><img src="live/desktop_playing.png" alt="The bot does it again, in a table whose rows are in another order." width="860"><br><sub>The bot does it again, in a table whose rows are in another order.</sub></p>

<table><tr><td align="center" valign="top" width="50%"><img src="live/desktop_report.png" alt="Its report." width="270"><br><sub>Its report.</sub></td><td align="center" valign="top" width="50%"><img src="live/images_report.png" alt="The report of the next part." width="270"><br><sub>The report of the next part.</sub></td></tr></table>

<details>
<summary>The 7 checks of this part</summary>

- ✅ The program heard the whole job from the person
- ✅ Nothing that was typed is in any file BDX wrote
- ✅ Play asks for exactly the values that were typed
- ✅ Back in BDX every value is marked as filled in
- ✅ The bot plays to the end
- ✅ The bot did in the program exactly what the person did, although the rows were in another order
- ✅ Nothing went wrong behind the window: its log has no error

</details>

## Finding things by how they look

**Click** is on by itself while you record. Some programs draw their own buttons and tell Windows nothing about them: for
those there are six image ways. Pick one, press **Snip**, and mark what the bot should look for on the frozen screen. The
test used all six.

<table><tr><td align="center" valign="top" width="100%"><img src="live/ways.png" alt="Click is chosen by itself. The i button says how each way works." width="270"><br><sub>Click is chosen by itself. The i button says how each way works.</sub></td></tr></table>

<p align="center"><img src="live/snip_region.png" alt="Picture: mark the button. The bot looks in the area around it first." width="860"><br><sub>Picture: mark the button. The bot looks in the area around it first.</sub></p>

<p align="center"><img src="live/snip_words.png" alt="Words: BDX reads the area, and you pick the words to find." width="860"><br><sub>Words: BDX reads the area, and you pick the words to find.</sub></p>

<p align="center"><img src="live/snip_anchor.png" alt="Beside: something steady, and the place next to it." width="860"><br><sub>Beside: something steady, and the place next to it.</sub></p>

<p align="center"><img src="live/snip_colour.png" alt="Colour: is the light green?" width="860"><br><sub>Colour: is the light green?</sub></p>

You can keep a picture of the area too. It is checked, and you black out what nobody should see before anything is saved.

<p align="center"><img src="live/snip_blackout.png" alt="The driver's name is blacked out before the picture is kept." width="860"><br><sub>The driver's name is blacked out before the picture is kept.</sub></p>

<p align="center"><img src="live/images_recorded.png" alt="All six in the list: a screen, a picture, a change, words, a place beside a label, and a colour." width="860"><br><sub>All six in the list: a screen, a picture, a change, words, a place beside a label, and a colour.</sub></p>

<details>
<summary>The 15 checks of this part</summary>

- ✅ Browse puts the program's path in the box
- ✅ Click is chosen by itself, and says how it knows what was clicked
- ✅ Windows' text reader is there to read words on the screen
- ✅ Screen: checks the right screen is showing
- ✅ Picture: a button found by how it looks, with the area's picture blacked out first
- ✅ Only the small picture and the blacked-out area are kept
- ✅ Change: waits until an area changes or stops changing
- ✅ Words: a button found by the words on it
- ✅ Anchor: a place found from a label beside it
- ✅ Colour: checks a status light
- ✅ The program heard the two presses the person made
- ✅ Pressing what was just snipped is not written down a second time
- ✅ The bot finds all six on the screen and finishes
- ✅ The bot pressed what the person marked
- ✅ Nothing went wrong behind the window: its log has no error

</details>

---

## What this test found

A test is only worth something if it finds what is wrong. The first time it ran, for 0.2.10, it found these. All of them were
fixed in that version, and every check passes in 0.2.14:

- **Open did nothing.** The button had stopped working in 0.2.8 and nobody was told. It opens files again, and a press that
  fails always says so now.
- **The wrong row or menu item** could be picked in some older Windows programs, and a drag inside one area went nowhere.
- **A quick second click in a program could be lost** on a slow computer, because BDX was still reading the first one.
- **What opened after a quick second click** was listed before that click, and sometimes twice.
- **The snip tool** sometimes stayed small instead of covering the screen.
- **Edge's list of downloads** was taken for a new tab.

Everything else that changed is in [what's new](../CHANGELOG.md).

## What this test does not show

- It ran on one computer with one screen: Windows Server 2025, which has the same core as Windows 11 24H2. Other screen sizes,
  several screens and remote desktops were not part of it.
- The website and the program were made for the test. Real ones hold surprises. That is what the ⚠ beside a step and the
  report after a play are for.
- Programs that draw everything themselves or run somewhere else (SAP, Java, Citrix) were not tried here. For those, start
  with the six picture ways.

How to do each of these things yourself is in the [handbook](HANDBOOK.md).
