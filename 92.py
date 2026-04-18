from PIL import Image 

image=Image.open("images.jpg")
image.show()
res_image2 = image.reduce(3)
res_image2.save("2images.jpg")

image3 = image.transpose(Image.FLIP_LEFT_RIGHT)
image3.save("images3.jpg")

image4 = image.transpose(Image.FLIP_TOP_BOTTOM)
image4.save("images4.jpg")

