from PyQt5.QtGui import QPixmap

def setup_sensor_labels(ui):
    """Căn giữa lại toàn bộ cụm Icon + Text tĩnh cho thẳng cột với thiết bị và biểu đồ"""
    
    # KHẮC PHỤC LỖI MẤT ẢNH: Chuyển từ styleSheet sang dùng trực tiếp QPixmap
    # Cách này đảm bảo 100% ảnh sẽ được render ra màn hình
    ui.label_8.setPixmap(QPixmap(":/newPrefix/humidity.png"))
    ui.label_8.setScaledContents(True)
    ui.label_8.show(); ui.label_8.raise_()
    
    ui.label.setPixmap(QPixmap(":/newPrefix/sun.png"))
    ui.label.setScaledContents(True)
    ui.label.show(); ui.label.raise_()
    
    ui.label_2.setPixmap(QPixmap(":/newPrefix/thermometer.png"))
    ui.label_2.setScaledContents(True)
    ui.label_2.show(); ui.label_2.raise_()
    
    # 1. Cột Độ ẩm (Tâm x = 165)
    ui.label_8.setGeometry(57, 420, 31, 51)      # Icon Độ ẩm
    ui.lbl_humidity.setGeometry(92, 430, 95, 31) # Chữ "Độ ẩm:" (tăng width chống lẹm)
    
    # 2. Cột Ánh sáng (Tâm x = 505)
    ui.label.setGeometry(385, 430, 41, 31)       # Icon Ánh sáng
    ui.lbl_light.setGeometry(420, 430, 115, 31)  # Chữ "Ánh sáng:"
    
    # 3. Cột Nhiệt độ (Tâm x = 820)
    ui.label_2.setGeometry(690, 430, 41, 31)     # Icon Nhiệt độ
    ui.lbl_temperature.setGeometry(735, 430, 115, 31) # Chữ "Nhiệt độ:"
