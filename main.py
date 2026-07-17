import io
import os
from contextlib import asynccontextmanager

import numpy as np
import tensorflow as tf
import uvicorn
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse, FileResponse
from PIL import Image

MODEL_PATH = os.getenv("MODEL_PATH", "model/inceptionv3_model.h5")
IMAGE_SIZE = (224, 224)
CLASS_NAMES = ["diseased cotton leaf", "diseased cotton plant", "fresh cotton leaf", "fresh cotton plant"]

DISEASE_KNOWLEDGE_BASE = {
    "diseased cotton leaf": {
        "possible_diseases": ["Bacterial Blight (Bercak Bakteri)", "Alternaria Leaf Spot", "Cotton Leaf Curl Virus"],
        "symptoms": "Bercak bersudut kecokelatan/hitam pada daun, daun menggulung, atau bercak melingkar bertepi ungu.",
        "recommendations": "Pangkas daun terinfeksi. Gunakan fungisida tembaga atau kendalikan hama kutu kebul."
    },
    "diseased cotton plant": {
        "possible_diseases": ["Fusarium Wilt (Layu Fusarium)", "Verticillium Wilt", "Root Rot (Busuk Akar)"],
        "symptoms": "Tanaman layu mendadak, pembuluh batang dalam cokelat tua, dan pertumbuhan kerdil.",
        "recommendations": "Perbaiki drainase. Cabut/bakar tanaman mati, gunakan benih tahan layu."
    },
    "fresh cotton leaf": {
        "possible_diseases": [],
        "symptoms": "Daun hijau merata, permukaan bersih, tidak ada tanda gigitan hama kronis.",
        "recommendations": "Pertahankan kondisi dengan pemantauan rutin dan pupuk daun sesuai dosis."
    },
    "fresh cotton plant": {
        "possible_diseases": [],
        "symptoms": "Batang kokoh, tegak, cabang tumbuh optimal, seluruh daun terlihat segar.",
        "recommendations": "Lanjutkan perawatan berkala, jaga kebersihan area sekitar dari gulma."
    }
}

model = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model
    print("Memuat model InceptionV3...")
    model = tf.keras.models.load_model(MODEL_PATH)
    yield
    model = None

app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount folder static untuk memuat file CSS dan JS
app.mount("/static", StaticFiles(directory="static"), name="static")

# =====================================================================
# ROUTING HALAMAN WEB (FRONTEND)
# =====================================================================
@app.get("/", tags=["Frontend"])
async def root_redirect():
    """Redirect otomatis ke halaman diagnosis saat membuka http://localhost:8000/"""
    return RedirectResponse(url="/diagnosis")

@app.get("/diagnosis", tags=["Frontend"])
async def serve_diagnosis():
    return FileResponse("static/index.html")

@app.get("/about", tags=["Frontend"])
async def serve_about():
    return FileResponse("static/about.html")

@app.get("/api-docs", tags=["Frontend"])
async def serve_api_docs():
    return FileResponse("static/api.html")

# =====================================================================
# ROUTING API (BACKEND)
# =====================================================================
def prepare_image(image_bytes: bytes):
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize(IMAGE_SIZE)
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array / 255.0

@app.post("/api/v1/predict")
async def predict_image(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        raise HTTPException(status_code=400, detail="Format harus JPG atau PNG.")
    
    try:
        contents = await file.read()
        processed_image = prepare_image(contents)
        
        predictions = model.predict(processed_image)
        predicted_index = np.argmax(predictions[0])
        predicted_label = CLASS_NAMES[predicted_index]
        
        return {
            "success": True,
            "filename": file.filename,
            "prediction": predicted_label,
            "confidence": float(predictions[0][predicted_index]),
            "info": DISEASE_KNOWLEDGE_BASE[predicted_label],
            "details": {CLASS_NAMES[i]: float(predictions[0][i]) for i in range(len(CLASS_NAMES))}
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)