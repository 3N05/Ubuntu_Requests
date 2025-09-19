Ubuntu-Inspired Image Fetcher 🖼️

"I am because we are." – Ubuntu Philosophy

This project is a Python script that fetches images from the internet in the spirit of community, respect, and sharing.
It allows you to download images safely, organize them in a folder, and avoid duplicates, while handling errors gracefully.

✨ Features

✅ Fetch one or multiple images at once

✅ Creates a Fetched_Images folder automatically

✅ Ensures downloads are valid images only (checks HTTP headers)

✅ Skips files that are too large (>10MB by default)

✅ Prevents duplicate downloads using MD5 hashing

✅ Avoids overwriting files by renaming them if needed

✅ Handles errors respectfully without crashing

🛠️ Installation

Clone this repository:
git clone https://github.com/
<your-username>/Ubuntu_Requests.git
cd Ubuntu_Requests

Install dependencies:
pip install requests

▶️ Usage

Run the script:
python ubuntu_fetcher.py

Example:

Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter image URLs separated by spaces: https://example.com/pic1.jpg
 https://example.com/pic2.png

Fetching: https://example.com/pic1.jpg

✓ Successfully fetched: pic1.jpg
✓ Image saved to Fetched_Images/pic1.jpg

Fetching: https://example.com/pic2.png

✓ Successfully fetched: pic2.png
✓ Image saved to Fetched_Images/pic2.png

Connection strengthened. Community enriched.

🔒 Precautions

Downloads are only saved if the file is a valid image.

Large files (>10MB) are skipped to avoid misuse.

Duplicate images are detected and skipped.

Files are renamed automatically if the same name already exists.

🌍 Ubuntu Principles

Community → Connects to the wider web.

Respect → Handles errors gracefully.

Sharing → Organizes images for future use.

Practicality → A useful everyday tool.

"A person is a person through other persons." – Ubuntu Philosophy

📜 License

This project is shared openly under the MIT License.
You are free to use, modify, and share it in the spirit of Ubuntu.