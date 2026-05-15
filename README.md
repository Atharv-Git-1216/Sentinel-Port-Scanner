# 📡 Sentinel Phase 5: Deep Network Reconnaissance & Port Scanner

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-lightgrey.svg)](https://flask.palletsprojects.com/)
[![Networking](https://img.shields.io/badge/Security-Network_Recon-orange.svg)]()

## 🌌 The Sentinel Series (Phase 5)
This project is the **fifth module** of the **Sentinel Cyber AI** architecture. Moving from passive analysis to active network interrogation, this microservice acts as an automated, high-speed Penetration Testing tool.

1. ✅ Password Strength & Security Logic 
2. ✅ Suspicious URL Detector (Machine Learning)
3. ✅ Phishing Email Analyzer (NLP/Zero-Shot)
4. ✅ Forensic Hash Identifier & Cracking Engine
5. 👉 **Deep Port Scanner & Recon Engine** (Current)

---

## 📝 Project Overview
A custom-built, massively multi-threaded Port Scanner. Instead of relying on pre-built external tools like Nmap, this engine is built natively using Python's low-level `socket` library to actively probe network boundaries, identify exposed services, and calculate critical vulnerabilities across thousands of ports simultaneously.

### 🛡️ Core Features
* **Massive Concurrency:** Utilizes a 50-worker `ThreadPoolExecutor` to perform high-speed asynchronous scanning, capable of hammering thousands of ports in seconds.
* **Dynamic Range Targeting:** Allows users to specify custom scanning parameters (e.g., Well-Known Ports 1-1024, or a Full Scan up to 65535).
* **OS-Level Service Fingerprinting:** Dynamically queries the operating system registry (`socket.getservbyport`) to translate raw port numbers into human-readable services (e.g., EPMAP, MICROSOFT-DS).
* **Automated Risk Assessment:** Flags high-risk vulnerabilities (like exposed SMB, Telnet, or RDP) automatically.
* **REST API Encapsulation:** Wrapped in a Flask endpoint on Port 5003 for distributed architecture integration.

---

## 🚀 Getting Started

### Installation
```bash
git clone [https://github.com/YOUR_USERNAME/sentinel-port-scanner.git](https://github.com/YOUR_USERNAME/sentinel-port-scanner.git)
cd sentinel-port-scanner
pip install Flask