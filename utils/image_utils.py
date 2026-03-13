from PIL import Image

def preprocess_image(path):

    img = Image.open(path)

    img = img.resize((512,512))

    return img