# 📊 Packetlytics: Intelligent Network Threat Detector & Packet Analyzer

### 🚀 Overview
Packetlytics is a hybrid cybersecurity tool that captures live network packets, extracts features, and detects malicious behavior using ML-based models. It's designed for real-time anomaly detection and visualization.

---

### ⚙️ Features
- Live packet capture using Scapy or PyShark  
- ML-based intrusion detection (trained on Kaggle dataset)  
- Streamlit-powered visualization dashboard  
- Real-time alerts and logging  

---

### 🗂️ Project Structure
```
Packetlytics/
├── main.py
├── packet_capture.py
├── feature_extractor.py
├── threat_model.py
├── dashboard/
│   └── app_working.py
├── data/
├── models/
├── utils/
│   └── __init__.py
├── requirements.txt
└── README.md
```

---

### 📦 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/Packetlytics.git
   cd Packetlytics
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the dashboard:**
   ```bash
   ./START_HERE.sh
   ```

---

### 🚀 Quick Start

Simply run:
```bash
./START_HERE.sh
```

This will:
- Start the live data simulator (no sudo needed!)
- Launch the interactive dashboard at http://localhost:8501
- Begin generating realistic network traffic data

---

### 📊 Dashboard Features

The dashboard includes **5 comprehensive tabs**:

1. **📊 Overview** - Real-time threat detection with alerts
2. **📡 Live Packets** - Live network packet stream
3. **🎯 ML Analysis** - Machine learning predictions and confidence scores
4. **🚨 Threat Intel** - Detailed threat intelligence and timeline
5. **📈 Advanced Stats** - Comprehensive statistics with 10+ charts

---

### 🛠️ Technologies Used

- **Python 3.x** - Core programming language
- **Streamlit** - Interactive dashboard framework
- **Scikit-learn** - Machine learning models
- **Pandas** - Data processing
- **Plotly** - Interactive visualizations
- **Scapy/PyShark** - Packet capture (optional)

---

### 📝 Documentation

- `FINAL_WORKING_GUIDE.md` - Complete usage guide
- `DASHBOARD_ENHANCEMENTS.md` - Latest features and enhancements
- `PROJECT_STRUCTURE.md` - Clean project organization

---

### 🎯 Key Features

✅ **No sudo required** - Uses simulated data generator  
✅ **Real-time updates** - Auto-refresh every 2 seconds  
✅ **Threat detection** - AI-powered anomaly detection  
✅ **Live alerts** - Instant threat notifications  
✅ **10+ visualizations** - Comprehensive charts and graphs  
✅ **Easy to use** - One command to start everything  

---

### 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

---

### 📄 License

This project is licensed under the MIT License.

---

### 👨‍💻 Author

Created with ❤️ for network security professionals and enthusiasts.

---

**🚀 Get Started: `./START_HERE.sh`**
