from fastapi import FastAPI, UploadFile, HTTPException
from scapy.all import Scapy_Exception
from analyzer import analyze_pcap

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


