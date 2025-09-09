import os
import time
from byteplussdkarkruntime import Ark
import requests
import base64
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Create output directory for videos
output_dir = "output_videos"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
    print(f"Created output directory: {output_dir}")

# Make sure that you have stored the API Key in the environment variable ARK_API_KEY
# Initialize the Ark client to read your API Key from an environment variable
client = Ark(
    base_url=os.environ.get("ARK_BASE_URL"),
    api_key=os.environ.get("ARK_API_KEY"),
)

if __name__ == "__main__":
    print("----- create request -----")
    
    # Example with text prompt only
    create_result = client.content_generation.tasks.create(
        model="seedance-1-0-pro-250528",  # Model ID
        content=[
            {
                # Combination of text prompt and parameters
                "type": "text",
                "text": "change image into video --resolution 720p --duration 5 --camera_fixed false"
            },
            {
                # The URL of the first frame image
                "type": "image_url",
                "image_url": {
                    "url": os.environ.get("IMAGE_URL", "https://lf3-static.bytednsdoc.com/obj/eden-cn/bdeh7uhpsuht/H5.png")
                }
            }
        ]
    )
    print(f"Task created with ID: {create_result.id}")
    
    # Poll for completion
    print("----- polling for result -----")
    while True:
        result = client.content_generation.tasks.get(task_id=create_result.id)
        print(f"Status: {result.status}")
        
        if result.status == "succeeded":
            print("Video generation completed!")
            content = getattr(result, 'content', None)
            video_url = getattr(content, 'video_url', None) if content else None
            if video_url:
                print(f"Video URL: {video_url}")
                
                # Download the video
                filename = f"{output_dir}/video_{create_result.id}.mp4"
                print(f"Downloading video to {filename}...")
                
                try:
                    response = requests.get(video_url, timeout=120)
                    if response.status_code == 200:
                        with open(filename, 'wb') as f:
                            f.write(response.content)
                        
                        file_size = os.path.getsize(filename) / (1024 * 1024)  # MB
                        print(f"✅ Video downloaded successfully ({file_size:.1f} MB)")
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                except Exception as e:
                    print(f"💥 Download error: {str(e)}")
            break
        elif result.status == "failed":
            print("Video generation failed!")
            error = getattr(result, 'error', None)
            error_msg = error.message if error else "Unknown error"
            print(f"Error: {error_msg}")
            break
        else:
            print("Still processing... waiting 5 seconds")
            time.sleep(5)