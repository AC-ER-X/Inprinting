import requests
from PIL import Image
from io import BytesIO


API_URL = 
API_KEY =   
image_path =  
mask_path =           
prompt = "Restore the damaged parts and make the image look natural"


headers = {
    "Authorization": f"Bearer {API_KEY}"
}


with open(image_path, "rb") as img_file:
    image_data = img_file.read()

with open(mask_path, "rb") as mask_file:
    mask_data = mask_file.read()

payload = {
    "model": "gpt-image-1",
    "prompt": prompt,
    "size": "1024x1024"  
}

files = {
    "image": ("image.png", image_data, "image/png"),
    "mask": ("mask.png", mask_data, "image/png"),
}


response = requests.post(API_URL, headers=headers, data=payload, files=files)


if response.status_code == 200:
    result = response.json()
    image_base64 = result["data"][0]["b64_json"]
    
  
    import base64
    image_bytes = base64.b64decode(image_base64)
    inpainted_image = Image.open(BytesIO(image_bytes))
    inpainted_image.save("inpainted_result.png")
    print("✅ Inpainted image saved as 'inpainted_result.png'")
else:
    print("❌ Error:", response.status_code, response.text)
