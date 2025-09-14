import os
import requests
from urllib.parse import urlparse


def fetch_image(url):
    """
    Fetches an image from a URL and saves it locally.
    Ubuntu Principles:
    - Community: Connects to the wider web community by downloading from online sources.
    - Respect: Handles errors gracefully without crashing.
    - Sharing: Saves images in an organized folder for future sharing.
    - Practicality: Provides a real-world tool for downloading images.
    """
    # Directory for storing images (organized for sharing)
    directory = "Fetched_Images"
    os.makedirs(directory, exist_ok=True)

    try:
        # Community: Fetch the image from the internet
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Ensure unique filename to avoid overwriting
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(os.path.join(directory, filename)):
            filename = f"{base}_{counter}{ext}"
            counter += 1

        # Save image in binary mode (Practicality + Sharing)
        filepath = os.path.join(directory, filename)
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully downloaded and saved as '{filepath}'")

    # Respect: Gracefully handle all potential errors
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the URL.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"Error fetching the image: {err}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    url_input = input("Enter the URL of the image to fetch: ").strip()
    if url_input:
        fetch_image(url_input)
    else:
        print("No URL provided. Exiting.")
