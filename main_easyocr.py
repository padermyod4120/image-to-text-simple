from fastapi import FastAPI, UploadFile, File
from PIL import Image, ImageEnhance
from deep_translator import GoogleTranslator
import io
import easyocr
import numpy as np


reader = easyocr.Reader(["en"])
app = FastAPI()

@app.get("/")
def home():
    return {"message": "EasyOCR - Image to Thai Text API"}

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("L") #L = grayscale
    image = image.point(lambda x: 0 if x < 128 else 255, "1") #thresholding
    image = image.convert("RGB")
    image = ImageEnhance.Contrast(image).enhance(2.0)
    image = ImageEnhance.Sharpness(image).enhance(2.0)
    result = reader.readtext(np.array(image), detail=0)
    text = " ".join(result)
    translated = GoogleTranslator(source="en", target="th").translate(text)
    return {
        "filename": file.filename,
        "text": text,
        "translated": translated
    }