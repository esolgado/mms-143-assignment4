import cv2
import subprocess

# Load the original video
video_path = "myvideo.mp4"

# Output files
grayscale_video = "grayscale_video.mp4"
final_video = "final_video_with_audio.mp4"
audio_file = "audio.aac"

# Open the video
video = cv2.VideoCapture(video_path)

# Get video properties
fps = int(video.get(cv2.CAP_PROP_FPS))
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

frame_size = (width, height)

# Print video information
print("FPS:", fps)
print("Resolution:", frame_size)
print("Total Frames:", total_frames)

# Create output video writer
fourcc = cv2.VideoWriter_fourcc(*'XVID')

output = cv2.VideoWriter(
    grayscale_video,
    fourcc,
    fps,
    frame_size,
    isColor=False
)

# Read and process each frame
while True:

    success, frame = video.read()

    # Stop when video ends
    if not success:
        break

    # Convert frame to grayscale
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Add text overlay
    cv2.putText(
        gray_frame,
        "Grayscale Video using Python for MMS143",
        (30, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255),
        2
    )

    # Save processed frame
    output.write(gray_frame)

    # Show preview window
    cv2.imshow("Grayscale Video", gray_frame)

    # Press Q to quit
    if cv2.waitKey(int(1000 / fps)) & 0xFF == ord('q'):
        break

# Release resources
video.release()
output.release()
cv2.destroyAllWindows()

# Extract audio from original video
subprocess.run([
    'ffmpeg',
    '-i', video_path,
    '-q:a', '0',
    '-map', 'a',
    audio_file
])

# Merge grayscale video with original audio
subprocess.run([
    'ffmpeg',
    '-i', grayscale_video,
    '-i', audio_file,
    '-c:v', 'copy',
    '-c:a', 'aac',
    final_video
])

print("Video processing complete!")