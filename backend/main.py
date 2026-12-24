from fastapi import FastAPI, UploadFile

app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/size")
def bytes_to_kb(size_bytes: int):
    return {"size_bytes": size_bytes, "size_kb": size_bytes/1024}
