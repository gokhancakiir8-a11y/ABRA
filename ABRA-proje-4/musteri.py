import sys
import requests
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QFrame)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

class FlightTrackerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Uçuş Logu ve Rota Görüntüleyici")
        self.setGeometry(100, 100, 1000, 700)
        self.initUI()

    def initUI(self):
        # Ana Widget ve Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Sorgulama Alanı
        input_frame = QFrame()
        input_layout = QHBoxLayout(input_frame)
        
        lbl_info = QLabel("Uçuş ID (Takım No):")
        lbl_info.setStyleSheet("font-weight: bold; font-size: 14px;")
        
        self.input_id = QLineEdit()
        self.input_id.setPlaceholderText("Örn: 1, 2, 38...")
        self.input_id.setFixedWidth(150)
        
        btn_query = QPushButton("Sorgula ve Çiz")
        btn_query.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold; padding: 5px;")
        btn_query.clicked.connect(self.query_flight_log)

        input_layout.addWidget(lbl_info)
        input_layout.addWidget(self.input_id)
        input_layout.addWidget(btn_query)
        input_layout.addStretch()

        # Grafik Alanı (Matplotlib)
        self.canvas = MplCanvas(self, width=5, height=4, dpi=100)
        
        # Bilgi Paneli
        info_frame = QFrame()
        info_frame.setStyleSheet("background-color: #f0f0f0; border: 1px solid #ccc; border-radius: 5px;")
        self.info_layout = QVBoxLayout(info_frame)
        
        self.lbl_count = QLabel("Toplam Nokta Sayısı: -")
        self.lbl_start = QLabel("İlk Konum: -")
        self.lbl_end = QLabel("Son Konum: -")
        
        self.info_layout.addWidget(self.lbl_count)
        self.info_layout.addWidget(self.lbl_start)
        self.info_layout.addWidget(self.lbl_end)

        # Layoutları birleştir
        main_layout.addWidget(input_frame)
        main_layout.addWidget(self.canvas)
        main_layout.addWidget(info_frame)

    def query_flight_log(self):
        flight_id = self.input_id.text().strip()
        
        if not flight_id:
            QMessageBox.warning(self, "Uyarı", "Lütfen bir Uçuş ID giriniz!")
            return

        try:
            # Flask sunucusuna istek atma
            url = "http://127.0.0.1:5000/get_flight_data"
            payload = {"flight_id": flight_id}
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                data = response.json()
                self.update_ui(data)
            elif response.status_code == 404:
                self.clear_ui()
                QMessageBox.warning(self, "Bulunamadı", "Bu ID'ye ait uçuş kaydı bulunamadı.")
            else:
                QMessageBox.critical(self, "Hata", f"Sunucu hatası: {response.status_code}")

        except requests.exceptions.ConnectionError:
            QMessageBox.critical(self, "Bağlantı Hatası", "Flask sunucusuna ulaşılamadı.\nserver.py'nin çalıştığından emin olun.")

    def update_ui(self, data):
        #Bilgi Etiketlerini Güncelle
        self.lbl_count.setText(f"Toplam Nokta Sayısı: {data['point_count']}")
        
        start = data['start_point']
        end = data['end_point']
        
        self.lbl_start.setText(f"İlk Konum -> Enlem: {start['enlem']}, Boylam: {start['boylam']}, İrtifa: {start['irtifa']}")
        self.lbl_end.setText(f"Son Konum -> Enlem: {end['enlem']}, Boylam: {end['boylam']}, İrtifa: {end['irtifa']}")

        #3D Grafiği Çiz
        path_data = data['path']
        lats = [p['enlem'] for p in path_data]
        lons = [p['boylam'] for p in path_data]
        alts = [p['irtifa'] for p in path_data]

        self.canvas.plot_3d_trajectory(lons, lats, alts, flight_id=self.input_id.text())

    def clear_ui(self):
        self.lbl_count.setText("Toplam Nokta Sayısı: -")
        self.lbl_start.setText("İlk Konum: -")
        self.lbl_end.setText("Son Konum: -")
        self.canvas.ax.clear()
        self.canvas.draw()

# Matplotlib için Canvas Sınıfı
class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        self.ax = fig.add_subplot(111, projection='3d')
        super(MplCanvas, self).__init__(fig)

    def plot_3d_trajectory(self, xs, ys, zs, flight_id):
        self.ax.clear()
        
        # Rotayı çiz
        self.ax.plot(xs, ys, zs, label=f'Flight ID: {flight_id}', color='blue', linewidth=2)
        
        # Başlangıç ve Bitiş noktaları
        self.ax.scatter(xs[0], ys[0], zs[0], color='green', s=50, label='Başlangıç')
        self.ax.scatter(xs[-1], ys[-1], zs[-1], color='red', s=50, label='Bitiş')

        self.ax.set_xlabel('Boylam (Longitude)')
        self.ax.set_ylabel('Enlem (Latitude)')
        self.ax.set_zlabel('İrtifa (m)')
        self.ax.set_title(f'3D Uçuş Rotası - ID: {flight_id}')
        self.ax.legend()
        self.draw()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = FlightTrackerApp()
    window.show()
    sys.exit(app.exec_())