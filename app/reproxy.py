import subprocess

pipeline = [
    r"D:\Users\bin\gst-launch-1.0.exe",
    "rtspsrc", "location=rtsp://localhost:8554/mystream", "latency=0", "protocols=tcp",
    "!", "rtph264depay",
    "!", "decodebin",
    "!", "x264enc", "bitrate=2048",
    "!", "rtspclientsink", "location=rtsp://localhost:8554/output"
]

try:
    print("Starting RTSP Reproxy Pipeline...")
    subprocess.run(pipeline)
except KeyboardInterrupt:
    print("Stopping pipeline...")