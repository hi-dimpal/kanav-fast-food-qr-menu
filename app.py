
import os
import qrcode
from flask import Flask, render_template

app = Flask(__name__)

# Shop computer ka Wi-Fi IP address
SHOP_IP = "192.168.1.43"

# QR code ka URL
QR_URL = f"http://{SHOP_IP}:5000/"

# QR image save location
QR_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "kanav-menu-qr.png"
)


def generate_qr_code():
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(QR_URL)
    qr.make(fit=True)

    qr_image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    qr_image.save(QR_FILE)


@app.route("/")
def show_menu():
    return render_template("index.html")


if __name__ == "__main__":
    generate_qr_code()

    # Allow mobile devices on the same Wi-Fi to connect
    app.run(host="0.0.0.0", port=5000)
