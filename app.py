import qrcode


website = input("Enter the website URL: ")

img = qrcode.make(website)
type(img)  # qrcode.image.pil.PilImage
img.save("output.png")


