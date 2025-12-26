# Out of Bounds

Noen fikk tilgang til Minecraft-serveren vår, men heldigvis ble det ikke gjort noe ugagn. I stedet for å ødelegge noe, ser det ut til at spilleren har etterlatt seg et slags spor.  Klarer du å finne ut hva spilleren prøvde å fortelle oss?

[⬇️ out.pcap](./out.pcap)

# Writeup

Analyzing the pcap file with Wireshark, we can see that there are Minecraft packets being sent. Stuck at that I find a [minecraft dissector](https://github.com/Nickid2018/MC_Dissector) plugin for wireshark.

This makes everything readable

![Wireshark Minecraft dissector](./assets/wireshark-mc-dissector.png)

Using this I slowly dissect the packages and remove packages which are unessesary until I get to the interesting ones by right clicking and "Apply as Filter" -> "... and not selected"

![Wireshark filtering](./assets/wireshark-filtering.png)

```bash
((((((((((_ws.col.protocol == "MCJE") && !(mcje.packet_name == "client_tick_end")) && !(mcje.packet_name == "move_player_rot"))) && !(mcje.packet_name == "level_chunk_with_light")) && !(mcje.packet_name == "keep_alive")) && !(frame.len == 94)) && !(mcje.packet_name == "move_player_pos_rot")) ) && !(mcje.packet_name == "rotate_head")) && !(mcje.packet_name == "forget_level_chunk")
```

Ended up with a big filter, but looking through I finally found packages of interest. A whole lot of chat packages with messages containing.

Applying that as filter gives me only the chat messages:

![Wireshark chat messages](./assets/wireshark-chat-messages.png)

Then writing a quick python script to extract the coordinates from that `teleport` command:

```python
from scapy.all import *
packets = rdpcap('out.pcap')
for packet in packets:
    if not packet.haslayer(Raw) :
        continue
    
    direction = "S>C" if packet[IP].src == "129.241.150.90" else "C>S"
    packet_data = bytes(packet[Raw])

    if len(packet_data) > 5 and packet_data[2] == 0x06 and packet[IP].dst == "129.241.150.90":
        msg = packet_data[4:].decode('utf-8', errors='ignore').split()
        if msg[0] == "tp":
            print(f"x: {msg[1]}, y: {msg[2]}, z: {msg[3]}")
```

Showing me a lot of coodinates like this:

```bash
x: 110, y: 0, z: 325
x: 95, y: 0, z: 375
x: 78, y: 0, z: 500
x: 48, y: 0, z: 700
x: 84, y: 0, z: 575
x: 68, y: 0, z: 525
x: 49, y: 0, z: 750
```

I saw the `x` looks like ascii values, so I mapped the `x` values to characters and `z` as the order to sort them by.

```python
coords = [(110,325),(95,375),(78,500),(48,700),(84,575),(68,525),(49,750),
(84,100),(51,125),(48,225),(108,150),(116,275),(125,850),(100,775),
(104,600),(95,650),(82,250),(85,25),(65,400),(33,800),(95,550),
(63,825),(105,300),(119,675),(117,475),(112,200),(103,350),
(114,725),(101,175),(48,450),(74,0),(51,625),(123,75),(76,50),(114,425)]
print(''.join(chr(x) for x,z in sorted(coords, key=lambda t: t[1])))
```

## Bonus stego

Before I did all the above I joined the server and found a `stego` task. I thought first it might be related to the task but after clarifying with the organizers I found out it was just a easter egg as it said.

![Minecraft stego](./assets/minecraft-stego.png)

By numbering the blocks outlined to their minecraft Ids:

```
brown_mushroom_block → 99 → c
end_stone → 121 → y
stone_bricks → 98 → b
iron_bars → 101 → e
nether_brick_stairs → 114 → r

snow_block → 80 → P
purple_shulker_box → 229 → å

jukebox → 84 → T
obsidian → 49 → 1
oak_fence_gate → 107 → k
ice → 79 → O
oak_fence_gate → 107 → k
```

This revealed something that looked like ascii so I converted it to: `cyber På T1kOk`. Not quite sure what that means or if I missed a few id's but anyways. Here that is as well. This is the reason I so quickly mapped the `x` coordinates to ascii values in the main writeup.

# Flag

```
JUL{T3lep0Rting_Ar0uND_Th3_w0r1d!?}
```