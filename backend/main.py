from fastapi import FastAPI, UploadFile


app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/upload")
def upload_file(file: UploadFile):
    return {"filename": file.filename, "size_bytes": file.size}
