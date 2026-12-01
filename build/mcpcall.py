#!/usr/bin/env python3
"""Mini client MCP (streamable HTTP) per lo staging LT3.
Uso: mcpcall.py <endpoint: royal|adapter> <tool> [file.json con gli argomenti]
Le credenziali sono lette da ~/.claude.json (voce -elementor): non vanno mai scritte nel repo."""
import json, os, sys, urllib.request

EP = {"royal": "https://lt3.propagandaadv.com/wp-json/royal-mcp/v1/mcp",
      "adapter": "https://lt3.propagandaadv.com/wp-json/mcp/mcp-adapter-default-server"}

def auth():
    return json.load(open(os.path.expanduser("~/.claude.json")))["mcpServers"]["-elementor"]["headers"]["Authorization"]

def rpc(url, body, sid=None):
    h = {"Authorization": auth(), "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if sid:
        h["Mcp-Session-Id"] = sid
        h["MCP-Protocol-Version"] = "2025-11-25"
    req = urllib.request.Request(url, json.dumps(body).encode(), h, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        txt = r.read().decode()
        return r.headers.get("Mcp-Session-Id"), txt

def call(ep, tool, args):
    url = EP[ep]
    sid, _ = rpc(url, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "build", "version": "1"}}})
    try: rpc(url, {"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    except Exception: pass
    _, txt = rpc(url, {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": tool, "arguments": args}}, sid)
    return txt

if __name__ == "__main__":
    ep, tool = sys.argv[1], sys.argv[2]
    args = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    print(call(ep, tool, args))


def ability(name, params=None):
    """Esegue un'ability dell'adapter e restituisce il JSON di risposta già decodificato."""
    txt = call("adapter", "mcp-adapter-execute-ability", {"ability_name": name, "parameters": params or {}})
    d = json.loads(txt)
    if "error" in d:
        return d
    c = d["result"]["content"][0]["text"]
    try:
        return json.loads(c)
    except Exception:
        return c
