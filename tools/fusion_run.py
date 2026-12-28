import json, urllib.request
U="http://127.0.0.1:27182/mcp"; sid=None
def rpc(m,p=None,i=None):
    global sid
    b={"jsonrpc":"2.0","method":m}
    if p is not None: b["params"]=p
    if i: b["id"]=i
    h={"Content-Type":"application/json","Accept":"application/json, text/event-stream","MCP-Protocol-Version":"2025-06-18"}
    if sid: h["Mcp-Session-Id"]=sid
    r=urllib.request.urlopen(urllib.request.Request(U,json.dumps(b).encode(),h),timeout=550)
    sid=r.headers.get("Mcp-Session-Id") or sid
    return r.read().decode()
rpc("initialize",{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"test","version":"1"}},1)
rpc("notifications/initialized")
tools=json.loads(rpc("tools/list",{},2))["result"]["tools"]
print([t["name"] for t in tools])
name=next(t["name"] for t in tools if t["description"].startswith("Execute operations in the active Fusion model"))
import sys
import os
script=open(sys.argv[1]).read().replace("@ROOT@",os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
print(rpc("tools/call",{"name":name,"arguments":{"featureType":"script","object":{"script":script}}},3))
