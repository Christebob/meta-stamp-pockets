---
name: metastamp-setup
description: Connect an agent to Meta-Stamp and check its API key works, without the key passing through the chat. Use when the Meta-Stamp tools (search_pockets, list_pockets, pull_content) are missing, when a pull is refused with registration_required, or when someone asks to set up, connect or install Meta-Stamp.
compatibility: Works in any agent that can add a remote MCP server (Streamable HTTP) with a custom header.
license: MIT
---

# Connect Meta-Stamp

You get the Meta-Stamp MCP server into the user's agent, with their API key in the agent's settings and never in the chat. Then you prove it works with a free check.

## 1. See what is there

If `search_pockets`, `list_pockets` and `pull_content` are among your tools, the server is connected: go to step 3. If not, go to step 2.

## 2. Add the server

The user does this part, because it holds their key.

- **The key.** If they have none, they sign up at https://app.meta-stamp.com/customer-signup. A key starts with `pkt_`.
- **The server.** In their agent's MCP settings, they add a remote server:
  - Name: `meta-stamp`
  - URL: `https://metastampv3-production.up.railway.app/mcp` (Streamable HTTP)
  - Header: `Authorization: Bearer <their key>`
- **Your agent's way.** If you know how your own agent adds a server, give the exact command or file, with a placeholder where the key goes. For Claude Code, after they set `METASTAMP_API_KEY` in their own terminal:

  ```sh
  claude mcp add --transport http meta-stamp https://metastampv3-production.up.railway.app/mcp --header "Authorization: Bearer $METASTAMP_API_KEY"
  ```

- **Restart.** Most agents load MCP servers when a session starts. Tell them to restart the agent and ask again.

If a key shows up in the chat anyway, tell the user it is exposed and should be replaced with a new one.

## 3. Check the key (free)

Call `search_pockets` with `creator_email` set to `setup-check@example.invalid` and `limit` 1. It matches no pocket, so it costs nothing and lands in no creator's ledger.

- **A result with `count` 0:** the key works.
- **An `api_key_required` error:** the server is connected, but no valid key reached it. The header is missing or mistyped, or the key isn't valid. Go back to step 2.

Done when the check returns `count` 0, or you have told the user exactly which part is missing.

## 4. Say where they stand

One or two lines: connected and the key works, or what is still missing. The check can't see their balance. A pull with a short balance tops up from their saved card, or is refused with `payment_required` when that fails.

## Rules

- The key stays in the user's settings. Never ask for it in the chat, repeat it, or write it into a file.
- Never call `pull_content` here. The check is the free search above.
