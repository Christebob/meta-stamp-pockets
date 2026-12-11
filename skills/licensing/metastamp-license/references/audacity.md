# Hand-off: Audacity

Audacity imports a label file: plain text with one label per line, written as start seconds, a tab, end seconds, a tab, then the label. You write one label with the receipt on it, and the user imports the song and the label. Not yet tried in Audacity.

1. **Write `<title>.labels.txt` beside the file.** It is one line: `0`, a tab, `0`, a tab, then the label:

   ```
   <marker name> · <receipt id> · paid <amount> · CHECK THIS RECEIPT: <verify_url>
   ```

   Take out any tabs and line breaks from the label first: in this file, they separate fields and lines.

2. **Tell the user**, one step per line:
   - In Audacity, choose File > Import > Audio… and pick the song. It comes in on a new track at the start.
   - Choose File > Import > Labels… and pick `<title>.labels.txt`. The label lands at the start, on a new label track.
   - Keep the `.receipt.json` with the project. The label is the receipt's pointer, not the receipt.
