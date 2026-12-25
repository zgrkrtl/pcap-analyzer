from fastapi import FastAPI, UploadFile, HTTPException
from scapy.all import PcapReader,Scapy_Exception
from collections import Counter

app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/upload")
def upload_file(file: UploadFile):
    try:
        result = {"filename": file.filename, "size_bytes": file.size, "summary": analyze_pcap(file.file)}
    except  Scapy_Exception:
        raise HTTPException(status_code=400, detail="Desteklenmeyen dosya türü.")
    return result



def analyze_pcap(path):
    counter = Counter()
    packet_count = 0
    total_bytes = 0
    with PcapReader(path) as reader:
        for packet in reader:
            packet_count += 1
            total_bytes += len(packet)
            if "TCP" in packet:
                counter["TCP"] += 1
            elif "UDP" in packet:
                counter["UDP"] += 1
            elif "ICMP" in packet:
                counter["ICMP"] += 1
            else:
                counter["OTHER"] += 1        

    return {
        "packet_count":packet_count,
        "total_bytes": total_bytes,
        "protocols": counter,
    }    