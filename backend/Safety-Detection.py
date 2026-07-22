from ultralytics import YOLO
import cv2
import cvzone
import math
import time
from datetime import datetime
from risk_engine import calculate_risk
import json

# -----------------------------
# Configuration
# -----------------------------
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR.parent / "models" / "ppe.pt"
VIDEO_PATH = BASE_DIR.parent / "videos" / "cctv.mp4"

print("Model:", MODEL_PATH)
print("Video:", VIDEO_PATH)

model = YOLO(str(MODEL_PATH))
cap = cv2.VideoCapture(str(VIDEO_PATH))
CONF_THRESHOLD = 0.5

# -----------------------------
# Load Model
# -----------------------------
model = YOLO(MODEL_PATH)

classNames = [
    'Hardhat',
    'Mask',
    'NO-Hardhat',
    'NO-Mask',
    'NO-Safety Vest',
    'Person',
    'Safety Cone',
    'Safety Vest',
    'machinery',
    'vehicle'
]

# -----------------------------
# Open Video
# -----------------------------
cap = cv2.VideoCapture(VIDEO_PATH)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps_video = cap.get(cv2.CAP_PROP_FPS)

if fps_video == 0:
    fps_video = 30

# Save Output Video
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(
    "output.mp4",
    fourcc,
    fps_video,
    (width, height)
)

prev_time = time.time()

# =============================
# MAIN LOOP
# =============================
while True:

    success, img = cap.read()

    if not success:
        print("Video Finished.")
        break

    # --------------------------
    # Counters
    # --------------------------
    workers = 0
    helmet_missing = 0
    vest_missing = 0
    mask_missing = 0
    machinery = 0
    vehicles = 0

    # --------------------------
    # Detection
    # --------------------------
    results = model(img, stream=True)

    for r in results:

        for box in r.boxes:

            conf = float(box.conf[0])

            if conf < CONF_THRESHOLD:
                continue

            cls = int(box.cls[0])
            currentClass = classNames[cls]

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # ----------------------
            # Count Objects
            # ----------------------
            if currentClass == "Person":
                workers += 1

            elif currentClass == "NO-Hardhat":
                helmet_missing += 1

            elif currentClass == "NO-Safety Vest":
                vest_missing += 1

            elif currentClass == "NO-Mask":
                mask_missing += 1

            elif currentClass == "machinery":
                machinery += 1

            elif currentClass == "vehicle":
                vehicles += 1

            # ----------------------
            # Colors
            # ----------------------
            if currentClass in [
                "NO-Hardhat",
                "NO-Safety Vest",
                "NO-Mask"
            ]:
                color = (0, 0, 255)

            elif currentClass in [
                "Hardhat",
                "Safety Vest",
                "Mask"
            ]:
                color = (0, 255, 0)

            else:
                color = (255, 0, 0)

            cv2.rectangle(img, (x1, y1), (x2, y2), color, 2)

            cvzone.putTextRect(
                img,
                f"{currentClass} {conf:.2f}",
                (max(0, x1), max(35, y1)),
                scale=1,
                thickness=1,
                colorB=color,
                colorT=(255,255,255),
                colorR=color
            )

    # --------------------------
    # Risk Engine
    # --------------------------
    risk_score = (
        helmet_missing * 30 +
        vest_missing * 25 +
        mask_missing * 15 +
        machinery * 10 +
        vehicles * 5
    )

    if risk_score < 30:
        status = "LOW"
        riskColor = (0,255,0)

    elif risk_score < 70:
        status = "MEDIUM"
        riskColor = (0,255,255)

    else:
        status = "HIGH"
        riskColor = (0,0,255)

    # --------------------------
    # Dashboard
    # --------------------------
    cv2.rectangle(img,(10,10),(340,250),(40,40,40),-1)

    dashboard = [
        "SAFEPLANT AI",
        f"Workers          : {workers}",
        f"Helmet Missing   : {helmet_missing}",
        f"Vest Missing     : {vest_missing}",
        f"Mask Missing     : {mask_missing}",
        f"Machinery        : {machinery}",
        f"Vehicles         : {vehicles}",
        f"Risk Score       : {risk_score}",
        f"Status           : {status}"
    ]

    y = 35

    for text in dashboard:

        color = (255,255,255)

        if "Status" in text:
            color = riskColor

        cv2.putText(
            img,
            text,
            (20,y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

        y += 25

    # --------------------------
    # ALERTS
    # --------------------------
    if risk_score >= 70:

        cv2.putText(
            img,
            "CRITICAL RISK",
            (420,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,0,255),
            3
        )

    elif risk_score >= 30:

        cv2.putText(
            img,
            "WARNING",
            (420,40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,255),
            3
        )

    # --------------------------
    # FPS
    # --------------------------
    current_time = time.time()

    fps = 1/(current_time-prev_time)

    prev_time = current_time

    cv2.putText(
        img,
        f"FPS: {int(fps)}",
        (20,height-20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255,255,255),
        2
    )

    # --------------------------
    # Timestamp
    # --------------------------
    timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    cv2.putText(
        img,
        timestamp,
        (width-280,height-20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255,255,255),
        2
    )
    # --------------------------
    # Save Stats
    # --------------------------
    stats = {
        "workers": workers,
        "helmet_missing": helmet_missing,
        "vest_missing": vest_missing,
        "mask_missing": mask_missing,
        "machinery": machinery,
        "vehicles": vehicles,
        "risk_score": risk_score,
        "status": status
    }

    STATS_PATH = BASE_DIR.parent / "stats.json"

    with open(STATS_PATH, "w") as f:
     json.dump(stats, f)

    # --------------------------
    # Save + Display
    # --------------------------
    out.write(img)

    cv2.imshow("SAFEPLANT AI", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# -----------------------------
# Cleanup
# -----------------------------
cap.release()
out.release()
cv2.destroyAllWindows()