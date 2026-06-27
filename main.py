# -*- coding: utf-8 -*-
"""
Chương trình chính (Main Entry Point) điều khiển giao diện giám sát IoT.
Khởi tạo ứng dụng PyQt5, thiết lập cấu hình giao diện Modular bằng cách kết nối
các mô-đun chức năng khác như nút bấm, hiển thị ảnh, biểu đồ và cập nhật dữ liệu.
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtCore import QTimer, Qt
import pyqtgraph as pg

# Import file UI tĩnh được sinh tự động từ Qt Designer (.ui -> .py)
from dieukhienthietbi import Ui_MainWindow
# Import tài nguyên hình ảnh dạng mã hóa của Qt
import images_rc

# Import các hàm và lớp chức năng từ cấu trúc dự án Modular
from student_info import setup_student_info
from image_display import setup_images
from button_creator import setup_buttons
from button_controller import connect_buttons
from sensor_values import SensorValues
from graph_setup import setup_graphs
from graph_plotter import GraphPlotter

class IoTController(QMainWindow):
    """
    Lớp điều khiển chính cho ứng dụng IoT, kế thừa QMainWindow của PyQt5.
    Chịu trách nhiệm quản lý vòng đời ứng dụng và liên kết các thành phần chức năng.
    """
    
    def __init__(self):
        super().__init__()
        # Khởi tạo đối tượng giao diện tĩnh và thiết lập cấu trúc Widget lên Window
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # =================================================================
        # 1. CẤU HÌNH GIAO DIỆN TĨNH (Định vị trí các cột tiêu đề cảm biến)
        # =================================================================
        # --- CỘT 1: ĐỘ ẨM (Tâm biểu đồ = 165) ---
        # Đặt lại tọa độ hiển thị cho chữ "Độ ẩm:"
        self.ui.lbl_humidity.setGeometry(73, 430, 95, 31)
        
        # --- CỘT 2: ÁNH SÁNG (Tâm biểu đồ = 485) ---
        # Đặt lại tọa độ hiển thị cho chữ "Ánh sáng:"
        self.ui.lbl_light.setGeometry(390, 430, 100, 31)

        # --- CỘT 3: NHIỆT ĐỘ (Tâm biểu đồ = 805) ---
        # Đặt lại tọa độ hiển thị cho chữ "Nhiệt độ:"
        self.ui.lbl_temperature.setGeometry(710, 430, 100, 31)
        
        # Định vị trí thông tin sinh viên ở phần chân trang
        setup_student_info(self.ui)
        # Cấu hình hình ảnh mặc định ban đầu cho nhãn tiêu đề
        setup_images(self.ui)
        
        # =================================================================
        # 2. CẤU HÌNH NÚT BẤM VÀ ĐIỀU KHIỂN (Gán sự kiện)
        # =================================================================
        # Thiết lập style (phong cách) bổ sung cho nút bấm nếu có
        setup_buttons(self.ui)
        # Kết nối sự kiện Click nút bấm của TV, Quạt, Đèn với hàm xử lý
        connect_buttons(self.ui)
        
        # =================================================================
        # 3. KHỞI TẠO ĐỐI TƯỢNG XỬ LÝ SỐ LIỆU MÔI TRƯỜNG
        # =================================================================
        # Lớp quản lý số liệu đo đạc (nhiệt độ, độ ẩm, ánh sáng) và cập nhật văn bản hiển thị
        self.sensor_values = SensorValues(self.ui)
        
        # =================================================================
        # 4. KHỞI TẠO 3 BIỂU ĐỒ (PYQTGRAPH)
        # =================================================================
        # Khởi tạo các Widget biểu đồ và lấy về các đối tượng vẽ đồ thị tương ứng
        graph_t, graph_h, graph_l = setup_graphs(self.ui)
        # Khởi tạo đối tượng quản lý cập nhật đường vẽ đồ thị
        self.graph_plotter = GraphPlotter(graph_t, graph_h, graph_l)
        
        # =================================================================
        # 5. TIMER ĐỊNH KỲ CẬP NHẬT GIAO DIỆN VÀ BIỂU ĐỒ
        # =================================================================
        # Tạo đối tượng QTimer để thực hiện hành động tuần hoàn theo thời gian
        self.sensor_timer = QTimer()
        # Kết nối tín hiệu timeout của Timer với hàm cập nhật hệ thống
        self.sensor_timer.timeout.connect(self.update_system)
        # Bắt đầu chạy timer với chu kỳ 1000ms (1 giây)
        self.sensor_timer.start(1000)
        
        print("Hệ thống IoT đã sẵn sàng với cấu trúc Modular!")

    def update_system(self):
        """
        Phương thức callback được gọi tự động mỗi 1 giây bởi sensor_timer.
        Thực hiện lấy giá trị cảm biến giả lập mới và vẽ chúng lên đồ thị.
        """
        # Sinh số liệu mới ngẫu nhiên và hiển thị trực tiếp lên màn hình
        t, h, l = self.sensor_values.generate_new_values()
        
        # Truyền số liệu mới vào GraphPlotter để thực hiện dịch và vẽ lại đường đồ thị
        self.graph_plotter.update_plots(t, h, l)

# Khởi chạy ứng dụng PyQt5
if __name__ == "__main__":
    # Tạo đối tượng quản lý ứng dụng, truyền tham số dòng lệnh
    app = QApplication(sys.argv)
    # Khởi tạo cửa sổ điều khiển chính
    main_window = IoTController()
    # Hiển thị cửa sổ lên màn hình
    main_window.show()
    # Chạy vòng lặp sự kiện chính của ứng dụng và thoát sạch sẽ khi cửa sổ đóng
    sys.exit(app.exec_())