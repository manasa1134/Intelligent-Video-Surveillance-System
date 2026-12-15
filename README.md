# Intelligent Video Surveillance System

A Streamlit-based computer-vision demo for analysing uploaded videos, detecting common objects, reviewing timestamped events, and exporting detection logs. Built as a portfolio project using Python, OpenCV, YOLOv8, and Pandas.

> **Important:** This is an assistive demo, not a production security system. Object detections can be incorrect. A human must review results. The application does not perform face recognition or identity tracking.

## Features currently implemented in this repository

- Upload recorded videos in MP4, AVI, MOV, MKV, MPEG, or MPG formats.
- Detect common classes with the lightweight YOLOv8 nano model: person, bicycle, car, motorcycle, bus, and truck.
- Configure the confidence threshold and object classes.
- Sample frames to limit processing time.
- Display annotated frame previews with bounding boxes, class labels, and confidence scores.
- Generate timestamped detection-event records.
- Optional central rectangular review zone and event flagging.
- Dashboard summary with detection count, unique classes, sampled frames, and processing time.
- Bar-chart summaries and a filterable event table.
- Export detection events to CSV.
- Handle invalid/unreadable video input with an error message.

## Technology Stack

| Area | Technology |
|---|---|
| Language | Python |
| Video processing | OpenCV |
| Object detection | Ultralytics YOLOv8n |
| Data handling | Pandas |
| Dashboard | Streamlit |
| Charts | Streamlit charts |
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

## Deploy on Streamlit Community Cloud

1. Open Streamlit Community Cloud and sign in with GitHub.
2. Select **Create app** and choose this repository.
3. Set branch to `main` and main file path to `app.py`.
4. Deploy. The platform installs packages from `requirements.txt`.
5. Allow the first startup to download the model weights.

Deployment availability and resource limits depend on the hosting platform. Video processing may be slow for large or high-resolution files; use shorter sample videos for a demo.

## How It Works

1. The user uploads a video.
2. OpenCV reads frames and samples them according to the configured processing limit.
3. YOLOv8n predicts object classes and bounding boxes.
4. Optional review-zone logic flags detections whose bounding boxes overlap the central region.
5. Pandas stores event details including timestamp, frame number, class, confidence, and zone flag.
6. Streamlit displays annotated samples, summary charts, event records, and a CSV download.

## Evaluation and Limitations

This repository does not claim a measured accuracy score, precision, recall, mAP, or FPS benchmark. Those values require a labelled test dataset and repeatable evaluation. Model confidence is not the same as detection accuracy.

Known limitations:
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
