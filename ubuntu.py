import os
import requests
from urllib.parse import urlparse
from uuid import uuid4

#  Prompt user for image URL
image_url = input("Enter the image URL: ").strip()

#  Create directory if it doesn't exist
output_dir = "Fetched_Images"
os.makedirs(output_dir, exist_ok=True)

try:
    #  Fetch image from the web
    response = requests.get(image_url, timeout=10)
    response.raise_for_status()  # ww Raise error for bad status codes
    #  Extract filename from URL
    parsed_url = urlparse(image_url)
    filename = os.path.basename(parsed_url.path)

    #  If filename is missing, generate one
    if not filename or '.' not in filename:
        filename = f"image_{uuid4().hex}.jpg"

    #  Save image in binary mode
    filepath = os.path.join(output_dir, filename)
    with open(filepath, "wb") as file:
        file.write(response.content)
    print(f" Image saved successfully as '{filename}' in '{output_dir}'.")

except requests.exceptions.RequestException as e:
    print(" Failed to fetch image. Please check the URL or your connection.")
    print(f"Error details: {e}")