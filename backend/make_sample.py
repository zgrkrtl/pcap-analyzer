from scapy.all import ARP, Ether, ICMP, IP, TCP, UDP, wrpcap

ANA = "192.0.2.10"     # birinci bilgisayar
BORA = "192.0.2.20"    # ikinci bilgisayar
WEB = "192.0.2.80"     # web sunucusu
DNS = "192.0.2.53"     # DNS sunucusu

START = 1_700_000_000  # kaydın başladığı an (saniye)
packets = []


def add(second, layers):
    packet = Ether(src="02:00:00:00:00:01", dst="02:00:00:00:00:02") / layers
    packet.time = START + second
    packets.append(packet)


# Ana, web sunucusuna bağlanıyor (port 80)
add(0, IP(src=ANA, dst=WEB) / TCP(sport=50001, dport=80, flags="S"))
add(1, IP(src=WEB, dst=ANA) / TCP(sport=80, dport=50001, flags="SA"))
add(2, IP(src=ANA, dst=WEB) / TCP(sport=50001, dport=80, flags="A"))

# Ana, DNS sunucusuna soruyor ve cevap alıyor (port 53)
add(3, IP(src=ANA, dst=DNS) / UDP(sport=50002, dport=53))
add(4, IP(src=DNS, dst=ANA) / UDP(sport=53, dport=50002))

# Bora ping atıyor, sonra 443 portuna 3 paket gönderiyor
add(5, IP(src=BORA, dst=WEB) / ICMP())
add(6, IP(src=BORA, dst=WEB) / TCP(sport=50003, dport=443, flags="S"))
add(7, IP(src=BORA, dst=WEB) / TCP(sport=50003, dport=443, flags="A"))
add(8, IP(src=BORA, dst=WEB) / TCP(sport=50003, dport=443, flags="A"))

# IP katmanı olmayan bir paket (ARP)
add(10, ARP(psrc=ANA, pdst=WEB, hwsrc="02:00:00:00:00:01"))

wrpcap("sample.pcap", packets)
print(len(packets))