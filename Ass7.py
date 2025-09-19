import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extracts filename from URL or generates a safe one"""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def file_already_exists(filepath, content):
    """Check if an identical file already exists (by hash)"""
    if not os.path.exists(filepath):
        return False
    
    with open(filepath, "rb") as f:
        existing_content = f.read()
    
    return hashlib.md5(existing_content).hexdigest() == hashlib.md5(content).hexdigest()

def fetch_image(url):
    """Download and save a single image"""
    try:
        # Fetch image with timeout
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()

        # Check content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, type={content_type})")
            return

        # Create directory
        os.makedirs("Fetched_Images", exist_ok=True)

        # Get filename
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        # Check duplicate
        content = response.content
        if os.path.exists(filepath) and file_already_exists(filepath, content):
            print(f"⚠ Skipped duplicate: {filename}")
            return

        # Save the image
        with open(filepath, "wb") as f:
            f.write(content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask user for multiple URLs
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    if not urls:
        print("✗ No URLs provided. Exiting.")
        return

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
