"""ينشئ رموز QR لأفراد العائلة. عدّل القائمة MEMBERS ثم شغّل: python3 make_family_qr.py"""
import qrcode, cv2
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

MEMBERS = [  # (الاسم الظاهر, المحتوى داخل الرمز) — صيغة العائلة: 2026000F + رقم من 6 خانات
    ("أنا",   "2026000F000001"),
    ("أمي",   "2026000F000002"),
    ("أبي",   "2026000F000003"),
    ("أخي",   "2026000F000004"),
    ("أختي",  "2026000F000005"),
]
OUT = Path(__file__).parent
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COLORS = ["#2f5d8c", "#b0416e", "#2f7a4a", "#8a5a1f", "#6a3fa0"]

def make_qr(text):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=12, border=2)
    q.add_data(text); q.make()
    return q.make_image(fill_color="black", back_color="white").convert("RGB")

cards = []
for i, (name, code) in enumerate(MEMBERS):
    qr = make_qr(code)
    qr.save(OUT / f"qr_{code}.png")
    W, H = 380, qr.height + 190
    c = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(c)
    col = COLORS[i % len(COLORS)]
    d.rectangle([0, 0, W, 70], fill=col)
    d.text((W // 2, 35), name, font=ImageFont.truetype(FB, 34), fill="white", anchor="mm", direction="rtl")
    c.paste(qr, ((W - qr.width) // 2, 85))
    d.text((W // 2, H - 50), code, font=ImageFont.truetype(FB, 24), fill="#1d2733", anchor="mm")
    d.rectangle([0, 0, W - 1, H - 1], outline="#c9d1db", width=3)
    cards.append(c)
    got = cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(OUT / f"qr_{code}.png")))[0]
    print(name, code, "OK" if got == code else f"FAIL ({got!r})")

H = max(c.height for c in cards); W = sum(c.width for c in cards) + 20 * (len(cards) + 1)
sheet = Image.new("RGB", (W, H + 40), "#eef1f5"); x = 20
for c in cards:
    sheet.paste(c, (x, 20)); x += c.width + 20
sheet.save(OUT / "family_cards.png")
