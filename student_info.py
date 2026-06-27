# -*- coding: utf-8 -*-
"""
Module định hình thông tin sinh viên thực hiện.
Cấu hình căn chỉnh và định vị trí hiển thị của tên sinh viên, mã số sinh viên
ở phần dưới đáy của cửa sổ ứng dụng.
"""

from PyQt5.QtCore import Qt

def setup_student_info(ui):
    """
    Định vị lại thông tin sinh viên nằm ngay ngắn dưới đáy cửa sổ.
    
    Tham số:
        ui: Đối tượng giao diện chính.
    """
    # Kéo các dòng chữ ở dưới lên một chút để không bị lẹm viền dưới
    
    # Định vị label_6 hiển thị Tên sinh viên (x=0, y=660, rộng=979, cao=30)
    ui.label_6.setGeometry(0, 660, 979, 30)
    # Căn lề giữa cho nhãn văn bản theo chiều dọc và ngang
    ui.label_6.setAlignment(Qt.AlignCenter)
    
    # Định vị label_7 hiển thị Mã số sinh viên / Lớp (x=0, y=690, rộng=979, cao=30)
    ui.label_7.setGeometry(0, 690, 979, 30)
    # Căn lề giữa cho nhãn văn bản
    ui.label_7.setAlignment(Qt.AlignCenter)

