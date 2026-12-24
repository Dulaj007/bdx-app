# Changelog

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
