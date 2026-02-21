# 🕸️ TifaSpider-X
**A Smart, High-Performance Asynchronous Web Directory Fuzzer.**

**TifaSpider-X** is an advanced reconnaissance tool developed for penetration testers and security researchers. It focuses on speed, accuracy, and automated data intelligence to uncover hidden paths and sensitive information.

---

## ✨ Key Features
* **⚡ Lightning Fast (Async IO):** Leverages `aiohttp` for high-concurrency requests, making it significantly faster than traditional threading tools.
* **🧠 Smart Wildcard Detection:** Implements MD5 fingerprinting to identify and filter out "Soft-404" or wildcard pages, ensuring zero false positives.
* **🔍 Automated Intelligence:** Automatically scans and extracts sensitive data such as:
    * API Keys & Tokens
    * Emails
    * IP Addresses
    * Configuration Secrets
* **🌀 Recursive Scanning:** Intelligent directory discovery that automatically dives into newly found folders.
* **📊 Professional Output:** Generates organized `results.json` reports for easy analysis.
* **🎨 Hacker-Style Interface:** Interactive CLI with a custom red spider banner and real-time progress bars.

---

## 🚀 Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/tifa400/Spider-X.git](https://github.com/tifa400/Spider-X.git)