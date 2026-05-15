# 📡 Sentinel Phase 5: Active Network Reconnaissance

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-lightgrey.svg)](https://flask.palletsprojects.com/)
[![Networking](https://img.shields.io/badge/Security-Network_Recon-orange.svg)]()

## 🌌 The Sentinel Series (Phase 5)
This project is the **fifth module** of the **Sentinel Cyber AI** architecture. Moving from passive analysis to active network interrogation, this microservice acts as an automated Penetration Testing tool.

1. ✅ Password Strength & Security Logic 
2. ✅ Suspicious URL Detector (Machine Learning)
3. ✅ Phishing Email Analyzer (NLP/Zero-Shot)
4. ✅ Forensic Hash Identifier & Cracking Engine
5. 👉 **Active Port Scanner & Recon Engine** (Current)

---

## 📝 Project Overview
A custom-built, multi-threaded Port Scanner. Instead of relying on pre-built external tools like Nmap, this engine is built natively using Python's low-level `socket` library to actively probe network boundaries, identify exposed services, and calculate critical vulnerabilities.

### 🛡️ Core Features
* **Raw Socket Networking:** Actively connects to IPv4 addresses using low-level TCP handshakes.
* **Asynchronous Multi-threading:** Utilizes `ThreadPoolExecutor` to scan multiple ports simultaneously, reducing scan times from minutes to seconds.
* **Service Fingerprinting:** Maps open raw ports (e.g., 3389, 21, 22) to their corresponding enterprise services (RDP, FTP, SSH).
* **Automated Risk Assessment:** Flags high-risk vulnerabilities (like exposed Telnet or RDP) automatically.
* **REST API Encapsulation:** Wrapped in a Flask endpoint on Port 5003 for distributed architecture integration.

---

## 🚀 Getting Started

### Installation
```bash
git clone [https://github.com/YOUR_USERNAME/sentinel-port-scanner.git](https://github.com/YOUR_USERNAME/sentinel-port-scanner.git)
cd sentinel-port-scanner
pip install Flask