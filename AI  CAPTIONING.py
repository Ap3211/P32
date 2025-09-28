import requests
from PIL import Image
from io import BytesIO
from config import HF_API_KEY

IMAGE_FOLDER = "images/"
HEADERS = {"Authorization": f"Bearer {HF_API_KEY}"}
API_URL = "https://api-inference.huggingface.co/models/nlpconnect/vit-gpt2-image-captioning"

def generate_caption(image_path):
    try:
        with open(image_path, "rb") as img_file:
            response = requests.post(API_URL, headers=HEADERS, files={"file": img_file})
        response.raise_for_status()
        result = response.json()
        return result[0]["generated_text"]
    except Exception as e:
        return f" Error for {image_path}: {e}"

def main():
    print(" Multi-Image Captioning (No directory scanning)")
    print(" Enter image filenames one by one (e.g., image1.jpg). Type 'done' when finished.\n")

    image_files = []
    while True:
        filename = input(" Image filename: ").strip()
        if filename.lower() == "done":
            break
        image_files.append(IMAGE_FOLDER + filename)

    if not image_files:
        print(" No image files provided.")
        return

    for img_path in image_files:
        print(f"\n Processing: {img_path}")
        caption = generate_caption(img_path)
        print(f" Caption: {caption}")

if __name__ == "__main__":
    main()
