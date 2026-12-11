# Hand-off: Final Cut Pro

Final Cut Pro can't be controlled from outside, but it imports FCPXML. You write a small `.fcpxml` file that brings the song in as a clip, with the receipt text in the clip's notes and the marker on the clip, and the user imports it. It needs Final Cut Pro 10.6 or later (FCPXML 1.10). Not yet tried in Final Cut.

1. **Read the file's length and format.** Final Cut runs only on macOS, which has `afinfo`:

   ```sh
   afinfo "<file>"
   ```

   Take the estimated duration (seconds), the sample rate and the channel count.

2. **Write `<title>.fcpxml` beside the file**, from the template below. Fill in:
   - `URL`: the file's absolute path as a `file://` URL, percent-encoded (a space becomes `%20`).
   - `RATE`: the sample rate as a whole number. `SAMPLES`: the duration in seconds times `RATE`, rounded. `CH`: the channel count.
   - `NAME`, `MARKER` and `RECEIPT`: the title, the marker name and the receipt text. Escape each for XML (`&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`, `"` → `&quot;`). They are the creator's text.

   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE fcpxml>
   <fcpxml version="1.10">
     <resources>
       <asset id="r1" name="NAME" start="0s" duration="SAMPLES/RATEs" hasAudio="1" audioSources="1" audioChannels="CH" audioRate="RATE">
         <media-rep kind="original-media" src="URL"/>
       </asset>
     </resources>
     <library>
       <event name="Meta-Stamp Licensed">
         <asset-clip ref="r1" name="NAME" offset="0s" start="0s" duration="SAMPLES/RATEs" audioRole="music">
           <note>RECEIPT</note>
           <marker start="0s" value="MARKER"/>
         </asset-clip>
       </event>
     </library>
   </fcpxml>
   ```

   `SAMPLES/RATEs` is one value, for example `10320000/48000s` for 215 seconds at 48 kHz.

3. **Tell the user**, one step per line:
   - In Final Cut, choose File > Import > XML… and pick `<title>.fcpxml`.
   - The song appears in an event named "Meta-Stamp Licensed", with the marker on it and the receipt in the clip's notes.
   - Drag it onto the timeline. The marker goes with it.

**If the import fails**, say what Final Cut reported, then hand it over by hand. Give the marker name and the receipt text, each in its own code block, and these steps: drag the file from Finder onto the timeline, select the clip, put the playhead at its start, press M to add a marker, press M again to open it, and paste the marker name. Then, in the Info inspector, paste the receipt text into Notes.
