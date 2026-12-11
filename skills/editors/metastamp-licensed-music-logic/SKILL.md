---
name: metastamp-licensed-music-logic
description: Find a song in Chris Coyne's library on Meta-Stamp, license it, and hand it over ready for Logic Pro, with the receipt inside the file and the marker words to paste. Use when someone working in Logic Pro asks for music ("find me something for this bridge", "license Younger Man into my Logic session"), asks to license or pull a Meta-Stamp pocket for Logic, or asks where a licensed song's receipt is.
---

# Licensed music for Logic Pro, from Chris Coyne's library on Meta-Stamp

Someone is working in Logic Pro and needs a song. You find one in **Chris Coyne's library on Meta-Stamp**, get their yes, pay for it once, and hand them the file with the receipt written inside it, plus the marker words to paste.

Logic Pro cannot be controlled from outside. So you get everything ready up to Logic, and the user does two things by hand: drag the file in, and make the marker. Say that plainly up front.

## Where songs come from

Only from Chris Coyne's library on Meta-Stamp: Meta-Stamp creator id `6a861501ec4c316d2ea130f9`. Never another creator's pocket, never a file from anywhere else (no web downloads, no files already on the computer). If nothing in his library fits, say so and stop.

## What has to be connected

- **The Meta-Stamp connector**, with the tools `list_pockets`, `search_pockets` and `pull_content`. Pulling needs the user's own Meta-Stamp API key, set up in the connector. Never ask for the key in chat.
- **The Logic connector** (`logic-metastamp`), with the tools `logic_ready` and `prepare_licensed_pull_logic`. It needs FFmpeg on the machine.
- **Logic Pro open** with the project the song goes into.

If `logic_ready` or `prepare_licensed_pull_logic` is not among your tools, say "The Logic licensed-pull command is not loaded" and stop. Do not pull.

## The steps

### 1. Find the song, in Chris Coyne's library only

Call `list_pockets` with `creator_id` `6a861501ec4c316d2ea130f9` and `limit` 200, and read the titles. To narrow it, `search_pockets` matches words **exactly as typed**, so search one strong word at a time, then keep only rows whose `creator_id` is `6a861501ec4c316d2ea130f9`.

- Keep only rows with `access` "open" and `delivery` "file".
- Choose **one**, the title that fits best. Say in a few words why. Be honest that you matched on the title and have not heard the song.
- If nothing fits, say so in one line and stop.

### 2. Check, before any money moves

Call `logic_ready`. It is free and changes nothing. It cannot see inside Logic.

- If it is not ready, say why in one line and stop. Never pay when the song has nowhere to go.
- Ask the user the project's sample rate (in Logic: File > Project Settings > Audio). 44.1 kHz and 48 kHz are the usual ones.

Then tell the user the title and why it fits, and that they will drag it in and paste a marker. If the row shows a price, say it.

### 3. Wait for their yes

`pull_content` **is the payment.** Do not call it until the user says yes in the chat, for this song. If their Meta-Stamp balance is short and a card is saved, Meta-Stamp tops it up with no prompt.

### 4. Pull once

Call `pull_content` with the `pocket_id`. Once. Never pull twice for one ask. If it comes back refused, say why in one line and stop. Nothing was charged.

### 5. Get it ready at once

The download link lasts **15 minutes**. Straight away, call `prepare_licensed_pull_logic` with the **whole** pull result as `pull_result` and the project's `sample_rate`. It writes a 24-bit WAV with the receipt inside and opens Finder with the file selected.

If it fails, call it again with the **same** pull result. Never pull again to fix it. The paid file may already be in `~/Music/Meta-Stamp Pulls/<date>/`.

### 6. Hand it over

Give the user, each in its own code block so they can copy it:

1. the marker name (`marker_name`)
2. the marker text (`marker_text`)

Then the steps (`steps_for_user`), one per line: drag the file from Finder onto an empty audio track at the playhead; in the Marker List click Create; paste the name; paste the text. Say what was paid and the receipt id.

## Rules

- **Songs only from Chris Coyne's library on Meta-Stamp.**
- **A Meta-Stamp pull licenses AI use only.** It is not a licence to place the song in a show, film or ad for release (sync). Never describe the file as cleared for release.
- Never touch Logic or the user's project. Never drive Logic's screen.
- One ask, one pull. A second song is a new ask, with its own yes.
- Never show an API key, a token or a download link.

## What the user ends up with

- A 24-bit WAV at the project's sample rate, with the receipt and its check link written inside it.
- Once they make it: a marker named `LICENSED (AI use): <title>` whose text has the artist, the album, what was paid, the receipt id, the delivered time, and `CHECK THIS RECEIPT: <link>`.
- Anyone can open the check link to see the receipt: what was paid, the creator's share, and the terms.

Meta-Stamp keeps 15% of each pull. The creator gets 85%.
