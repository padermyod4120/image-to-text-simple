# Image to Text API

REST API สำหรับแปลงข้อความจากรูปภาพ (OCR) และแปลเป็นภาษาไทย โดยใช้ FastAPI

## ฟีเจอร์

- อัปโหลดรูปภาพและดึงข้อความออกด้วย OCR
- แปลข้อความภาษาอังกฤษเป็นภาษาไทยอัตโนมัติ
- รองรับ 2 engine: **Tesseract** และ **EasyOCR**

## โครงสร้างโปรเจกต์

```
img_to_text/
├── main.py            # API โดยใช้ Tesseract OCR
├── main_easyocr.py    # API โดยใช้ EasyOCR (พร้อม image preprocessing)
└── README.md
```

## ความแตกต่างระหว่าง 2 เวอร์ชัน

| | `main.py` | `main_easyocr.py` |
|---|---|---|
| OCR Engine | Tesseract | EasyOCR |
| Image Preprocessing | ไม่มี | Grayscale, Thresholding, Contrast, Sharpness |
| ความแม่นยำ | ปกติ | สูงขึ้น (เหมาะกับภาพที่ไม่ชัด) |

## การติดตั้ง

### 1. สร้าง Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
```

### 2. ติดตั้ง Dependencies

```bash
pip install fastapi uvicorn pillow easyocr pytesseract deep-translator numpy
```

### 3. ติดตั้ง Tesseract (สำหรับ `main.py`)

```bash
# macOS
brew install tesseract

# Ubuntu/Debian
sudo apt install tesseract-ocr
```

## การใช้งาน

### รัน API (EasyOCR)

```bash
uvicorn main_easyocr:app --reload
```

### รัน API (Tesseract)

```bash
uvicorn main:app --reload
```

API จะรันที่ `http://localhost:8000`

## Endpoints

### `GET /`

ตรวจสอบสถานะ API

**Response:**
```json
{"message": "EasyOCR - Image to Thai Text API"}
```

### `POST /upload`

อัปโหลดรูปภาพเพื่อแปลงเป็นข้อความ

**Request:** `multipart/form-data`

| Field | Type | Description |
|-------|------|-------------|
| `file` | File | รูปภาพที่ต้องการ OCR (PNG, JPG, JPEG) |

**Response:**
```json
{
  "filename": "example.png",
  "text": "Hello World",
  "translated": "สวัสดีโลก"
}
```

## ตัวอย่างการใช้งาน

```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@your_image.png"
```

หรือทดสอบผ่าน Swagger UI ที่ `http://localhost:8000/docs`
