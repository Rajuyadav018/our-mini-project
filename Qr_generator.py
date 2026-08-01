import qrcode

data = input("Enter text or URL: ")

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")

file_name = input("Enter file name (without .png): ")

img.save(file_name + ".png")

print("✅ QR Code Generated Successfully!")
print("Saved as:", file_name + ".png")