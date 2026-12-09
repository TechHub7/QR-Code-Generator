import qrcode

def generate_qr():
    print("\n QR CODE GENERATOR")

    data = input("Enter text or URL: ")

    if not data.strip():
        print("Please enter some text or URL.")
        return

    filename = input("Enter filename: ").strip()

    if not filename:
        filename = "my_qr_code"

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    image.save(filename + ".png")

    print("\nQR Code generated successfully!")
    print("Saved as:", filename + ".png")


print("Python program started!")

if __name__ == "__main__":
    generate_qr()