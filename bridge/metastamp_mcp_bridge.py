#!/usr/bin/env python3
"""Meta-Stamp Pockets: a small stdio bridge to the hosted MCP server.

Most MCP clients can connect to the hosted server directly:

    https://metastampv3-production.up.railway.app/mcp

This bridge is for clients and directories that only run local (stdio)
servers. It reads JSON-RPC messages on stdin, forwards each one to the hosted
server over HTTPS, and writes the reply to stdout. It holds no business logic
and needs nothing beyond the Python standard library.

Settings (environment variables):

    METASTAMP_API_KEY   Your agent API key (pkt_...). Optional for discovery
                        (initialize, tools/list); needed for paid pulls.
                        Get one at https://app.meta-stamp.com/customer-signup
    METASTAMP_MCP_URL   Override the server address (default: the hosted one).
    METASTAMP_TIMEOUT   Seconds to wait for a reply (default: 60).
"""

import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_URL = "https://metastampv3-production.up.railway.app/mcp"
USER_AGENT = "meta-stamp-mcp-bridge/1.0"


def _settings():
    return {
        "url": os.environ.get("METASTAMP_MCP_URL", DEFAULT_URL).strip(),
        "key": os.environ.get("METASTAMP_API_KEY", "").strip(),
        "timeout": float(os.environ.get("METASTAMP_TIMEOUT", "60")),
    }


def _write(message):
    sys.stdout.write(json.dumps(message) + "\n")
    sys.stdout.flush()


def _error(request_id, code, text, data=None):
    err = {"code": code, "message": text}
    if data is not None:
        err["data"] = data
    return {"jsonrpc": "2.0", "error": err, "id": request_id}


def _parse_body(body, content_type):
    """Return the JSON-RPC messages in a reply, plain JSON or SSE-wrapped."""
    text = body.decode("utf-8", errors="replace").strip()
    if not text:
        return []
    if "text/event-stream" in content_type or text.startswith(("data:", "event:")):
        messages, chunk = [], []
        for line in text.splitlines() + [""]:
            if line.startswith("data:"):
                chunk.append(line[5:].lstrip())
            elif line == "" and chunk:
                messages.append(json.loads("\n".join(chunk)))
                chunk = []
        return messages
    parsed = json.loads(text)
    return parsed if isinstance(parsed, list) else [parsed]


class Bridge:
    def __init__(self, settings):
        self.settings = settings
        self.session_id = None

    def forward(self, message):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
        }
        if self.settings["key"]:
            headers["Authorization"] = "Bearer " + self.settings["key"]
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        request = urllib.request.Request(
            self.settings["url"],
            data=json.dumps(message).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.settings["timeout"]) as reply:
                self.session_id = reply.headers.get("Mcp-Session-Id") or self.session_id
                return _parse_body(reply.read(), reply.headers.get("Content-Type", ""))
        except urllib.error.HTTPError as exc:
            # 402 and other refusals still carry a JSON-RPC body: pass it on.
            body = exc.read()
            try:
                messages = _parse_body(body, exc.headers.get("Content-Type", ""))
            except ValueError:
                messages = []
            if messages:
                return messages
            if "id" not in message:
                return []
            return [_error(message.get("id"), -32603, f"Meta-Stamp server returned HTTP {exc.code}")]
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            if "id" not in message:
                return []
            return [_error(message.get("id"), -32603, "Could not reach the Meta-Stamp server", str(exc))]


def main():
    bridge = Bridge(_settings())
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            _write(_error(None, -32700, "Parse error"))
            continue
        batch = message if isinstance(message, list) else [message]
        for item in batch:
            is_notification = isinstance(item, dict) and "id" not in item
            try:
                replies = bridge.forward(item)
            except ValueError:
                replies = [] if is_notification else [_error(item.get("id"), -32603, "Unreadable reply from the Meta-Stamp server")]
            if is_notification:
                continue
            for reply in replies:
                _write(reply)


if __name__ == "__main__":
    main()
