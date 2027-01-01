# Changelog

## 0.2.14 - 2027-01-01

- **Loops on the map.** Record a job once, then say which part is done again: drag a line from a card back to an earlier one
  and choose how many times. The sign-in is done once, the middle part again and again. The map shows the part on a violet
  band, with the way back and a counter.
- **Play goes round.** It uses the same values every round, so the `.env` stays as it was. The small player says which round
  it is in, and so does the report when a step fails.
- **The built code knows it is a loop.** `main.py` has a real `for`, with comments that say what repeats, which values belong
  to one round, what a round reads, and where your own list goes. The saved recording and the text for an AI say the same.
- **BDX looks ahead.** When the last card of a loop does not come back to the screen where the first one is done, the map
  says so before you add it.
- **Branches make sense now.** They are called **If something shows up**, and the dialog says what the bot does both ways:
  when it shows up, and when it does not. One may lead back to the very first card, to sign in again.
- **Removing a capture keeps the flow whole.** The arrows close over it, and a loop it ended is one card shorter.
- **Documentation is one click away.** The book button at the top opens it in your browser, with a demo of every button.
  The name at the bottom opens the author's page.
- **Copying is quiet.** In BDX.exe, copying no longer shows a black window for a moment.
- **Windows open whole on a slow computer.** When BDX was busy, the map could open without its colours or not react at all.

## 0.2.13 - 2026-12-31

- **Click is there, and already chosen.** While you record, a card shows how things are captured. **Click** is on by itself,
  with your shortcuts: nothing to press. The six other ways stand beside it, marked **Image based**.
- **Every way explains itself.** A small drawing and one line say what it does. The **i** button says when to use it and how
  it goes, step by step, and for Click how BDX knows what you clicked. *Anchor* is now called **Beside**.
- **The snip window has the new look.** It asks for one thing at a time and shows which steps are left. What the bot does is
  picked with icons, and what you rarely need is under **More options**.
- **A better small player.** It shows what kind of step is being done and the name of the step, one small bar for each step
  (green when it is done, red where it failed), the whole reason when something fails, and a **Report** button at the end.

## 0.2.12 - 2026-12-31

- **The screens are back on the map.** Where the flow comes to a new screen, the card shows a drawing of it again, in
  colour, with the spot that was detected lit in amber. The **Screens** button hides them.
- **A weak capture always shows where it was.** Its screen stands on its card, also when the card before it was on the same
  screen. When nothing in a window could be read, you see the window itself and the place in it.
- **The same drawing in the list.** Open a capture with **▸** or **⚠** and see its screen with the spot, while you can still
  record it again.
- **The map says why a card is weak**, in one line in its side panel, and it opens in a larger window.
- **No screen is lost after a pause.** What you recorded on a web page after a pause on it, or in a second recording of a page
  that stayed open, was kept without its screen.

## 0.2.11 - 2026-12-31

- **The flow map looks like the main window.** Same colours, same buttons, same calm. It opens from straight above, step
  by step, with clear names and arrows that never cross a card.
- **A long recording stays readable.** A step with many cards goes on a next line, so the whole flow is much larger when the
  window shows all of it.
- **Icons instead of words.** The map's buttons are icons with a short tip: what you do with the flow is at the top right,
  how you look at it is in a small bar at the bottom. The strip of instructions is gone.
- **A light runs along the flow**, from the first card to the last, so the order is easy to follow. It stops in light mode
  and when Windows is set to show fewer animations.
- **The side panel does more.** Click a card to see its screen, skip it, unlink it, or give it a branch.
- **Tilt** (**T**) shows the map from the side, and **Screens** stands a drawing of each screen behind its cards.
- **Lighter to draw.** A map with many cards moves smoothly on a computer without a graphics card, and **Fly through** no
  longer shows an empty floor between two cards there.

## 0.2.10 - 2026-12-25

- **A better window.** The recording's name is on top: click it to change it. One card records, with the round button first.
  The step list sits beside the captures it is about, and the card turns red while recording and amber while paused.
- **Tried from start to end, with a real mouse.** The whole app now works through a made-up website and a made-up program
  on a clean computer before a release. The next points are what that test and a review of the code found.
- **Open works again.** The button did nothing since 0.2.8, and neither did picking a web pack from a file. An opened
  recording also brings its address or program back, so you can go on recording at once. A press that fails now says so,
  always.
- **Tables in older Windows programs.** Many programs draw a table that tells other programs nothing about its rows. BDX
  reads those too now, and finds a row by its value when the rows have moved.
- **The right item of a drop-down menu.** Some menus answer for all their items at once, so the wrong one was pressed. The
  item itself is recorded now.
- **A drag inside one area** goes from where you picked it up to where you let go, not from the middle to the middle.
- **Work in more than one tab** is recorded and played in the same tabs. Edge's own list of downloads is not a tab.
- **Two rows of a table ask for two values**, and a cell with several buttons remembers which one you pressed.
- **What opened or closed is listed once**, right after the click that did it, however quick your next click is.
- **Quick clicks in a program are kept**, also on a slow computer. BDX notes each click at once and reads it in its own
  turn. The first click of a recording is read five times faster, and an item of a menu that closed already keeps its name.
- **The snip tool always covers the whole screen.** Sometimes it stayed small, and what you marked was somewhere else.
- **Pressing what you just snipped** is the snip itself. It is not written down a second time.
- **Typing right after a pause is recorded**, also when the cursor was in the box already.
- **Menus that open when you point at them** are recorded on older pages too, by their own name.
- **Easier to read.** On the map a step's title is no longer hidden behind a screen, and a program's area with no name is
  called "Dock", not "pnlDock".
- **Clear reasons.** When a bot stops, it says that a button is hidden, greyed out or covered, and which step it was. A date
  or a time that a box does not take stops the bot with a hint.
- **The last click is not lost.** A bot waits for what its last click sent before it closes the browser.

## 0.2.9 - 2026-12-25

- **One window.** The Record and Play switch is gone. Play is a button in the bar at the bottom: Open, Map, Build, Play,
  Save.
- **BDX gets out of the way while it plays.** The window hides, and a very small player stays in the corner: the step being
  done, stop, start again, and a bar that changes the speed while it plays. The bot moves the player aside before it clicks
  underneath it.
- **A report after every play.** A small button lists every step: done and how long it took, failed and why, skipped or not
  reached. It can be copied as text.
- **The blur works.** When BDX had started without it, its button could do nothing until the next start, and Windows turned
  the blur grey as soon as another program was used. One button now turns the blur and all movement on and off.
- **A calmer look.** One quiet colour for what matters, red only for recording, even gaps, and short texts. The Save button
  no longer shouts, and Map has a new icon.
- **Weak captures are counted.** A warning sign with a number beside the captured count replaces the "found again" text.
  Press it to see why. Each weak capture still has its own sign.
- **Copy is an icon** beside the count. It copies every step.
- **A new app icon** on a clear background.
- **A file someone sent you opens like any other recording.** It gets its own folder, so it can be added to, changed and
  saved.
- **The bot's speed can be a number** in `config.toml`: `2` is twice as fast.

## 0.2.8 - 2026-12-25

- **Play always builds first.** There were two ways to play, and they could behave differently. Now there is one: Play builds
  the bot's code from the recording as it is now, then runs it. The Code card and "Build & play" are gone.
- **Play knows when you recorded more.** The button at the top lights up and says how many steps are new. Press it to load
  them, or just press Play.
- **Every click reaches the program.** BDX stays on top of other windows. When it lay over the program being played, the
  clicks landed on BDX and the program never got them. BDX now steps aside while a Windows program is played, and goes back
  on top afterwards.
- **One bar in Record and Play: Open, Map, Build, Save.** Above it, when the recording was last saved and where.
- **Every recording has a name and one folder.** The name counts up by itself until you type your own. The folder holds the
  steps, the pictures, the report and the bot's code. The bin beside the name moves it all to the Recycle Bin, after asking.
- **Save asks for a name and a description.** The place is already picked (`Documents\BDX\saved`). The bot's code is saved
  too, never the `.env` with your values.
- **Notes are typed in place**, on the step or the capture itself.
- **More room for the captured list.** The upper part of Record is a few compact lines.
- **A recording started in the same second as another one gets its own folder.** They used to share one.

## 0.2.7 - 2026-12-25

- **Stop always stops.** A double click on the round button could start two recordings at once. Stop ended one, the other went
  on: the window kept saying it was recording and Play stayed empty. Only one recording can start now, a double click counts
  once, and a recording that hangs is let go.
- **Stop asks where to save.** The save sheet opens by itself, with the name ready to type. The button is now just "Save".
- **Play has the recording you just made.** It is loaded when you open Play. While you are still recording, "Stop and play
  current recording" ends it and loads every step, and after opening a saved file one button goes back to it.
- **The round button blinks slowly while recording**, in light mode too.

## 0.2.6 - 2026-12-24

- **Pictures are kept on slow computers too.** The first time Windows' text reader is used it can take a while to start. BDX
  gave up after 10 seconds, said the reader was not on the computer and refused the picture. It now gets the reader ready
  when the snip tool opens and gives the first read up to a minute. If there is still no answer it says so and asks you to
  try again. A picture that could not be read is still never kept.
- **Web steps keep their order on slow pages.** BDX read a page's title before it recorded that the page opened, so something
  clicked or filled in meanwhile could be recorded first and play in the wrong order.
- **A recording that cannot start says so.** When the browser failed to open at once, BDX could go on showing that it was
  recording.

## 0.2.5 - 2026-12-24

- **No boxes to type values in.** Play no longer asks for user names and passwords in BDX's window. It makes a `.env` in the
  recording's `bot` folder, opens it in Notepad and asks you to fill it in and save it. The window shows only each name and
  whether it is filled in. Play, Build & play and the bot all read that one file; Save folder and its zip leave it out.
- **Clicks that closed a dialog are recorded.** A button such as OK that closes its window at once was recorded as whatever was
  behind it. BDX now looks at what is under the mouse before the press. In recordings made before, such a click is
  recognised and played at its place in the dialog.
- **Every step plays.** Play waits for the program as long as the recording did, finds windows whose class changes on each
  run (which stopped picture steps), tells controls that share an id apart, and waits while a closing dialog still holds
  the main window. The steps list is above the code and says how many there are to do.
- **Code for each way of recording.** The built bot has its own line for a menu item, a grid cell, a place in a window, a
  picture, words, a colour and an SAP control, and `locators.toml` says how each thing is found.
- **Two downloads, each with its commands.** With the web pack inside (`-full`), or without it. Both have a `commands.txt` with
  what to run to install the web pack (`BDX.exe --web-pack`, or pip) and the `requirements.txt` it needs.
- **The bot starts the program.** By its path, or by its name when Windows or Program Files knows it.
