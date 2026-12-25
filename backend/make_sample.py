from scapy.all import IP, TCP, UDP, wrpcap

packets = []

web = IP(src="192.0.2.1", dst="192.0.2.2") / TCP(sport=50000, dport=80)
dns = IP(src="192.0.2.1", dst="192.0.2.2") / UDP(sport=50000, dport=53)

packets.append(web)
packets.append(web)
packets.append(web)

packets.append(dns)
packets.append(dns)

wrpcap("sample.pcap", packets)
print(len(packets))