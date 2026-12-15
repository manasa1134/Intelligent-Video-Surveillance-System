# Intelligent Video Surveillance System

A Streamlit-based computer-vision demo for analysing uploaded videos, detecting common objects, reviewing timestamped events, and exporting detection logs. Built using Python, OpenCV, YOLOv8, and Pandas.

## Live Demo

[Open the Intelligent Video Surveillance Streamlit App](https://intelligent-video-surveillance-system-aelgpbvskyd8yjypkes27q.streamlit.app/)

Upload a short MP4/AVI/MOV sample video, choose object classes, and click **Analyse video**.

> **Important:** This is an assistive demo, not a production security system. Detections can be incorrect and require human review. Face detection is non-identifying: the app does not recognize who a person is, match faces to names, or track identities.

## Features

- Upload recorded videos in MP4, AVI, MOV, MKV, MPEG, or MPG formats.
- Detect common classes with the lightweight YOLOv8 nano model: person, bicycle, car, motorcycle, bus, and truck.
- Optionally detect visible faces with OpenCV Haar cascades and draw face boxes. This detects face-like regions only; it does not identify people.
- Configure the confidence threshold and object classes.
- Sample frames to limit processing time.
- Display annotated frame previews with bounding boxes, class labels, and confidence scores.
- Generate timestamped detection-event records.
- Optional central rectangular review zone and event flagging.
- Dashboard summary with detection count, unique classes, sampled frames, and processing time.
- Bar-chart summaries and an event table.
- Export detection events to CSV.

## Technology Stack

| Area | Technology |
|---|---|
| Language | Python |
| Video processing | OpenCV |
| Object detection | Ultralytics YOLOv8n |
| Data handling | Pandas |
| Dashboard | Streamlit |
| Version control | Git and GitHub |

## Run Locally

1. Install Python 3.10 or 3.11.
2. Clone this repository:
   `git clone https://github.com/manasa1134/Intelligent-Video-Surveillance-System.git`
3. Open the project folder:
   `cd Intelligent-Video-Surveillance-System`
4. Create and activate a virtual environment (recommended).
5. Install dependencies:
   `pip install -r requirements.txt`
6. Start the application:
   `streamlit run app.py`
7. Upload a permitted video and click **Analyse video**.

The first run downloads the YOLOv8n model weights automatically. An internet connection is needed for that initial download. The model weights are not committed to this repository.

## How It Works

1. The user uploads a video.
2. OpenCV reads frames and samples them according to the configured processing limit.
3. YOLOv8n predicts object classes and bounding boxes.
4. Optional review-zone logic flags detections whose bounding boxes overlap the central region.
5. When enabled, OpenCV Haar cascades detect face-like regions without identifying people. Face events have no YOLO confidence score.
6. Pandas stores event details including timestamp, frame number, class, confidence (where available), and zone flag.
6. Streamlit displays annotated samples, summary charts, event records, and a CSV download.

## Evaluation and Limitations

This repository does not claim a measured accuracy score, precision, recall, mAP, or FPS benchmark. Those values require a labelled test dataset and repeatable evaluation. Model confidence is not the same as detection accuracy.

Known limitations:
- Face detection can produce false positives or miss faces, especially with side profiles, poor lighting, occlusion, or small faces. It does not perform facial recognition or identity tracking.
- The current implementation processes uploaded recorded videos; live camera streaming is not implemented.
- The review zone is a fixed central rectangle, not a configurable polygon or real-world restricted boundary.
- Counts represent detections across sampled frames, not unique people or vehicles.
- Detection quality depends on lighting, camera angle, occlusion, resolution, and model limitations.
- Processing time depends on video length, frame sampling, hardware, and hosting resources.

## Responsible Use and Privacy

- Process only videos you own or have permission to analyse.
- Do not upload private or identifiable footage to a public repository or public demo.
- Do not use automated detections as the sole basis for accusations or consequential decisions.
- Keep a human reviewer in the loop and follow applicable laws, consent requirements, and model licences.

## Repository Structure

```text
Intelligent-Video-Surveillance-System/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Future Improvements

- Add automated tests for video input, event generation, and edge cases.
- Add configurable polygon zones and time-based event summaries.
- Improve performance with configurable resizing and batch inference.
- Add a labelled evaluation dataset and publish reproducible metrics.
- Add downloadable annotated video output.
- Add screenshots and a short demonstration video after testing.

## Resume Description

**Intelligent Video Surveillance System | Python, OpenCV, YOLOv8, Streamlit, Pandas**

Built a video-analysis dashboard that applies YOLOv8 object detection to uploaded videos, displays annotated frame samples, records timestamped detection events, flags detections overlapping a review zone, and exports event logs to CSV.

## Author

Maintained as a learning portfolio project in Python and computer vision.
