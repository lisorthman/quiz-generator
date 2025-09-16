from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to talk to backend (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins in dev
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Quiz Generator Backend Running 🚀"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # Just returns the filename for now
    return {"filename": file.filename}
