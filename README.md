# 🌿 SafePlant AI

**AI-Powered Industrial Safety Monitoring System**

SafePlant AI is an intelligent workplace safety monitoring system that uses **YOLOv8** and **Computer Vision** to detect Personal Protective Equipment (PPE) compliance and monitor hazardous conditions in industrial environments. The system analyzes CCTV footage in real time, calculates a safety risk score, and displays live insights through an interactive Streamlit dashboard.

---

## 🚀 Features

- 👷 Detects workers in real time
- 🪖 Detects missing safety helmets
- 🦺 Detects missing safety vests
- 😷 Detects missing face masks
- 🚜 Detects machinery and vehicles
- 📊 Calculates real-time safety risk score
- 🚨 Generates safety alerts
- 📈 Live dashboard with metrics and charts

---

## 🛠️ Tech Stack

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Streamlit
- Pandas
- NumPy
- Plotly

---

## 📂 Project Structure

```
safeplant-ai/
│
├── backend/
│   ├── detector.py
│   └── risk_engine.py
│
├── models/
│   └── ppe.pt
│
├── videos/
│   └── cctv.mp4
│
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/viraltech21/safeplant-ai.git
cd safeplant-ai
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

### Step 1: Run the Detector

```bash
python backend/detector.py
```

### Step 2: Launch the Dashboard

```bash
streamlit run streamlit_app.py
```

---

## 📊 Output

The system provides:

- PPE Detection
- Worker Count
- Vehicle & Machinery Detection
- Risk Score
- Safety Status
- Live Dashboard
- Processed Video Output

---

## 🧠 AI Model

The project uses a custom-trained **YOLOv8** model for PPE detection capable of identifying:

- Person
- Helmet
- Safety Vest
- Face Mask
- Machinery
- Vehicle

---

## 📸 Demo

The system processes CCTV footage and produces:

- Processed output video
- Live statistics
- Interactive dashboard
- Safety recommendations

---

## 📌 Future Scope

- Live CCTV camera integration
- Email/SMS safety alerts
- Cloud deployment
- Multi-camera monitoring
- PPE compliance analytics
- Incident reporting dashboard

---

## 👨‍💻 Team

**Team Name:** Harshit 

**Project:** SafePlant AI

---
## ⚠️ Note
The trained YOLOv8 PPE detection model (`ppe.pt`) is hosted on Google Drive because it exceeds GitHub's file size limit.

**Download the model here:**

🔗 **Google Drive:** https://drive.google.com/drive/folders/1vsvZTFN5tN4cJCMbxd12edt4JVQjNBv6?usp=drive_link

After downloading, place the model file in the following directory:

```
models/ppe.pt
```
## 📄 License

This project is developed for educational and hackathon purposes.
