#!/usr/bin/env python3
"""
RTSP Stream Reader
Reads frames from an RTSP stream and saves a few images.
"""

import cv2
import os
import sys
from datetime import datetime

# RTSP stream URL - can be overridden by environment variable
RTSP_URL = os.getenv("RTSP_URL", "rtsp://716f898c7b71.entrypoint.cloud.wowza.com:1935/app-8F9K44lJ/304679fe_stream2")

# Number of images to save
NUM_IMAGES = 5

# Directory to save images
OUTPUT_DIR = "images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def read_and_save_images():
    """Read from RTSP stream and save a few images."""
    print(f"Connecting to RTSP stream: {RTSP_URL}")
    
    # Open the RTSP stream
    cap = cv2.VideoCapture(RTSP_URL)
    
    if not cap.isOpened():
        print("Error: Could not open RTSP stream")
        sys.exit(1)
    
    print("Stream opened successfully. Reading frames...")
    
    frame_count = 0
    saved_count = 0
    
    # Read frames and save every Nth frame
    # We'll save images spaced out to get different frames
    save_interval = 30  # Save every 30th frame to get different images
    
    try:
        while saved_count < NUM_IMAGES:
            ret, frame = cap.read()
            
            if not ret:
                print(f"Error: Could not read frame {frame_count}")
                sys.exit(1)
            
            frame_count += 1
            
            # Save frame at intervals
            if frame_count % save_interval == 0:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
                filename = os.path.join(OUTPUT_DIR, f"frame_{saved_count + 1}_{timestamp}.jpg")
                cv2.imwrite(filename, frame)
                saved_count += 1
                print(f"Saved image {saved_count}/{NUM_IMAGES}: {filename}")
                
                # Small delay to ensure we get different frames
                cv2.waitKey(100)
        
        if saved_count < NUM_IMAGES:
            print(f"Error: Only saved {saved_count}/{NUM_IMAGES} images")
            sys.exit(1)
        
        print(f"\nSuccessfully saved {saved_count} images to {OUTPUT_DIR}/")
        
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    read_and_save_images()
    sys.exit(0)
