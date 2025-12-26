# Cyber Quest for Santa 3

Cyber, Cyber!

Etter en lang reise gjennom portalen – forbi julevev, fengsel, blokker og kode i Minecraft, og endeløse looper i SoMe-strømmen – blir Cyber, Rudolf og reinsdyrene revet med av en voldsom datastrøm.
Alle mister fotfestet og dras raskt mot kjernen av den digitale verdenen.

Foran dem dukker en sverm av Santarobott-raketter opp. De låser seg på Cyber og skyter i vei, fast bestemt på å stoppe dem før målet.
Midt i kaoset får Rudolf en merkelig følelse. Som om noen følger med. Noen kjent. Et blikk som ikke er fiendtlig – nesten oppmuntrende.

Klarer du å navigere gjennom strømmen, unngå rakettene – og føre Cyber helt frem til målet?

[🔗 https://cyber-quest-for-santa-3.julec.tf](https://cyber-quest-for-santa-3.julec.tf)

# Writeup

After a looking and modifying the code a bit and doing some modifications I was annoyed by the cheat detection which reset the game if I used the debugger, fell too low or high. So finally I found out that the whole game has a websocket connection to a server which determinates the state of the game and if you are cheating or not.

```json
> {"type": "start"}
< {"type":"score","passed":0}
> {"type": "heartbeat", "ts": 1766094404348, "y": -177.0}
> {"type": "heartbeat", "ts": 1766094406350, "y": -177.0}
< {"type":"spawn","id":2,"x":1144,"y":-155,"ts":1766094406602}
> {"type": "heartbeat", "ts": 1766094408351, "y": -177.0}
< {"type":"spawn","id":3,"x":1144,"y":-153,"ts":1766094408846}
> {"type": "heartbeat", "ts": 1766094410353, "y": -177.0}
< {"type":"score","passed":1}
< {"type":"spawn","id":4,"x":1144,"y":140,"ts":1766094411093}
> {"type": "heartbeat", "ts": 1766094412354, "y": -177.0}
< {"type":"spawn","id":5,"x":1144,"y":-155,"ts":1766094413086}
< {"type":"score","passed":2}
> {"type": "heartbeat", "ts": 1766094414356, "y": -177.0}
< {"type":"spawn","id":6,"x":1144,"y":-215,"ts":1766094414927}
< {"type":"score","passed":3}
```

So I start by sending a start message. Then a regular timestamp with my `y` position. The server then spawns obstacles and counts my score when I pass them. If I fall too low or go too high it sends me a cheat detected message and resets the game.

Analyzing the code it sems like the speed of the obstacles is constant `obstacleSpeed: 360` which is 360 pixels per second. So my plan was to make a bot which just jumps within the boundries at the right time to avoid the obstacles.

While testing the script I just added a +100 to my current y position which i had set to 177 (the ground). And started the script just to see some messages I could use to add rockets and code the avoidance logic.

But to my surprise, the flag suddenly appeared! And I found out that the server cheat detection is just triggered Y position below -275 and 280. So my 177+100 = 277 was safe enough to avoid obstacles and still not trigger cheat detection.

So I created this final script to always get the flag:

```python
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
```

## Another way - modifying the js code

Another quicker way is to modify the javascript code and find:

```js
C(-64, -44, n + 128, 64, `ceiling`),
C(-64, 435, n + 128, 64, `ground`),
```

Replace with 435 with 535 allows you to fall a bit lower on the ground and avoid cheat detection:

```js
C(-64, -44, n + 128, 64, `ceiling`),
C(-64, 535, n + 128, 64, `ground`),
```

![alt text](./assets/js-cheat.png)

Eventually giving you the flag

![alt text](./assets/flag.png)

# Flag

```
JUL{cyb3r_rud0lph_4nd_r31nd33rs_r1d1ng_th3_dat4str34m}
```