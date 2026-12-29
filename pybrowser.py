import sys
import os
from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QIcon  # <-- إضافة استيراد الأيقونة
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QToolBar, QLineEdit, 
    QPushButton, QTabWidget
)
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineSettings

# دالة لضمان قراءة مسار الأيقونة بشكل صحيح بعد التحويل إلى EXE
def resource_path(relative_path):
    meipass = getattr(sys, '_MEIPASS', None)
    if meipass:
        return os.path.join(meipass, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

class PyBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyBrowser - Secure Python Web Browser")
        self.setWindowIcon(QIcon(resource_path("pybrowser.ico")))  # <-- تعيين أيقونة النافذة
        self.setGeometry(100, 100, 1200, 800)
        
        # ... (باقي الكود كما هو بدون تغيير) ...


        # Python Brand Identity Styling (Blue #306998 & Yellow #FFD43B)
        self.setStyleSheet("""
            QMainWindow { background-color: #1e293b; }
            QToolBar { 
                background-color: #306998; 
                spacing: 8px; 
                padding: 6px; 
                border-bottom: 3px solid #FFD43B; 
            }
            QLineEdit { 
                background-color: #0f172a; 
                color: #f8fafc; 
                border: 2px solid #FFD43B; 
                border-radius: 14px; 
                padding: 6px 14px; 
                font-size: 14px; 
            }
            QPushButton { 
                background-color: #FFD43B; 
                color: #1e293b; 
                font-weight: bold; 
                border-radius: 8px; 
                padding: 6px 12px; 
            }
            QPushButton:hover { background-color: #ffe066; }
            QTabBar::tab {
                background: #1e293b;
                color: #cbd5e1;
                padding: 8px 16px;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
            }
            QTabBar::tab:selected {
                background: #306998;
                color: #FFD43B;
                font-weight: bold;
            }
        """)

        # Tab System
        self.tabs = QTabWidget()
        self.tabs.setDocumentMode(True)
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_current_tab)
        self.tabs.currentChanged.connect(self.current_tab_changed)
        self.setCentralWidget(self.tabs)

        # Navigation Toolbar
        navbar = QToolBar("Navigation")
        navbar.setMovable(False)
        self.addToolBar(navbar)

        back_btn = QPushButton("◀")
        back_btn.setToolTip("Back")
        back_btn.clicked.connect(lambda: self.go_back())
        navbar.addWidget(back_btn)

        forward_btn = QPushButton("▶")
        forward_btn.setToolTip("Forward")
        forward_btn.clicked.connect(lambda: self.go_forward())
        navbar.addWidget(forward_btn)

        reload_btn = QPushButton("↻")
        reload_btn.setToolTip("Reload")
        reload_btn.clicked.connect(lambda: self.reload_page())
        navbar.addWidget(reload_btn)

        home_btn = QPushButton("Home")
        home_btn.setToolTip("Go to Home Page")
        home_btn.clicked.connect(self.navigate_home)
        navbar.addWidget(home_btn)

        # URL Address Bar
        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Enter URL or search securely...")
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)

        new_tab_btn = QPushButton("+ New Tab")
        new_tab_btn.setToolTip("Open a New Tab")
        new_tab_btn.clicked.connect(lambda: self.add_new_tab())
        navbar.addWidget(new_tab_btn)

        # Open Initial Tab
        self.add_new_tab(QUrl("https://python.org"), "Home")

    def add_new_tab(self, qurl=None, label="New Tab"):
        if qurl is None:
            qurl = QUrl("https://duckduckgo.com")

        browser = QWebEngineView()
        
        # Built-in Security Settings
        settings = browser.settings()
        if settings is not None:
            settings.setAttribute(QWebEngineSettings.WebAttribute.AllowRunningInsecureContent, False)
            settings.setAttribute(QWebEngineSettings.WebAttribute.PluginsEnabled, False)
            settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptCanAccessClipboard, False)

        browser.setUrl(qurl)
        i = self.tabs.addTab(browser, label)
        self.tabs.setCurrentIndex(i)

        browser.urlChanged.connect(lambda qurl, browser=browser: self.update_urlbar(qurl, browser))
        browser.loadFinished.connect(lambda _, i=i, browser=browser: self.update_tab_title(i, browser))

    def update_tab_title(self, i, browser):
        page = browser.page()
        title = page.title() if page is not None else ""
        self.tabs.setTabText(i, title[:18] or "Tab")

    def close_current_tab(self, i):
        if self.tabs.count() > 1:
            self.tabs.removeTab(i)

    def get_current_browser(self):
        browser = self.tabs.currentWidget()
        return browser if isinstance(browser, QWebEngineView) else None

    def current_tab_changed(self, i):
        browser = self.get_current_browser()
        if browser:
            qurl = browser.url()
            self.update_urlbar(qurl, browser)

    def navigate_home(self):
        browser = self.get_current_browser()
        if browser:
            browser.setUrl(QUrl("https://python.org"))

    def go_back(self):
        browser = self.get_current_browser()
        if browser:
            browser.back()

    def go_forward(self):
        browser = self.get_current_browser()
        if browser:
            browser.forward()

    def reload_page(self):
        browser = self.get_current_browser()
        if browser:
            browser.reload()

    def navigate_to_url(self):
        url_text = self.url_bar.text().strip()
        if not url_text:
            return
        if not url_text.startswith(("http://", "https://")):
            if "." in url_text and " " not in url_text:
                url_text = "https://" + url_text
            else:
                url_text = f"https://google.com/?q={url_text}"
        browser = self.get_current_browser()
        if browser:
            browser.setUrl(QUrl(url_text))

    def update_urlbar(self, q, browser=None):
        if browser != self.tabs.currentWidget():
            return
        self.url_bar.setText(q.toString())
        self.url_bar.setCursorPosition(0)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(resource_path("pybrowser.ico")))
    app.setApplicationName("PyBrowser")
    window = PyBrowser()
    window.show()
    sys.exit(app.exec())
