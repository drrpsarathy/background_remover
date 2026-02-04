from fastapi import FastAPI, UploadFile, File, Response
from fastapi.middleware.cors import CORSMiddleware
from rembg import remove
from PIL import Image 
import io 

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # OK for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/health")
def health():
    return {"status": "ok"}

# @app.post("/remove-bg")
# async def remove_bg(file: UploadFile = File(...)):
#     image_bytes = await file.read()
#     image= Image.open(io.BytesIO(image_bytes))

#     output = remove(image)

#     buffer = io.BytesIO()
#     output.save(buffer, format="PNG")
#     buffer.seek(0)

#     return buffer.getvalue()
print("### LOADED api.main ###", flush=True)
@app.post("/remove-bg")
def remove_bg(file: UploadFile = File(...)):
    print("STEP 1: request received", flush=True)

    image_bytes = file.file.read()
    print("STEP 2: file read", flush=True)

    image = Image.open(io.BytesIO(image_bytes))
    print("STEP 3: image opened", flush=True)

    output = remove(image)
    print("STEP 4: background removed", flush=True)

    buffer = io.BytesIO()
    output.save(buffer, format="PNG")
    buffer.seek(0)

    return Response(
        content=buffer.getvalue(),
        media_type="image/png"
    )