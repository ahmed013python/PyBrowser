<img width="1254" height="1254" alt="Glossy Blue and Yellow Chrome-Style Emblem" src="https://github.com/user-attachments/assets/6c497760-02f7-4e7d-8b1b-5caa2089a2db" />
## PyBrowser

**PyBrowser** is a fast, lightweight, and privacy-focused open-source web browser built entirely with Python. Designed with the iconic Python color palette (Blue & Yellow), it combines modern Chromium rendering power with built-in security defaults.

---

## ✨ Features

* 🎨 **Python Brand Identity:** Clean, modern dark UI styled with Python's signature blue (`#306998`) and yellow (`#FFD43B`).
* 🔒 **Security-First Defaults:**
  * Blocks mixed insecure content (`HTTP` inside `HTTPS`).
  * Automatically upgrades URLs to `HTTPS`.
  * Disables legacy plugins and restricts unauthorized clipboard access.
  * Integrated **DuckDuckGo** private search engine in the address bar.
* 📑 **Tabbed Browsing:** Smooth multi-tab management with dynamic page titles.
* ⚡ **Modern Web Engine:** Powered by `PyQt6-WebEngine` (Chromium) for full compatibility with modern websites.
* 📦 **Standalone Executable:** Available as a single `.exe` file for Windows—no Python installation required.

---

## 📸 Screenshots

> *Tip: Take a screenshot of PyBrowser, upload it to your repository (e.g., `screenshot.png`), and replace the link below.*

![PyBrowser Preview](screenshot.png)

---

## 🚀 Download & Run (Windows)

You don't need Python installed to use PyBrowser:
1. Go to the [**Releases**](https://github.com) section.
2. Download the latest `PyBrowser.exe`.
3. Double-click to launch and browse securely!

---

## 🛠️ Run from Source

If you want to run or modify the code yourself:

### 1. Clone the repository
```bash
git clone https://github.com
cd PyBrowser
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch PyBrowser
```bash
python pybrowser.py
```

---

## 🏗️ Build `.exe` Yourself

To package the application into a standalone Windows executable using **PyInstaller**:

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "PyBrowser" --icon="pybrowser.ico" --add-data "pybrowser.ico;." pybrowser.py
```
The compiled executable will appear inside the `dist/` folder.

---

<img width="1918" height="1078" alt="Screenshot 2026-12-29 132243" src="https://github.com/user-attachments/assets/3c373b31-0d13-4a1e-8ce3-080503e1e3a2" />
<img width="1918" height="1078" alt="Screenshot 2026-12-29 132218" src="https://github.com/user-attachments/assets/88a52bdc-447c-475f-b56e-130e4e5fa166" />


## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork the repository and submit a Pull Request.

### Roadmap Ideas:
- [ ] Download Manager
- [ ] Bookmarks Bar
- [ ] Incognito / Private Mode
- [ ] Built-in Ad & Tracker Blocker
- [ ] Dev Tools

---

## 📄 License

This project is open-source and available under the **MIT License**.
