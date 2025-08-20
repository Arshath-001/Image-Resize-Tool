import os
from PIL import Image

input_folder = "images"
output_folder = "output"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

new_width = 800
new_height = 600

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png",".jpg",".jpeg")):
        img_path = os.path.join(input_folder,filename)
        img  = Image.open(img_path)

        resized_img = img.resize((new_width,new_height))

        save_path = os.path.join(output_folder,filename)
        resized_img.save(save_path)

        print(f"{filename} Resized and Saved to {save_path}")

        print("🙌 All images Resized successfully")
        