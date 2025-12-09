# import cv2
# import numpy as np
# from ultralytics import YOLO
# import os

# print("Starting Object Detection and Tracking...")

# # ========== SETTINGS ==========
# VIDEO_FILE = "sample_video.mp4"  # Change to your video file name
# OUTPUT_FILE = "output_with_tracking.mp4"

# # ========== LOAD MODEL ==========
# print("Loading YOLO model...")
# model = YOLO("yolov8n.pt")  # Free pre-trained model

# # ========== OPEN VIDEO FILE ==========
# print(f"Opening video file: {VIDEO_FILE}")
# cap = cv2.VideoCapture(VIDEO_FILE)

# # Check if video opened successfully
# if not cap.isOpened():
#     print(f"Error: Cannot open video file '{VIDEO_FILE}'")
#     print("Make sure:")
#     print("1. Video file exists in the same folder")
#     print("2. File name is correct")
#     print("3. It's an MP4, AVI, or MOV file")
#     exit()

# # Get video properties for saving output
# fps = int(cap.get(cv2.CAP_PROP_FPS))
# width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# print(f"Video Info: {width}x{height} at {fps} FPS ({total_frames} frames)")

# # ========== SETUP OUTPUT VIDEO ==========
# fourcc = cv2.VideoWriter_fourcc(*'mp4v')
# out = cv2.VideoWriter(OUTPUT_FILE, fourcc, fps, (width, height))

# # ========== PROCESS VIDEO ==========
# frame_count = 0
# print("Processing video frames...")

# while cap.isOpened():
#     ret, frame = cap.read()
    
#     if not ret:
#         break  # End of video
    
#     frame_count += 1
#     print(f"Processing frame {frame_count}/{total_frames}", end='\r')
    
#     # ========== DETECT + TRACK OBJECTS ==========
#     results = model.track(frame, persist=True, verbose=False)
    
#     # ========== DRAW RESULTS ==========
#     if results[0].boxes is not None:
#         boxes = results[0].boxes
        
#         # Check if tracking IDs are available
#         if boxes.id is not None:
#             for box, track_id in zip(boxes, boxes.id):
#                 # Get box coordinates
#                 x1, y1, x2, y2 = map(int, box.xyxy[0])
                
#                 # Draw rectangle
#                 color = (0, 255, 0)  # Green
#                 thickness = 2
#                 cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
                
#                 # Get object name and tracking ID
#                 obj_name = model.names[int(box.cls)]
#                 label = f"{obj_name} ID:{int(track_id)}"
                
#                 # Put text above box
#                 text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
#                 cv2.rectangle(frame, (x1, y1-text_size[1]-5), (x1+text_size[0], y1), color, -1)
#                 cv2.putText(frame, label, (x1, y1-5), 
#                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
    
#     # ========== ADD INFO TEXT ==========
#     info_text = f"Frame: {frame_count} | Objects Detected: {len(boxes) if results[0].boxes is not None else 0}"
#     cv2.putText(frame, info_text, (10, 30), 
#                 cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    
#     # ========== SAVE FRAME ==========
#     out.write(frame)
    
#     # ========== SHOW PREVIEW ==========
#     cv2.imshow('Object Detection & Tracking', frame)
    
#     # Press 'q' to quit early
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         print("\nStopped by user")
#         break

# # ========== CLEANUP ==========
# cap.release()
# out.release()
# cv2.destroyAllWindows()

# print(f"\n✅ Processing complete!")
# print(f"   Input: {VIDEO_FILE}")
# print(f"   Output: {OUTPUT_FILE}")
# print(f"   Total frames processed: {frame_count}")
# print(f"   Output video saved successfully!")

import cv2
import numpy as np
from ultralytics import YOLO
import os
import time

print("🚀 Starting Object Detection and Tracking with Video File")
print("=" * 60)

# ========== SETTINGS ==========
# USING YOUR VIDEO FILE NAME
VIDEO_FILE = "QHXE7839.mp4"  # Your video file name
OUTPUT_FILE = "QHXE7839_with_tracking.mp4"

print(f"📁 Looking for video file: {VIDEO_FILE}")

# Check if file exists
if not os.path.exists(VIDEO_FILE):
    print(f"❌ Error: File '{VIDEO_FILE}' not found!")
    print("Please check:")
    print(f"1. Is '{VIDEO_FILE}' in the same folder as this script?")
    print(f"2. File extension correct? (Should be .mp4, .avi, .mov, etc.)")
    print(f"3. Full file name is: {VIDEO_FILE}")
    
    # List files in current folder to help
    print("\n📂 Files in current folder:")
    for file in os.listdir('.'):
        if file.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
            print(f"   - {file}")
    
    # Ask user if they want to use a different name
    user_input = input(f"\nDo you want to use a different file name? (yes/no): ")
    if user_input.lower() == 'yes':
        VIDEO_FILE = input("Enter the correct video file name: ")
    else:
        exit()

# ========== LOAD MODEL ==========
print("\n📦 Loading YOLO model...")
try:
    model = YOLO("yolov8n.pt")  # Free pre-trained model
    print("✅ Model loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    print("Make sure you have internet connection for first download")
    exit()

# ========== OPEN VIDEO FILE ==========
print(f"\n🎬 Opening video file: {VIDEO_FILE}")
cap = cv2.VideoCapture(VIDEO_FILE)

# Check if video opened successfully
if not cap.isOpened():
    print(f"❌ Error: Cannot open video file '{VIDEO_FILE}'")
    print("\nPossible solutions:")
    print("1. Try installing codecs: pip install opencv-contrib-python")
    print("2. Convert video to MP4 format")
    print("3. Use full path: C:/Users/Name/Videos/QHXE7839.mp4")
    exit()

# Get video properties
fps = int(cap.get(cv2.CAP_PROP_FPS))
if fps == 0:
    fps = 30  # Default if can't detect
    
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

print(f"✅ Video opened successfully!")
print(f"📊 Video Info:")
print(f"   • Resolution: {width} x {height}")
print(f"   • FPS: {fps}")
print(f"   • Total frames: {total_frames}")
print(f"   • Output file: {OUTPUT_FILE}")

# ========== SETUP OUTPUT VIDEO ==========
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(OUTPUT_FILE, fourcc, fps, (width, height))

# ========== PROCESS VIDEO ==========
frame_count = 0
objects_detected = 0
start_time = time.time()

print("\n⏳ Processing video...")
print("Press 'q' in the window to stop early")
print("=" * 60)

while cap.isOpened():
    ret, frame = cap.read()
    
    if not ret:
        print("\n✅ Reached end of video")
        break
    
    frame_count += 1
    
    # Show progress every 10 frames
    if frame_count % 10 == 0:
        elapsed = time.time() - start_time
        fps_current = frame_count / elapsed if elapsed > 0 else 0
        percent = (frame_count / total_frames * 100) if total_frames > 0 else 0
        print(f"⏱  Frame: {frame_count}/{total_frames} ({percent:.1f}%) | FPS: {fps_current:.1f}", end='\r')
    
    # ========== DETECT + TRACK OBJECTS ==========
    results = model.track(frame, persist=True, verbose=False)
    
    # ========== DRAW RESULTS ==========
    if results[0].boxes is not None:
        boxes = results[0].boxes
        frame_objects = len(boxes)
        objects_detected += frame_objects
        
        # Check if tracking IDs are available
        if boxes.id is not None:
            for box, track_id in zip(boxes, boxes.id):
                # Get box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                
                # Choose color based on object type
                obj_id = int(box.cls)
                colors = [
                    (0, 255, 0),    # Green - people
                    (255, 0, 0),    # Blue - vehicles
                    (0, 0, 255),    # Red - important items
                    (255, 255, 0),  # Cyan
                    (255, 0, 255),  # Magenta
                    (0, 255, 255)   # Yellow
                ]
                color = colors[obj_id % len(colors)]
                
                # Draw rectangle
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                
                # Get object name and tracking ID
                obj_name = model.names[obj_id]
                label = f"{obj_name} ID:{int(track_id)}"
                
                # Put text with background
                text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
                cv2.rectangle(frame, (x1, y1-text_size[1]-5), (x1+text_size[0], y1), color, -1)
                cv2.putText(frame, label, (x1, y1-5), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
    
    # ========== ADD INFO TEXT ==========
    # Top-left info panel
    info_text = f"Frame: {frame_count}/{total_frames}"
    cv2.putText(frame, info_text, (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
    
    # Object count
    obj_count_text = f"Objects: {len(boxes) if results[0].boxes is not None else 0}"
    cv2.putText(frame, obj_count_text, (10, 60), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # File name
    cv2.putText(frame, f"File: {VIDEO_FILE}", (10, height - 40), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Controls info
    cv2.putText(frame, "Press 'q' to quit", (10, height - 20), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # ========== SAVE FRAME ==========
    out.write(frame)
    
    # ========== SHOW PREVIEW ==========
    cv2.imshow(f'Object Tracking: {VIDEO_FILE}', frame)
    
    # ========== KEYBOARD CONTROL ==========
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("\n⚠ Stopped by user (Q pressed)")
        break

# ========== CLEANUP ==========
cap.release()
out.release()
cv2.destroyAllWindows()

# ========== FINAL STATISTICS ==========
elapsed_time = time.time() - start_time
avg_fps = frame_count / elapsed_time if elapsed_time > 0 else 0

print("\n" + "=" * 60)
print("📊 PROCESSING COMPLETE!")
print("=" * 60)
print(f"📁 Input File:  {VIDEO_FILE}")
print(f"💾 Output File: {OUTPUT_FILE}")
print(f"🎞  Frames Processed: {frame_count}")
print(f"⏱  Time Taken: {elapsed_time:.2f} seconds")
print(f"⚡ Average FPS: {avg_fps:.2f}")
print(f"🎯 Objects Detected: {objects_detected} total")
print(f"📈 Objects per frame: {objects_detected/frame_count:.2f}" if frame_count > 0 else "📈 Objects per frame: 0")
print("=" * 60)
print("✅ Task Completed Successfully !")


# import cv2
# from ultralytics import YOLO

# # -----------------------------------------------------
# # SIMPLE OBJECT DETECTION + TRACKING USING YOLOv8
# # -----------------------------------------------------

# # Load YOLOv8 nano model (free + fastest)
# model = YOLO("yolov8n.pt")

# # Your video file
# video_path = "QHXE7839.mp4"   # <--- your file name here
# cap = cv2.VideoCapture(video_path)

# if not cap.isOpened():
#     print("Error: Could not open video file.")
#     exit()

# print("Running object detection + tracking... Press 'q' to quit.")

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     # YOLO tracking (persist=True keeps track IDs)
#     results = model.track(frame, persist=True)

#     # Annotated frame from YOLO (shows boxes + labels + IDs)
#     annotated_frame = results[0].plot()

#     # Display output
#     cv2.imshow("YOLOv8 Object Tracking", annotated_frame)

#     # Quit on pressing Q
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()

# print("Finished.")





# import cv2
# from ultralytics import YOLO

# # ------------------------------------------
# # FINAL PROJECT: Object Detection + Tracking
# # ------------------------------------------

# # Load YOLO model (nano = fastest + free)
# model = YOLO("yolov8n.pt")

# # Your video file
# video_path = "QHXE7839.mp4"   # your provided video file

# cap = cv2.VideoCapture(video_path)

# if not cap.isOpened():
#     print("Error: Could not open input video.")
#     exit()

# # Save output video
# save_output = True
# output_name = "output_result.mp4"

# if save_output:
#     width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#     height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
#     fps = cap.get(cv2.CAP_PROP_FPS)
#     if fps == 0:
#         fps = 25

#     fourcc = cv2.VideoWriter_fourcc(*"mp4v")
#     writer = cv2.VideoWriter(output_name, fourcc, fps, (width, height))
#     print(f"Saving output to: {output_name}")

# # Store object paths for motion trails
# paths = {}

# print("Running... Press 'q' to exit.")

# frame_count = 0

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     frame_count += 1

#     # Run tracking (persist=True gives same ID to same object)
#     results = model.track(frame, persist=True)

#     annotated = results[0].plot()  # YOLO built-in annotations

#     # Extract track info
#     if results[0].boxes.id is not None:
#         ids = results[0].boxes.id.cpu().numpy().astype(int)
#         boxes = results[0].boxes.xyxy.cpu().numpy()

#         for obj_id, box in zip(ids, boxes):
#             x1, y1, x2, y2 = map(int, box)

#             # center point
#             cx = int((x1 + x2) / 2)
#             cy = int((y1 + y2) / 2)

#             # Store center points for motion trails
#             if obj_id not in paths:
#                 paths[obj_id] = []
#             paths[obj_id].append((cx, cy))

#             # Draw center dot
#             cv2.circle(annotated, (cx, cy), 4, (0, 255, 255), -1)

#             # Draw motion trail
#             pts = paths[obj_id][-30:]  # last 30 positions
#             for i in range(1, len(pts)):
#                 cv2.line(annotated, pts[i-1], pts[i], (0, 255, 255), 2)

#     # Count active objects
#     total_objects = len(paths)

#     # Display object count
#     cv2.rectangle(annotated, (10, 10), (260, 60), (0, 0, 0), -1)
#     cv2.putText(annotated, f"Total Objects: {total_objects}", (20, 45),
#                 cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

#     # Display FPS
#     cv2.putText(annotated, f"Frame: {frame_count}", (10, 90),
#                 cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

#     # Show result
#     cv2.imshow("Final Object Tracking Project", annotated)

#     # Save output file
#     if save_output:
#         writer.write(annotated)

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# if save_output:
#     writer.release()
# cv2.destroyAllWindows()

# print("Finished! Video saved as:", output_name)