# -*- coding: utf-8 -*-
"""
Module sinh dữ liệu cảm biến và hiển thị giá trị.
Định nghĩa lớp SensorValues thực hiện tạo các đối tượng QLabel hiển thị động,
giả lập dữ liệu môi trường thay đổi ngẫu nhiên theo thời gian thực và định dạng hiển thị.
"""

import random
from PyQt5.QtWidgets import QLabel

class SensorValues:
    """
    Quản lý việc tạo nhãn số liệu cảm biến động và giả lập thay đổi số liệu môi trường ngẫu nhiên.
    """
    
    def __init__(self, ui):
        """
        Khởi tạo đối tượng SensorValues, sinh nhãn hiển thị và thiết lập giá trị ban đầu.
        
        Tham số:
            ui: Đối tượng giao diện chính chứa centralwidget.
        """
        self.ui = ui
        
        # Tạo 3 nhãn mới hiển thị con số giá trị đo (đặt bên cạnh chữ tiêu đề tĩnh đã căn chỉnh)
        
        # - Nhãn hiển thị độ ẩm (%)
        self.val_humi = QLabel(self.ui.centralwidget)
        self.val_humi.setGeometry(168, 430, 90, 31) # x=168 ngay bên cạnh nhãn "Độ ẩm:"
        self.val_humi.setStyleSheet("font: bold 14pt 'Segoe UI'; color: rgb(125, 161, 188);")
 
        # - Nhãn hiển thị cường độ ánh sáng (lux)
        self.val_light = QLabel(self.ui.centralwidget)
        self.val_light.setGeometry(490, 430, 90, 31) # x=490 cạnh nhãn "Ánh sáng:"
        self.val_light.setStyleSheet("font: bold 14pt 'Segoe UI'; color: rgb(173, 131, 46);")
 
        # - Nhãn hiển thị nhiệt độ (°C)
        self.val_temp = QLabel(self.ui.centralwidget)
        self.val_temp.setGeometry(810, 430, 90, 31) # x=810 cạnh nhãn "Nhiệt độ:"
        self.val_temp.setStyleSheet("font: bold 14pt 'Segoe UI'; color: rgb(139, 39, 46);")
 
        # Thiết lập các giá trị đo đạc ban đầu mặc định
        self.current_temp = 28.5   # Nhiệt độ ban đầu
        self.current_humi = 65.0   # Độ ẩm ban đầu
        self.current_light = 350   # Ánh sáng ban đầu
        
    def generate_new_values(self):
        """
        Tạo ra các dao động ngẫu nhiên hợp lý cho nhiệt độ, độ ẩm và ánh sáng.
        Hàm cũng định dạng chuỗi hiển thị lên các QLabel tương ứng.
        
        Trả về:
            tuple: Bộ 3 giá trị (nhiệt độ, độ ẩm, ánh sáng) mới sinh ra.
        """
        # Tạo bước thay đổi ngẫu nhiên nhỏ (delta)
        delta_t = random.uniform(-0.5, 0.5)  # Nhiệt độ thay đổi trong khoảng [-0.5, 0.5] °C
        delta_h = random.uniform(-1.5, 1.5)  # Độ ẩm thay đổi trong khoảng [-1.5, 1.5] %
        delta_l = random.randint(-15, 15)    # Ánh sáng thay đổi trong khoảng [-15, 15] lux
 
        # Cộng dồn delta và giới hạn khoảng giá trị thực tế (min - max) để tránh số liệu vô lý
        # - Nhiệt độ giới hạn từ 15.0°C đến 45.0°C
        self.current_temp = max(15.0, min(45.0, self.current_temp + delta_t))
        # - Độ ẩm giới hạn từ 20.0% đến 95.0%
        self.current_humi = max(20.0, min(95.0, self.current_humi + delta_h))
        # - Ánh sáng giới hạn từ 50 lux đến 1000 lux
        self.current_light = max(50, min(1000, self.current_light + delta_l))
 
        # Định dạng văn bản và hiển thị số liệu mới lên nhãn
        self.val_temp.setText(f"{self.current_temp:.1f} °C")  # Hiển thị 1 chữ số thập phân
        self.val_humi.setText(f"{self.current_humi:.1f} %")   # Hiển thị 1 chữ số thập phân
        self.val_light.setText(f"{self.current_light} lux")   # Hiển thị số nguyên
        
        return self.current_temp, self.current_humi, self.current_light

