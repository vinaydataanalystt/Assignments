"""
Project 4: QR Code Generator & Scanner Using Python
- Generates QR codes from text/URLs using `qrcode` + `Pillow`.
- Scans and decodes QR codes from an image file using `opencv-python`.
"""

import os


def generate_qr(data: str, output_path: str = "my_qrcode.png", fill_color: str = "black", back_color: str = "white"):
    try:
        import qrcode
    except ImportError:
        raise ImportError("Install qrcode and pillow: pip install qrcode[pil]")

    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(output_path)
    print(f"QR Code saved to {os.path.abspath(output_path)}")
    return output_path


def scan_qr_from_image(image_path: str) -> str:
    import cv2

    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    img = cv2.imread(image_path)
    detector = cv2.QRCodeDetector()
    decoded_text, points, _ = detector.detectAndDecode(img)
    return decoded_text if decoded_text else "No QR code detected in image."


if __name__ == "__main__":
    print("=== QR Code Generator & Scanner ===")
    print("1. Generate QR Code")
    print("2. Scan QR Code from Image")
    choice = input("Choose option (1/2): ").strip()

    if choice == "1":
        text = input("Enter text or URL to encode: ").strip()
        filename = input("Output filename [my_qrcode.png]: ").strip() or "my_qrcode.png"
        generate_qr(text, filename)
    elif choice == "2":
        path = input("Enter path to QR image: ").strip()
        print("Decoded Data:", scan_qr_from_image(path))
    else:
        print("Invalid choice.")
