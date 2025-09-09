# BytePlus Video Generation

A simple Python program that uses the BytePlus SDK to generate videos from text prompts.

## Prerequisites

- Python 3.7+
- BytePlus API Key

## Installation

1. Install the required packages:
```bash
pip install -r requirements.txt
```

2. Copy the environment file and configure it:
```bash
cp .env.example .env
```

3. Edit `.env` file with your actual values:
```
ARK_API_KEY=your_actual_api_key

```

## Usage

Run the video generation script:
```bash
python video_generation.py
```

The script will:
1. Create a video generation task using the SeeDANCE model
2. Poll for completion status every 5 seconds
3. Display the result when completed

## Configuration

You can modify the video generation parameters in the text prompt:
- `--resolution`: Video resolution (e.g., 720p, 1080p)
- `--duration`: Video duration in seconds
- `--camera_fixed`: Whether the camera is fixed (true/false)

## Example Output

```
----- create request -----
Task created with ID: task_123456789
----- polling for result -----
Status: processing
Still processing... waiting 5 seconds
Status: completed
Video generation completed!
Output: [video_url_or_data]
```