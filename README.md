# 🤟 Real-Time Sign Language Translator

A real-time American Sign Language (ASL) detection system built with **Python**, **MediaPipe**, **OpenCV**, and **Flask**. It captures hand gestures through your webcam, recognizes sign language letters, and displays them in a modern web interface with **Text-to-Speech** voice feedback.

> **Mini Project | 6th Semester**

---

## ✨ Features

- 🎥 **Live Webcam Feed** — Streams directly to the browser with MediaPipe hand landmark tracking
- 🤚 **Real-Time Gesture Detection** — Detects ASL letters using hand landmark analysis
- 🔊 **Text-to-Speech (TTS)** — Speaks each captured letter automatically; click "🔊 Speak Word" to read the full word
- ✍️ **Captured Text Builder** — Hold a gesture for 2 seconds to append it to the captured text
- 🎨 **Premium 3D UI** — Glassmorphism, animated background orbs, floating particles, 3D letter display, and more
- 📱 **Responsive Design** — Works on all screen sizes

---

## 📖 Supported Signs (10 Letters)

| Sign | Letter | Sign | Letter |
|------|--------|------|--------|
| ✊   | A      | 🤙   | Y      |
| 🖐   | B      | ✌️   | U      |
| ☝️   | D      | 🤟   | H      |
| 👆   | L      | 🤘   | I      |
| 🤏   | T      | 🖖   | W      |

---

## 🗂️ Project Structure

```
HandGestureRecognation/
│
├── app.py              # Flask web server (routes, video stream, API)
├── camera.py           # VideoCamera class (MediaPipe + OpenCV logic)
├── sign_detector.py    # Original standalone OpenCV script
├── requirements.txt    # Python dependencies
├── README.md           # This file
│
├── templates/
│   └── index.html      # Frontend web UI (HTML + JavaScript)
│
└── static/
    └── style.css       # Premium 3D CSS styling
```

---

## ⚙️ Prerequisites

- **Python 3.10 or higher**
- A working **webcam**
- Internet connection (for first-time package install only)

---

## 🚀 Installation & Setup

**Step 1:** Navigate to the project folder in your terminal:
```bash
cd /path/to/HandGestureRecognation
```

**Step 2:** Install all required dependencies:
```bash
pip3 install -r requirements.txt
```

---

## ▶️ How to Start the Application

Run the following command in your terminal:
```bash
python3 app.py
```

You will see output like this:
```
 * Running on http://127.0.0.1:8080
 * Running on http://192.168.x.x:8080
```

Open your browser and go to:
👉 **http://localhost:8080**

---

## 🖥️ How to Use

1. **Allow webcam access** — The browser will use your webcam via the Flask video stream.
2. **Show a hand gesture** — Hold one of the supported ASL signs in front of your camera.
3. **Wait 2 seconds** — A progress bar fills up. When full, the letter is captured and spoken aloud.
4. **Build words** — Keep signing letters to build a complete word or sentence.
5. **Speak the full word** — Click the **🔊 Speak Word** button to hear the entire captured text.
6. **Clear text** — Click the **Clear** button to reset and start over.

---

## 🛑 How to Stop the Application

In the terminal where you ran `python3 app.py`, press:

> **`Control + C`**

This will safely shut down the server and release your webcam.

> ⚠️ **Do NOT press `Control + Z`!** This only *suspends* the process in the background, leaving port 8080 occupied.

---

## 🔧 Troubleshooting

### "Port 8080 is already in use"
This happens if the previous server was suspended (`Control + Z`) instead of stopped. Run this command to kill it:
```bash
kill -9 $(lsof -t -i:8080)
```
Then run `python3 app.py` again.

### "ModuleNotFoundError"
Make sure you installed all dependencies:
```bash
pip3 install -r requirements.txt
```

### No webcam feed / Black screen
- Close any other application that might be using your webcam (e.g., FaceTime, Zoom).
- Make sure your webcam is properly connected.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core backend language |
| Flask | Web server & REST API |
| MediaPipe 0.10.14 | Hand landmark detection |
| OpenCV | Webcam capture & frame processing |
| Web Speech API (JS) | Text-to-Speech in the browser |
| HTML / CSS / JavaScript | Frontend UI |

---

## 👨‍💻 Author

Developed as a **6th Semester Mini Project** on Real-Time Sign Language Recognition.
