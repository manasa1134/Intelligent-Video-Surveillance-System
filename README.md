# Intelligent Video Surveillance System

A computer-vision portfolio project exploring how video analytics can support safer, more efficient monitoring. The project is designed as a **human-in-the-loop decision-support system**: automated detections should help an operator review events, not make consequential decisions on their own.

> **Project status:** This repository currently contains the project overview and development plan. The capabilities below are proposed features, not claims that a working implementation or measured results already exist.

## Problem Statement

Manually reviewing long video recordings can be time-consuming. This project explores a workflow that processes video frames, identifies selected objects or events, and presents concise information for human review.

## Goals

- Build a clear video-processing pipeline using Python and OpenCV.
- Explore object detection on recorded video and, where practical, a live camera stream.
- Convert detections into reviewable events with timestamps.
- Present useful summaries in a simple monitoring interface.
- Evaluate reliability, speed, and limitations rather than relying only on visual examples.

## Planned Features

### Core computer-vision features

- **Video input:** Load permitted sample videos; consider webcam/live-stream input after the recorded-video workflow is stable.
- **Object detection:** Detect selected classes such as people or vehicles using a documented, suitable model.
- **Frame processing:** Resize and process frames, with configurable frame sampling to balance speed and accuracy.
- **Detection display:** Show bounding boxes, class labels, confidence scores, and timestamps.
- **Event history:** Record detections with video name, timestamp, object class, and confidence.

### Useful portfolio extensions

- **Restricted-zone monitoring:** Define a region of interest and flag when a detected object enters it.
- **People/vehicle counting:** Summarise counts by video or time interval, where the selected model supports the task.
- **Configurable event rules:** Let the operator choose which classes or zones should generate review events.
- **Monitoring dashboard:** Show total events, detections by class, and event trends using simple charts and filters.
- **Exportable report:** Export event logs to CSV for further analysis.
- **Error handling:** Handle missing videos, unsupported formats, empty frames, and unavailable camera sources gracefully.

These extensions should be added incrementally and marked as implemented only after they have working code and tests.

## Proposed Technology Stack

| Area | Technology |
|---|---|
| Programming | Python |
| Video processing | OpenCV |
| Data handling | Pandas |
| Object detection | A documented pre-trained computer-vision model (to be selected and evaluated) |
| Interface | Streamlit (proposed; confirm during implementation) |
| Visualisation | Plotly or Matplotlib |
| Version control | Git and GitHub |
| Testing | Pytest (planned) |

Only list a tool as part of the implemented stack after it is actually used in the repository.

## High-Level Workflow

1. Load a permitted video file or supported camera source.
2. Read frames and apply preprocessing.
3. Run the selected detection model on sampled frames.
4. Apply optional zone or event rules to the detections.
5. Store event metadata such as timestamp, class, and confidence.
6. Display annotated frames and event summaries for human review.
7. Export the event log when that feature is implemented.

## Evaluation Plan

A credible computer-vision project should report measured results on a documented test set. Planned evaluation includes:

- **Precision and recall:** Understand false alarms and missed detections.
- **F1-score / mAP:** Use suitable metrics for the selected detection task and model.
- **Processing speed:** Record frames per second (FPS) and/or average processing time.
- **Test coverage:** Check normal videos, empty or corrupted inputs, unsupported formats, and camera failures.
- **Failure analysis:** Document difficult lighting, occlusion, crowded scenes, and other cases where detections may be unreliable.

No accuracy, FPS, or performance figures are claimed until tests have actually been run. Record the dataset source, test conditions, hardware, and model version alongside any future results.

## Architecture (Proposed)

```text
Video File / Camera
        |
        v
Frame Reader (OpenCV)
        |
        v
Preprocessing / Frame Sampling
        |
        v
Object Detection Model
        |
        v
Event Rules (optional zones / counts)
        |
        +------> Event Log / CSV
        |
        v
Monitoring Dashboard
        |
        v
Human Review
```

## Repository Structure (Target)

```text
Intelligent-Video-Surveillance-System/
├── README.md
├── app.py                 # Planned user interface
├── requirements.txt       # Planned dependencies
├── src/                   # Video processing and detection modules
├── models/                # Model configuration/weights if permitted
├── data/                  # Instructions or small permitted sample data
├── tests/                 # Planned unit and integration tests
├── outputs/               # Generated results; keep large files out of Git
└── docs/                  # Architecture, evaluation, and design notes
```

## Skills This Project Can Demonstrate

Once the corresponding work is implemented and documented, this project can provide evidence of:

- Python programming and modular code organisation
- Video processing with OpenCV
- Computer vision and object-detection concepts
- Data handling and event-log analysis with Pandas
- Dashboard development and data visualisation
- Testing, debugging, and error handling
- Git/GitHub version control and technical documentation
- Responsible handling of video data and model limitations

## Responsible Use, Privacy, and Limitations

- Use only video that you own or have permission to process.
- Do not upload private or identifiable footage to a public repository.
- Avoid face recognition or identity tracking; this project focuses on object/event review.
- Do not use automated detections as the sole basis for accusations, employment decisions, or other consequential actions.
- Detection errors can occur due to lighting, camera angle, occlusion, crowding, and model bias. Keep a human reviewer in the loop.
- Follow applicable laws, consent requirements, and dataset/model licences.

## Current Status

**Stage:** Project overview and repository setup.

The implementation, model selection, dataset, tests, screenshots, and measured evaluation results are not yet documented in this repository. Update this section as each component is completed. Do not describe planned capabilities as completed work on a resume or in an interview.

## Development Roadmap

- [ ] Select a suitable model and permitted test videos.
- [ ] Implement recorded-video loading and frame processing.
- [ ] Add object detection and annotated-frame output.
- [ ] Save timestamped detection events.
- [ ] Build a basic dashboard with event summaries and filters.
- [ ] Add one focused extension, such as restricted-zone alerts or object counting.
- [ ] Add tests, setup instructions, screenshots, and a short demo.
- [ ] Measure performance and document failure cases.

## Resume Description (Use After Implementation)

**Intelligent Video Surveillance System | Python, OpenCV, Computer Vision**

Developed a video-analytics application to process video frames, detect selected objects, and present timestamped events for human review. Implemented features, tools, and evaluation metrics should be added to this description only after they are completed and verified.

## Author

Maintained as a learning portfolio project in Python and computer vision.
