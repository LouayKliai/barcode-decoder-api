from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pyzbar.pyzbar import decode
import cv2
import numpy as np

app = FastAPI()

@app.post("/decode")
async def decode_barcode(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Le fichier doit être une image.")

    contents = await file.read()

    # Convertir en image OpenCV
    npimg = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    if img is None:
        raise HTTPException(status_code=400, detail="Impossible de lire l'image.")

    barcodes = decode(img)

    if not barcodes:
        return JSONResponse(content={"message": "Aucun code-barres détecté."}, status_code=200)

    results = []
    for barcode in barcodes:
        results.append({
            "type": barcode.type,
            "data": barcode.data.decode("utf-8")
        })

    return {"barcodes": results}
