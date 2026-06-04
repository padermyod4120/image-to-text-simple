from fastapi import FastAPI, UploadFile, File
from deep_translator import GoogleTranslator
from PIL import Image
import pytesseract
import tempfile
import os
import io

app = FastAPI()

@app.get('/')
def home():
    return {"message":"Image to Thai Text API"}

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")

    # text = pytesseract.image_to_string(image, lang="eng")   
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        image.save(tmp.name)
        tmp_path = tmp.name
    
    try:
        text = pytesseract.image_to_string(tmp_path, lang="eng")
        translated = GoogleTranslator(source="en", target="th").translate(text)
    finally: 
        os.unlink(tmp_path)

    # return {
    #     "filename": file.filename,
    #     "size": f"{image.width} x {image.height}",
    #     "format": image.format
    # }
    return {
        "filename": file.filename,
        "text": text.strip(),
        "translated": translated
    }
