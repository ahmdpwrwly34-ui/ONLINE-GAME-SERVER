from aiohttp import web
import json

players = set()
MAX_PLAYERS = 50

async def websocket_handler(request):
if len(players) >= MAX_PLAYERS:
return web.Response(text="SERVER FULL", status=503)

ws = web.WebSocketResponse()
await ws.prepare(request)

players.add(ws)

print(f"Player joined: {len(players)}/50")

await ws.send_json({
    "message": "Connected to game server",
    "players": len(players)
})

try:
    async for msg in ws:
        if msg.type == web.WSMsgType.TEXT:
            for player in list(players):
                if player != ws:
                    await player.send_str(msg.data)

finally:
    players.discard(ws)
    print(f"Player left: {len(players)}/50")

return ws

app = web.Application()
app.router.add_get("/ws", websocket_handler)

web.run_app(
app,
host="0.0.0.0",
port=8080
)
