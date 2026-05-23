import qrcode
from qrcode.constants import ERROR_CORRECT_H

url = "https://www.facebook.com/share/17fUQjWBNJ/?mibextid=wwXIfr"

qr = qrcode.QRCode(
    version=None,
    error_correction=ERROR_CORRECT_H,
    box_size=20,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("/home/user/main2/el_jimador_facebook_qr.png")
print(f"Saved: {img.size}")
