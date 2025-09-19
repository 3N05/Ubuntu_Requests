import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL, or generate one if not available."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def is_valid_image(response, max_size=10*1024*1024):
    """
    Check if response is a valid image.
    - Must contain 'image' in Content-Type.
    - Must not exceed max_size (default 10MB).
    """
    content_type = response.headers.get("Content-Type", "")
    if "image" not in content_type.lower():
        return False, "Not an image file"
    
    content_length = response.headers.get("Content-Length")
    if content_length and int(content_length) > max_size:
        return False, "File too large"
    
    if len(response.content) > max_size:
        return False, "File too large (checked after download)"
    
    return True, None

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get multiple URLs from user
    urls = input("Please enter image URLs separated by spaces: ").split()
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    # Track duplicate files using hash set
    downloaded_hashes = set()
    
    for url in urls:
        try:
            print(f"\nFetching: {url}")
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            # Validate the response as an image
            valid, reason = is_valid_image(response)
            if not valid:
                print(f"✗ Skipping {url} ({reason})")
                continue
            
            # Prevent duplicate downloads using MD5 hash
            file_hash = hashlib.md5(response.content).hexdigest()
            if file_hash in downloaded_hashes:
                print(f"✗ Skipping duplicate image from {url}")
                continue
            downloaded_hashes.add(file_hash)
            
            # Extract filename
            filename = get_filename_from_url(url)
            filepath = os.path.join("Fetched_Images", filename)
            
            # If filename already exists, avoid overwriting
            base, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(filepath):
                filename = f"{base}_{counter}{ext}"
                filepath = os.path.join("Fetched_Images", filename)
                counter += 1
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
