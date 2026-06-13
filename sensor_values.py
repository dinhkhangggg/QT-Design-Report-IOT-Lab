import random
from PyQt5.QtWidgets import QLabel

class SensorValues:
    """Quản lý việc tạo nhãn số liệu và random giả lập số liệu môi trường"""
    
    def __init__(self, ui):
        self.ui = ui
        
        # Tạo 3 nhãn mới để hiển thị con số (nằm kế bên chữ Nhiệt độ, Độ ẩm, Ánh sáng)
        self.val_humi = QLabel(self.ui.centralwidget)
        self.val_humi.setGeometry(168, 430, 90, 31)
        self.val_humi.setStyleSheet("font: bold 14pt 'Segoe UI'; color: rgb(125, 161, 188);")

        self.val_light = QLabel(self.ui.centralwidget)
        self.val_light.setGeometry(490, 430, 90, 31)
        self.val_light.setStyleSheet("font: bold 14pt 'Segoe UI'; color: rgb(173, 131, 46);")

        self.val_temp = QLabel(self.ui.centralwidget)
        self.val_temp.setGeometry(810, 430, 90, 31)
        self.val_temp.setStyleSheet("font: bold 14pt 'Segoe UI'; color: rgb(139, 39, 46);")

        # Khởi tạo giá trị thực tế ban đầu
        self.current_temp = 28.5
        self.current_humi = 65.0
        self.current_light = 350
        
    def generate_new_values(self):
        """Tạo dao động ngẫu nhiên hợp lý"""
        delta_t = random.uniform(-0.5, 0.5)
        delta_h = random.uniform(-1.5, 1.5)
        delta_l = random.randint(-15, 15)

        # Giới hạn min - max thực tế
        self.current_temp = max(15.0, min(45.0, self.current_temp + delta_t))
        self.current_humi = max(20.0, min(95.0, self.current_humi + delta_h))
        self.current_light = max(50, min(1000, self.current_light + delta_l))

        # Hiển thị số liệu mới lên nhãn
        self.val_temp.setText(f"{self.current_temp:.1f} °C")
        self.val_humi.setText(f"{self.current_humi:.1f} %")
        self.val_light.setText(f"{self.current_light} lux")
        
        return self.current_temp, self.current_humi, self.current_light
