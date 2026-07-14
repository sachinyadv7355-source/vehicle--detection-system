import sys
import os
import cv2
from ultralytics import YOLO
from PyQt6.QtCore import QThread, pyqtSignal, Qt
from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFileDialog

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller compilation """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class DetectionThread(QThread):
    change_pixmap_signal = pyqtSignal(QImage)
    count_signal = pyqtSignal(int)

    def __init__(self):
        super().__init__()
        self._run_flag = True
        self.video_source = 0  
        
        # --- YOUR MODEL LOADED HERE ---
        # Using resource_path guarantees PyInstaller can find it later
        model_path = resource_path("yolov8n.pt")
        self.model = YOLO(model_path) 

    def run(self):
        # Handle Windows webcam initialization flag safely if it's the webcam
        if self.video_source == 0:
            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        else:
            cap = cv2.VideoCapture(self.video_source)
        
        while self._run_flag:
            success, frame = cap.read()
            if not success:
                break
            
            # --- YOUR YOLO DETECTION LOGIC ---
            results = self.model(frame)
            annotated_frame = results[0].plot()
            
            # Count the number of boxes/vehicles detected in this frame
            vehicle_count = len(results[0].boxes)
            
            # --- CONVERT TO UI FRIENDLY FORMAT ---
            rgb_image = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb_image.shape
            bytes_per_line = ch * w
            
            qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
            scaled_image = qt_image.scaled(640, 480, Qt.AspectRatioMode.KeepAspectRatio)
            
            # Send the frame and count to the UI
            self.change_pixmap_signal.emit(scaled_image)
            self.count_signal.emit(vehicle_count)
            
        cap.release()

    def stop(self):
        self._run_flag = False
        self.wait()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vehicle Detection System")
        self.setGeometry(100, 100, 800, 600)
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        
        # Screen area
        self.video_label = QLabel(self)
        self.video_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video_label.setText("Load a video file or start camera to begin detection.")
        self.video_label.setStyleSheet("background-color: #1e1e1e; border: 2px solid #333; border-radius: 5px; color: #888;")
        self.video_label.setFixedSize(640, 480)
        self.main_layout.addWidget(self.video_label, alignment=Qt.AlignmentFlag.AlignCenter)
        
        # Counters dashboard
        self.info_layout = QHBoxLayout()
        self.count_label = QLabel("Vehicles Detected: 0", self)
        self.count_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        self.info_layout.addWidget(self.count_label)
        self.main_layout.addLayout(self.info_layout)
        
        # App Controls
        self.button_layout = QHBoxLayout()
        
        self.btn_file = QPushButton("Load Video File", self)
        self.btn_file.clicked.connect(self.load_video_file)
        self.button_layout.addWidget(self.btn_file)
        
        self.btn_webcam = QPushButton("Use Webcam", self)
        self.btn_webcam.clicked.connect(self.start_webcam)
        self.button_layout.addWidget(self.btn_webcam)
        
        self.btn_stop = QPushButton("Stop App", self)
        self.btn_stop.clicked.connect(self.closeEvent)
        self.btn_stop.setStyleSheet("background-color: #cc0000; color: white;")
        self.button_layout.addWidget(self.btn_stop)
        
        self.main_layout.addLayout(self.button_layout)
        
        self.setStyleSheet("""
            QMainWindow { background-color: #2b2b2b; }
            QPushButton { background-color: #3b3b3b; color: white; border: 1px solid #555; padding: 8px; border-radius: 4px; font-size: 14px; }
            QPushButton:hover { background-color: #4b4b4b; }
        """)
        
        self.thread = None

    def start_detection(self, source):
        if self.thread and self.thread.isRunning():
            self.thread.stop()
            
        self.thread = DetectionThread()
        self.thread.video_source = source
        self.thread.change_pixmap_signal.connect(self.update_image)
        self.thread.count_signal.connect(self.update_count)
        self.thread.start()

    def load_video_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Open Video File", "", "Video Files (*.mp4 *.avi *.mkv *.mov)")
        if file_path:
            self.start_detection(file_path)

    def start_webcam(self):
        self.start_detection(0)

    def update_image(self, cv_img):
        self.video_label.setPixmap(QPixmap.fromImage(cv_img))

    def update_count(self, count):
        self.count_label.setText(f"Vehicles Detected: {count}")

    def closeEvent(self, event):
        if self.thread and self.thread.isRunning():
            self.thread.stop()
        sys.exit(0)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())