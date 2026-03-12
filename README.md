# GStreamer RTSP Re-Proxy Service

## Project Overview

This project demonstrates a **simple RTSP re-proxy service using GStreamer**.
The service reads an RTSP stream from an input source and republishes it to another RTSP endpoint.

This setup is useful for scenarios where a stream needs to be **redistributed, processed, or monitored** without connecting multiple clients directly to the original source.

---

## Architecture Explanation

The system architecture works as follows:

```
FFmpeg (test stream generator)
        │
        ▼
MediaMTX RTSP Server
rtsp://localhost:8554/mystream
        │
        ▼
Python Reproxy Service (reproxy.py)
        │
        ▼
GStreamer Pipeline
        │
        ▼
MediaMTX RTSP Server
rtsp://localhost:8554/output
        │
        ▼
Client (VLC / ffplay)
```

### Components

**FFmpeg**
Generates a test RTSP stream.

**MediaMTX**
Acts as the RTSP server that hosts input and output streams.

**Python Reproxy Service**
Runs a GStreamer pipeline using `subprocess`.

**GStreamer Pipeline**
Processes and forwards the RTSP stream.

**Client (VLC / ffplay)**
Used to view the final stream.

---

## Project Structure

```
gstreamer-rtsp-reproxy
│
├── app
│   └── reproxy.py
│
├── docker
│   └── Dockerfile
│
├── diagrams
│   └── architecture.png
│
├── docker-compose.yml
└── README.md
```

---

## Setup Instructions

### 1. Install Requirements

Make sure the following tools are installed:

* Python 3.x
* GStreamer
* FFmpeg
* MediaMTX
* Docker (optional)

---

### 2. Start the RTSP Server

Run MediaMTX:

```
mediamtx.exe
```

The RTSP server will start at:

```
rtsp://localhost:8554
```

---

## How to Run the Pipeline

Generate a test RTSP stream using FFmpeg:

```
ffmpeg -re -f lavfi -i testsrc=size=1280x720:rate=30 -c:v libx264 -f rtsp rtsp://localhost:8554/mystream
```

Input stream:

```
rtsp://localhost:8554/mystream
```

---

## Run the Repr
