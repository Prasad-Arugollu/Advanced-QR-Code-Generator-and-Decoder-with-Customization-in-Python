import os
import qrcode
from pyzbar.pyzbar import decode
from PIL import Image

def create_qr(data, filename="qr.png", fill_color="black", back_color="white", size=10, logo_path=None):
    """
    Create a QR code with optional custom colors, size, and an embedded logo.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=size,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")

    # If a logo is provided, embed it at the center of the QR code
    if logo_path and os.path.exists(logo_path):
        logo = Image.open(logo_path)
        
        qr_width, qr_height = img.size
        logo_size = int(qr_width * 0.2)  # Logo will be 20% of QR size
        logo = logo.resize((logo_size, logo_size))

        # Position logo in the center
        pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
        img.paste(logo, pos, mask=logo if logo.mode == "RGBA" else None)

    img.save(filename)
    print(f"✅ QR code saved as '{filename}'")
    img.show()


def decode_qr(filename):
    """
    Decode and print the data from a given QR code image.
    """
    try:
        img = Image.open(filename)
        decoded_data = decode(img)
        if decoded_data:
            print("🔍 Decoded Data:", decoded_data[0].data.decode("utf-8"))
        else:
            print("❌ No QR code found in the image.")
    except Exception as e:
        print(f"❌ Error while decoding QR code: {e}")


if __name__ == "__main__":
    print("=== Advanced QR Code Generator & Decoder ===")
    
    # User inputs
    text = input("Enter text/data for QR code: ").strip()
    filename = input("Enter filename to save QR (default: qr.png): ").strip() or "qr.png"
    fill_color = input("Enter QR color (default: black): ").strip() or "black"
    back_color = input("Enter background color (default: white): ").strip() or "white"
    size = int(input("Enter box size (default: 10): ").strip() or "10")
    logo_path = input("Enter logo image path to embed (optional): ").strip() or None

    # Generate and decode QR
    create_qr(text, filename, fill_color, back_color, size, logo_path)
    decode_qr(filename)
