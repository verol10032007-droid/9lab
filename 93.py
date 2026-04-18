from PIL import Image 

image=("1.jpg", "3.jpg", "5.jpg", "Сибирь.jpg", "images.jpg")
for i in image:
    image=Image.open(i)
    rotated = image.rotate(180)
    rotated.save("n"+i)