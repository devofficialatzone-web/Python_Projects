import qrcode

url = input("Enter text or URL: ")
img = qrcode.make(url)

img.show()
print()

#-------------------------CHATGPT------------------------
def qr():

    url = input("Enter text or URL: ")
    img = qrcode.make(url)

    img.save("qr.png")   # saves the QR
    img.show()           # opens the image

    print("QR Code generated successfully!")

#qr()
