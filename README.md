# RTSP Stream Reader

A Python script to read frames from an RTSP stream and save images.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the script:
```bash
python read_stream.py
```

The script will:
- Connect to the RTSP stream
- Read frames from the stream
- Save 5 images to the `images/` directory

## Configuration

You can modify the following variables in `read_stream.py`:
- `NUM_IMAGES`: Number of images to save (default: 5)
- `RTSP_URL`: The RTSP stream URL
- `save_interval`: Frame interval for saving images (default: 30)
