# Hand-off: Ableton Live

Live can't be controlled from outside, so you hand it over and the user does three things by hand: drag the file in, add a locator, and paste the words. Say that plainly up front. Not yet tried in Live.

1. **Give the user the words**, each in its own code block so they can copy it:
   1. the marker name
   2. the receipt text

2. **Then the steps**, one per line:
   - Drag the file from Finder or File Explorer onto an audio track, where the song should start.
   - With the insert marker at the clip's start, choose Create > Add Locator.
   - Select the locator, choose Edit > Rename, and paste the marker name.
   - If right-clicking the clip shows Edit Info Text, paste the receipt text there. Older versions of Live don't have it; the `.receipt.json` beside the file still holds the receipt.
