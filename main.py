import sys
import os
import re
import random
from PyQt5.QtCore import QUrl, QTimer
from PyQt5.QtNetwork import QNetworkProxy
from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEnginePage, QWebEngineSettings
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QToolBar, QPushButton

# Enforce software rendering
os.environ["QTWEBENGINE_FORCE_SOFTWARE_RENDERING"] = "1"
os.environ["QTWEBENGINE_DISABLE_GPU"] = "1"

class AdBlockerPage(QWebEnginePage):
    def __init__(self):
        super().__init__()

    def acceptNavigationRequest(self, url, type_):
        ad_patterns = [
        r'ads',
        r'advert',
        r'advertising',
        r'banner',
        r'popup',
        r'overlay',
        r'modal',
        r'sponsored',
        r'promotion',
        r'campaign',
        r'offer',
        r'deal',
        r'discount',
        r'exclusive',
        r'limited-time',
        r'subscribe',
        r'join now',
        r'cheap',
        r'free',
        r'trial',
        r'membership',
        r'click here',
        r'urgent',
        r'get rich',
        r'make money',
        r'dont miss',
        r'call now',
        r'only today',
        r'while supplies last',
        r'track',
        r'analytics',
        r'pixel',
        r'beacon',
        r'targeting',
        r'facebook\.com/ads',
        r'ads-twitter\.com',
        r'securepubads\.g\.doubleclick\.net',
        r'ads\.rubiconproject\.com'
        # Add any other patterns you find useful
    ]
        print(f"Navigating to: {url.toString()}")  # Debug output
        if any(re.search(pattern, url.toString(), re.IGNORECASE) for pattern in ad_patterns):
            print("Blocked:", url.toString())  # Log blocked URLs
            return False  # Block the request
        return True  # Accept the request

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.browser = QWebEngineView()
        
        # Set up SOCKS5 proxy for Tor
        self.setup_proxy()
        
        # Use the custom AdBlockerPage instead of the default page
        self.browser.setPage(AdBlockerPage())
        
        # Set custom User-Agent
        self.browser.page().profile().setHttpUserAgent(
            "Mozilla/5.0 (iPad; CPU OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1"
        )
        
        # Enable JavaScript
        self.browser.settings().setAttribute(QWebEngineSettings.JavascriptEnabled, True)
        
        # Load initial URL
        self.load_initial_url()
        
        self.setCentralWidget(self.browser)
        self.setWindowTitle("Youtube Player 1.0.0")
        self.resize(1024, 768)

        # Create toolbar and buttons
        self.create_toolbar()
        
        self.show()
        self.browser.loadFinished.connect(self.on_load_finished)

    def setup_proxy(self):
        proxy = QNetworkProxy()
        proxy.setType(QNetworkProxy.Socks5Proxy)
        proxy.setHostName("127.0.0.1")
        proxy.setPort(9050)
        QNetworkProxy.setApplicationProxy(proxy)

    def load_initial_url(self):
        url = QUrl("https://m.youtube.com")
        self.browser.setUrl(url)

    def on_load_finished(self, success):
        if not success:
            QMessageBox.warning(self, "Load Error", "Failed to load the webpage. Please check your proxy settings.")
        else:
            # Introduce a delay after load finishes using QTimer
            self.introduce_delay()

    def introduce_delay(self):
        # Set a random delay between 1 to 4 seconds before the next action
        delay = random.uniform(1000, 4000)  # Milliseconds
        QTimer.singleShot(int(delay), lambda: None)  # This effectively does nothing but waits

    def create_toolbar(self):
        # Create a toolbar at the top
        toolbar = QToolBar("Navigation")
        self.addToolBar(toolbar)

        # Back button
        back_btn = QPushButton("←")
        back_btn.clicked.connect(self.go_back)
        toolbar.addWidget(back_btn)

        # Forward button
        forward_btn = QPushButton("→")
        forward_btn.clicked.connect(self.go_forward)
        toolbar.addWidget(forward_btn)

    def go_back(self):
        if self.browser.history().canGoBack():
            self.browser.history().back()

    def go_forward(self):
        if self.browser.history().canGoForward():
            self.browser.history().forward()

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    app.exec_()

if __name__ == "__main__":
    main()
