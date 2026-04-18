from PIL import Image 

image=Image.open("images.jpg")
image.show()
print(f"размер: {image.size}")
print(f"формат: {image.format}")
print(f"цветовая модель: {image.mode}")