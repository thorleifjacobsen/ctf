from scapy.all import *
packets = rdpcap('out.pcap')
coords = []
for packet in packets:
    if not packet.haslayer(Raw) :
        continue
    
    direction = "S>C" if packet[IP].src == "129.241.150.90" else "C>S"
    packet_data = bytes(packet[Raw])

    if len(packet_data) > 5 and packet_data[2] == 0x06 and packet[IP].dst == "129.241.150.90":
        msg = packet_data[4:].decode('utf-8', errors='ignore').split()
        if msg[0] == "tp":
            coords.append((int(msg[1]), int(msg[3])))

print(''.join(chr(x) for x,z in sorted(coords, key=lambda t: t[1])))