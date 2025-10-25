# 🛡️ SafeWrap

![Python](https://img.shields.io/badge/python-3.11+-blue?logo=python)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

**SafeWrap** is a privacy-focused, open-source CLI tool to verify downloaded files using VirusTotal before installing or using them.  

> Only SHA256 hashes are sent to VirusTotal — no files are uploaded, ensuring your privacy.

---

## 🔧 Features

- Scan any file locally by SHA256 hash via VirusTotal API  
- Privacy-first: no file uploads, only hash lookups  
- Simple CLI usage  
- Lightweight and dependency-managed via `uv`

---

## 🚀 Installation & Usage

1. **Clone the repository**

```bash
git clone https://github.com/shell4xsemy/SafeWrap.git
cd SafeWrap
