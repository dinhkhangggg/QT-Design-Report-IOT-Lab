# -*- coding: utf-8 -*-
"""
Module quản lý và gán nhãn biểu tượng cảm biến.
Thực hiện cấu hình hình ảnh và vị trí hình học của các nhãn tĩnh (icon cảm biến
và chữ tiêu đề cảm biến) để đảm bảo hiển thị thẳng cột, cân đối với biểu đồ bên dưới.
"""

from PyQt5.QtGui import QPixmap

def setup_sensor_labels(ui):
    """
    Cài đặt biểu tượng (icon) và căn chỉnh tọa độ cho cụm Icon + Text cảm biến.
    
    Tham số:
        ui: Đối tượng giao diện chính.
    """
    
    # KHẮC PHỤC LỖI MẤT ẢNH: Sử dụng QPixmap thay thế cho việc gán stylesheet url.
    # Cách này giúp PyQt nạp trực tiếp tài nguyên từ Qt Resources và dựng hình chính xác.
    
    # --- Thiết lập biểu tượng Độ ẩm ---
    ui.label_8.setPixmap(QPixmap(":/newPrefix/humidity.png")) # Nạp ảnh humidity.png từ tài nguyên
    ui.label_8.setScaledContents(True)                       # Cho phép tự động co giãn kích thước ảnh
    ui.label_8.show(); ui.label_8.raise_()                   # Hiển thị và đưa nhãn lên lớp trên cùng để không bị che khuất
    
    # --- Thiết lập biểu tượng Ánh sáng ---
    ui.label.setPixmap(QPixmap(":/newPrefix/sun.png"))       # Nạp ảnh mặt trời sun.png
    ui.label.setScaledContents(True)
    ui.label.show(); ui.label.raise_()
    
    # --- Thiết lập biểu tượng Nhiệt độ ---
    ui.label_2.setPixmap(QPixmap(":/newPrefix/thermometer.png")) # Nạp ảnh nhiệt kế thermometer.png
    ui.label_2.setScaledContents(True)
    ui.label_2.show(); ui.label_2.raise_()
    
    # --- CĂN CHỈNH TỌA ĐỘ VỊ TRÍ HÌNH HỌC (GEOMETRY) ---
    
    # 1. Cột Độ ẩm (Căn theo tâm trục đứng x = 165 của biểu đồ bên dưới)
    ui.label_8.setGeometry(57, 420, 31, 51)      # Vị trí Icon Độ ẩm
    ui.lbl_humidity.setGeometry(92, 430, 95, 31) # Vị trí chữ "Độ ẩm:" (tăng width rộng ra để không bị che/mất nét chữ)
    
    # 2. Cột Ánh sáng (Căn theo tâm trục đứng x = 505)
    ui.label.setGeometry(385, 430, 41, 31)       # Vị trí Icon Ánh sáng
    ui.lbl_light.setGeometry(420, 430, 115, 31)  # Vị trí chữ "Ánh sáng:"
    
    # 3. Cột Nhiệt độ (Căn theo tâm trục đứng x = 820)
    ui.label_2.setGeometry(690, 430, 41, 31)     # Vị trí Icon Nhiệt độ
    ui.lbl_temperature.setGeometry(735, 430, 115, 31) # Vị trí chữ "Nhiệt độ:"

