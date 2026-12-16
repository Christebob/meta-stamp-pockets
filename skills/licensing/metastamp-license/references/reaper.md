# Hand-off: Reaper

Reaper runs Lua scripts (ReaScript). You write a short script that puts the song on a new track at the edit cursor, adds a green marker there, and writes the receipt text into the item's notes. The user runs it once, and one Edit > Undo takes it all back out. Not yet tried in Reaper.

1. **Write `<title>.reaper.lua` beside the file**, from the template below. Fill in:
   - `FILE`: the song's absolute path.
   - `MARKER` and `RECEIPT`: the marker name and the receipt text.

   The three values sit inside Lua long strings, `[==[ … ]==]`. The title and the receipt words are the creator's text, so first check that none of the three values contains `]==]`; if one does, delete every `]` from that value. Nothing else in the script changes.

   ```lua
   -- Meta-Stamp licensed song: puts it on a new track at the edit cursor.
   local file = [==[FILE]==]
   local marker = [==[MARKER]==]
   local receipt = [==[RECEIPT]==]

   reaper.Undo_BeginBlock()
   local pos = reaper.GetCursorPosition()
   reaper.Main_OnCommand(40289, 0) -- Item: unselect all items, so the new item is the only one selected
   reaper.InsertMedia(file, 1) -- 1: on a new track, at the edit cursor
   if reaper.CountSelectedMediaItems(0) == 1 then
     reaper.GetSetMediaItemInfo_String(reaper.GetSelectedMediaItem(0, 0), "P_NOTES", receipt, true)
   end
   reaper.AddProjectMarker2(0, false, pos, 0, marker, -1, reaper.ColorToNative(0, 170, 0) | 0x1000000)
   reaper.Undo_EndBlock("Meta-Stamp: place licensed song", -1)
   ```

2. **Tell the user**, one step per line:
   - In Reaper, put the edit cursor where the song should start.
   - Open Actions > Show action list…, click New action…, then Load ReaScript…, and pick `<title>.reaper.lua`.
   - Select it in the list and click Run.
   - The song is on a new track, with a green marker named `LICENSED (AI use): <title>`. The receipt text is in the item's notes (right-click the item > Item notes…).

If it doesn't run, say what Reaper reported. The user can still drag the file in by hand, add a marker with M, and paste the marker name and the receipt text.
