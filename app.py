import io
import time
from collections import Counter
from pathlib import Path

import cv2
import pandas as pd
import streamlit as st
from ultralytics import YOLO

st.set_page_config(page_title="Intelligent Video Surveillance", page_icon="🎥", layout="wide")

MODEL_NAME = "yolov8n.pt"
VIDEO_TYPES = ["mp4", "avi", "mov", "mkv", "mpeg", "mpg"]
DEFAULT_CLASSES = ["person", "bicycle", "car", "motorcycle", "bus", "truck"]

@st.cache_resource(show_spinner="Loading YOLOv8 model (first run may take a moment)...")
def load_model():
    return YOLO(MODEL_NAME)

@st.cache_resource
def load_face_detector():
    cascade_path = str(Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml")
    detector = cv2.CascadeClassifier(cascade_path)
    if detector.empty():
        raise RuntimeError("OpenCV face detector could not be loaded.")
    return detector

def process_video(video_bytes, confidence, selected_classes, max_frames, zone_enabled, face_enabled):
    temp_path = Path("uploaded_video.mp4")
    temp_path.write_bytes(video_bytes)
    cap = cv2.VideoCapture(str(temp_path))
    if not cap.isOpened():
        cap.release()
        temp_path.unlink(missing_ok=True)
        raise ValueError("Could not open this video. Try an MP4, AVI, or MOV file.")

    model = load_model()
    face_detector = load_face_detector() if face_enabled else None
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    frame_step = max(1, total_frames // max_frames) if total_frames else 1
    rows, preview_frames = [], []
    frame_index, processed = 0, 0
    progress = st.progress(0, text="Analysing video...")
    status = st.empty()
    start = time.time()
    try:
        while cap.isOpened() and processed < max_frames:
            ok, frame = cap.read()
            if not ok:
                break
            current = frame_index
            frame_index += 1
            if current % frame_step:
                continue
            result = model.predict(frame, conf=confidence, verbose=False)[0]
            names = result.names
            annotated = frame.copy()
            height, width = frame.shape[:2]
            zone_x1, zone_y1, zone_x2, zone_y2 = int(width*.25), int(height*.25), int(width*.75), int(height*.85)
            if zone_enabled:
                cv2.rectangle(annotated, (zone_x1, zone_y1), (zone_x2, zone_y2), (255, 180, 0), 2)
                cv2.putText(annotated, "REVIEW ZONE", (zone_x1, max(20, zone_y1-8)), cv2.FONT_HERSHEY_SIMPLEX, .6, (255,180,0), 2)
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    cls_id = int(box.cls[0].item())
                    label = str(names.get(cls_id, cls_id))
                    score = float(box.conf[0].item())
                    if selected_classes and label not in selected_classes:
                        continue
                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    in_zone = x1 < zone_x2 and x2 > zone_x1 and y1 < zone_y2 and y2 > zone_y1
                    color = (0, 200, 0) if not (zone_enabled and in_zone) else (0, 80, 255)
                    cv2.rectangle(annotated, (x1,y1), (x2,y2), color, 2)
                    cv2.putText(annotated, f"{label} {score:.2f}", (x1, max(20,y1-7)), cv2.FONT_HERSHEY_SIMPLEX, .55, color, 2)
                    rows.append({
                        "timestamp_seconds": round(current / fps, 2),
                        "frame": current,
                        "object": label,
                        "confidence": round(score, 4),
                        "inside_review_zone": bool(zone_enabled and in_zone),
                    })

            if face_detector is not None:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_detector.detectMultiScale(
                    gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
                )
                for (fx, fy, fw, fh) in faces:
                    face_x2, face_y2 = fx + fw, fy + fh
                    in_zone = fx < zone_x2 and face_x2 > zone_x1 and fy < zone_y2 and face_y2 > zone_y1
                    color = (255, 0, 180) if not (zone_enabled and in_zone) else (0, 80, 255)
                    cv2.rectangle(annotated, (fx, fy), (face_x2, face_y2), color, 2)
                    cv2.putText(annotated, "Face detected", (fx, max(20, fy - 7)),
                                cv2.FONT_HERSHEY_SIMPLEX, .55, color, 2)
                    rows.append({
                        "timestamp_seconds": round(current / fps, 2),
                        "frame": current,
                        "object": "face",
                        "confidence": None,
                        "inside_review_zone": bool(zone_enabled and in_zone),
                    })

            if processed < 4:
                preview_frames.append(cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB))
            processed += 1
            if total_frames:
                progress.progress(min(1.0, current / total_frames), text=f"Analysing frame {current} of {total_frames}")
            status.caption(f"Processed {processed} sampled frames")
    finally:
        cap.release()
        temp_path.unlink(missing_ok=True)
        progress.empty()
    return pd.DataFrame(rows), preview_frames, processed, time.time() - start

st.title("🎥 Intelligent Video Surveillance System")
st.caption("Computer-vision video analysis with event logs and human review.")

with st.sidebar:
    st.header("Analysis Settings")
    confidence = st.slider("Detection confidence", 0.10, 0.90, 0.35, 0.05)
    selected_classes = st.multiselect("Objects to detect", DEFAULT_CLASSES, default=["person", "car", "motorcycle", "bus", "truck"])
    max_frames = st.slider("Maximum sampled frames", 50, 600, 200, 50)
    zone_enabled = st.checkbox("Flag detections in central review zone", value=False)
    face_enabled = st.checkbox("Detect faces (non-identifying)", value=True)
    st.caption("The central zone is a simple rectangular region, not a security boundary.")

uploaded = st.file_uploader("Upload a video", type=VIDEO_TYPES, help="Use a video you own or have permission to analyse.")
if uploaded:
    st.video(uploaded)
    if st.button("Analyse video", type="primary", use_container_width=True):
        try:
            with st.spinner("Processing video. The first run downloads the lightweight YOLOv8 model..."):
                events, previews, sampled, elapsed = process_video(uploaded.getvalue(), confidence, selected_classes, max_frames, zone_enabled, face_enabled)
            st.session_state["events"] = events
            st.session_state["previews"] = previews
            st.session_state["sampled"] = sampled
            st.session_state["elapsed"] = elapsed
            st.session_state["video_name"] = uploaded.name
        except Exception as exc:
            st.error(f"Analysis could not be completed: {exc}")
            st.caption("Check that the video is valid and try again. On first deployment, allow time for the model to download.")

if "events" in st.session_state:
    events = st.session_state["events"]
    st.divider()
    st.subheader("Analysis Summary")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Detections", len(events))
    c2.metric("Unique classes", events["object"].nunique() if not events.empty else 0)
    c3.metric("Frames sampled", st.session_state["sampled"])
    c4.metric("Processing time", f'{st.session_state["elapsed"]:.1f}s')
    face_count = int((events["object"] == "face").sum()) if not events.empty else 0
    st.metric("Face detections (not identities)", face_count)
    left,right = st.columns(2)
    with left:
        st.markdown("**Detections by object class**")
        if not events.empty:
            counts = events["object"].value_counts().rename_axis("Object").reset_index(name="Count")
            st.bar_chart(counts, x="Object", y="Count")
        else:
            st.write("No selected objects detected at the chosen confidence.")
    with right:
        st.markdown("**Detection confidence distribution**")
        if not events.empty:
            confidence_values = events["confidence"].dropna()
            if not confidence_values.empty:
                st.bar_chart(confidence_values.round(1).value_counts().sort_index())
            else:
                st.write("No YOLO confidence values available.")
        else:
            st.write("No confidence values to display.")
    if not events.empty and "inside_review_zone" in events:
        st.metric("Detections in review zone", int(events["inside_review_zone"].sum()))
    st.subheader("Annotated frame samples")
    if st.session_state["previews"]:
        cols = st.columns(min(2, len(st.session_state["previews"])))
        for i, frame in enumerate(st.session_state["previews"]):
            cols[i % len(cols)].image(frame, caption=f"Sample {i+1}", use_container_width=True)
    st.subheader("Event log")
    st.dataframe(events, use_container_width=True, hide_index=True)
    csv = events.to_csv(index=False).encode("utf-8")
    st.download_button("Download event log (CSV)", csv, file_name="surveillance_events.csv", mime="text/csv")
    st.caption(f"Source video: {st.session_state['video_name']}")

st.divider()
st.caption("Portfolio project | Python · OpenCV · YOLOv8 · Streamlit · Pandas")
