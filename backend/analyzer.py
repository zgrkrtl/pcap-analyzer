from scapy.all import PcapReader
from collections import Counter

def analyze_pcap(path):

    counter = Counter()
    port_counter = Counter()
    ip_counter = Counter()

    packet_count = 0
    total_bytes = 0
    first_packet_time = None
    last_packet_time = 0

    flows = {}

    with PcapReader(path) as reader:
        for packet in reader:
            if first_packet_time is None or packet.time < first_packet_time:
                first_packet_time = packet.time

            if packet.time > last_packet_time:
                last_packet_time = packet.time

            if "IP" in packet:
                ip_counter[packet["IP"].src] += 1
            
            packet_count += 1
            total_bytes += len(packet)
            if "TCP" in packet:
                counter["TCP"] += 1
                port_counter[packet["TCP"].dport] += 1
            elif "UDP" in packet:
                counter["UDP"] += 1
                port_counter[packet["UDP"].dport] += 1
            elif "ICMP" in packet:
                counter["ICMP"] += 1
            elif "ARP" in packet:
                counter["ARP"] += 1
            else:
                counter["OTHER"] += 1

            key = get_flow_key(packet)
            if key is not None:
                reverse_key = (key[1], key[0], key[3], key[2], key[4])

                if reverse_key in flows:
                    # ?
                    pass

                if key not in flows:
                    flows[key] = {
                        "src_ip": key[0],
                        "dst_ip": key[1],
                        "src_port": key[2],
                        "dst_port": key[3],
                        "protocol": key[4],
                        "packets": 0,
                        "bytes": 0
                    }

            

    return {
        "packet_count":packet_count,
        "total_bytes": total_bytes,
        "protocols": counter,
        "duration_seconds": float(last_packet_time - first_packet_time),
        "top_ips": ip_counter.most_common(5),
        "top_ports": port_counter.most_common(5)
    }

def get_flow_key(packet):
    if "IP" not in packet:
        return None

    src_ip = packet["IP"].src
    dst_ip = packet["IP"].dst

    if "TCP" in packet:
        return (src_ip, dst_ip, packet["TCP"].sport, packet["TCP"].dport, "TCP")
    elif "UDP" in packet:
        return (src_ip, dst_ip, packet["UDP"].sport, packet["UDP"].dport, "UDP")
    elif "ICMP" in packet:
        return(src_ip, dst_ip, None, None, "ICMP")
    else:
        return(src_ip, dst_ip, None, None, "OTHER")