import asyncio, time, websockets

async def heartbeat(ws):
    while True:
        await ws.send('{"type": "heartbeat", "ts": ' + str(int(time.time() * 1000)) + ', "y": 280}')
        await asyncio.sleep(1)

async def main():
    async with websockets.connect("wss://cyber-quest-for-santa-3.julec.tf/server") as ws:
        await ws.send('{"type": "start"}')
        asyncio.create_task(heartbeat(ws))
        async for msg in ws:
            if "win" in msg:
                print(msg)
                break

asyncio.run(main())