import io
import requests
from PIL import Image, ImageDraw

# 1. Buat kanvas 256x256 latar biru indigo (#3730A3)
size = 256
img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
draw = ImageDraw.Draw(img)

# Kotak dasar membulat indigo
draw.rounded_rectangle([12, 12, 244, 244], radius=44, fill="#3730A3")

# Papan clipboard putih di tengah
draw.rounded_rectangle([54, 48, 202, 218], radius=16, fill="#FFFFFF")

# Penjepit clipboard oranye-emas di bagian atas
draw.rounded_rectangle([90, 34, 166, 62], radius=10, fill="#F59E0B")

# Baris ceklis 1 (hijau) & garis catatan
draw.line([74, 152, 82, 160, 96, 144], fill="#10B981", width=6)
draw.rounded_rectangle([108, 149, 182, 156], radius=3, fill="#CBD5E1")

# Baris ceklis 2 (hijau) & garis catatan
draw.line([74, 182, 82, 190, 96, 174], fill="#10B981", width=6)
draw.rounded_rectangle([108, 179, 170, 186], radius=3, fill="#CBD5E1")

# 2. Unduh Logo SMKN 1 Purwoasri dari Google Drive & tempel di atas daftar ceklis
url = "https://drive.google.com/uc?export=download&id=1KZZymSyz_c9hLLoV2Rcx5_VrabMre6Db"
resp = requests.get(url, timeout=30)
logo = Image.open(io.BytesIO(resp.content)).convert("RGBA")
logo = logo.resize((60, 60), Image.Resampling.LANCZOS)
img.paste(logo, (98, 70), logo)

# 3. Simpan sebagai file ikon Windows (.ico) multi-ukuran
img.save("icon.ico", format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
print("icon.ico Piket Guru berhasil dibuat!")
