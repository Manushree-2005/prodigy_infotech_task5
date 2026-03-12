import torch
import torchvision.transforms as transforms
from PIL import Image
import matplotlib.pyplot as plt

def load_image(path):
    image = Image.open(path).convert("RGB")
    transform = transforms.Compose([
        transforms.Resize((256,256)),
        transforms.ToTensor()
    ])
    image = transform(image).unsqueeze(0)
    return image

content_path = "content.jpg"
style_path = "style.jpg"

content = load_image(content_path)
style = load_image(style_path)

plt.subplot(1,2,1)
plt.imshow(Image.open(content_path))
plt.title("Content Image")

plt.subplot(1,2,2)
plt.imshow(Image.open(style_path))
plt.title("Style Image")

plt.show()