from PyQt5.QtCore import Qt

def setup_student_info(ui):
    """Định vị lại thông tin sinh viên nằm ngay ngắn dưới đáy cửa sổ"""
    # Kéo các dòng chữ ở dưới lên một chút để không bị lẹm viền dưới
    ui.label_6.setGeometry(0, 660, 979, 30) # Căn giữa toàn màn hình
    ui.label_6.setAlignment(Qt.AlignCenter)
    ui.label_7.setGeometry(0, 690, 979, 30)
    ui.label_7.setAlignment(Qt.AlignCenter)
