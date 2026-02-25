from PIL import Image, ImageDraw, ImageFont

image = Image.open("template.jpg")
draw = ImageDraw.Draw(image)

name = input("Ism va familiya: ")

try:
    font = ImageFont.truetype("arial.ttf", 80)
except:
    font = ImageFont.load_default()

width, height = image.size
text_width, text_height = draw.textsize(name, font=font)

x = (width - text_width) / 2
y = height / 2

draw.text((x, y), name, fill="black", font=font)

image.save("certificate_result.jpg")
print("Tayyor!")