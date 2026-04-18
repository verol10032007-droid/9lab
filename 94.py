from PIL import Image, ImageDraw, ImageFont

image=Image.open("images.jpg")
draw = ImageDraw.Draw(image)
font = ImageFont.truetype("arial.ttf", 50)
draw.text((50, 50), "водяной знак", font=font)
image.show()
print(f"размер: {image.size}")
image.save("imagefont.jpg")
