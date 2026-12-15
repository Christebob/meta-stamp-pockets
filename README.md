# Meta-Stamp Pockets

**Licensing and receipts for AI agent access to creator content.**

When an AI agent comes to Meta-Stamp for a piece of content, the visit goes on the record. A licensed pull returns the content with a receipt. A refused one returns a receipt that says no. Either way, the owner's ledger gets the same entry: who, when, which asset.

One visit, two receipts, one independent record. That's the two-sided ledger.

## Connect

Meta-Stamp Pockets is a hosted MCP server. Most clients connect to it directly:

```
https://metastampv3-production.up.railway.app/mcp
```

Send your API key as a bearer token. Get a key: https://app.meta-stamp.com/customer-signup

Example client entry:

```json
{
  "mcpServers": {
    "meta-stamp-pockets": {
      "type": "http",
      "url": "https://metastampv3-production.up.railway.app/mcp",
      "headers": { "Authorization": "Bearer pkt_your_key" }
    }
  }
}
```

### For clients that only run local servers

`bridge/metastamp_mcp_bridge.py` is a small stdio bridge to the hosted server. It uses only the Python standard library and holds no business logic.

```json
{
  "mcpServers": {
    "meta-stamp-pockets": {
      "command": "python3",
      "args": ["bridge/metastamp_mcp_bridge.py"],
      "env": { "METASTAMP_API_KEY": "pkt_your_key" }
    }
  }
}
```

## Tools

- `search_pockets`: search available Pockets by keyword
- `list_pockets`: list available Pockets, optionally by creator
- `pull_content`: pull licensed content with its license and a receipt

## Skills

`skills/` is the home for plain Markdown skill files that teach an agent to license content and keep the receipt with the file. They are being tested now. See `skills/README.md`.

## Pricing

The owner sets the price, per asset.

## What a license covers

A paid pull licenses use in generation, retrieval and inference. Training is not included; it takes a separate license.

## Contact

Catalog owners, creators and licensing: chris@meta-stamp.com

---

*meta-stamp LLC · Simi Valley, CA · Patent pending*
