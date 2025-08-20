# 📦 Barcode Decoder API

Une API simple en FastAPI pour décoder les codes-barres et QR codes à partir d’images.

## 🚀 Fonctionnalités

- Prend en charge les fichiers image (`.png`, `.jpg`, `.jpeg`, etc.)
- Détecte les codes-barres et QR codes dans l'image
- Renvoie les données et le type de chaque code détecté

---

## 🧱 Dépendances

- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [OpenCV](https://opencv.org/)
- [pyzbar](https://github.com/NaturalHistoryMuseum/pyzbar)
- `python-multipart` (pour le support des uploads de fichiers)

---

## 🛠️ Installation

### 1. Cloner le dépôt (ou copier les fichiers)

```bash
git clone https://github.com/LouayKliai/barcode-decoder-api.git
cd barcode-decoder-api

## Reponse possible
{
  "barcodes": [
    {
      "type": "QRCODE",
      "data": "https://example.com"
    }
  ]
}
