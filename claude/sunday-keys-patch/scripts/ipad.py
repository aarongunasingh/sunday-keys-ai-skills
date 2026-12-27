"""Call iphone-control tools over stdio: ipad.py '[["tool", {args}], ...]' [max_chars]"""
import asyncio
import base64
import json
import os
import sys
import time

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

EXE = os.path.expandvars(r"%LOCALAPPDATA%\Programs\iphone-control\iphone-control.exe")
OUT = os.getcwd()


async def main():
    calls = json.loads(sys.argv[1] if sys.argv[1] != "-" else sys.stdin.read())
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    async with stdio_client(StdioServerParameters(command=EXE, args=["mcp"], env={**os.environ, "IPHONE_CONTROL_LANG": "en"})) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            if not calls:
                for t in (await s.list_tools()).tools:
                    print("-", t.name, json.dumps(t.inputSchema.get("properties", {}))[:700])
            for name, args in calls:
                t = time.time()
                res = await s.call_tool(name, args)
                sys.stdout.flush(); print(f"## {name} {json.dumps(args)[:160]} [{time.time() - t:.1f}s]{' ERROR' if res.isError else ''}")
                for c in res.content:
                    if c.type == "image":
                        p = os.path.join(OUT, f"{name}-{int(time.time())}.png")
                        open(p, "wb").write(base64.b64decode(c.data))
                        print("image:", p)
                    elif c.type == "text":
                        print(c.text[:limit].encode("ascii", "replace").decode())
                if res.isError:
                    sys.stdout.flush(); os._exit(1)


asyncio.run(main())
