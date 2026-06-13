import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtCore import QTimer, Qt
import pyqtgraph as pg

# Import file UI sinh ra từ Qt Designer
from dieukhienthietbi import Ui_MainWindow
import images_rc

# Import các file module chức năng (theo cấu trúc tách nhỏ)
from student_info import setup_student_info
from image_display import setup_images
from button_creator import setup_buttons
from button_controller import connect_buttons
from sensor_values import SensorValues
from graph_setup import setup_graphs
from graph_plotter import GraphPlotter

class IoTController(QMainWindow):
    def __init__(self):
        super().__init__()
        # Khởi tạo giao diện tĩnh từ Qt Designer
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # =================================================================
        # 1. CẤU HÌNH GIAO DIỆN TĨNH (Tách ra từ main)
        # =================================================================
        # --- CỘT 1: ĐỘ ẨM (Tâm biểu đồ = 165) ---
        self.ui.lbl_humidity.setGeometry(73, 430, 95, 31)
        
        # --- CỘT 2: ÁNH SÁNG (Tâm biểu đồ = 485) ---
        self.ui.lbl_light.setGeometry(390, 430, 100, 31)

        # --- CỘT 3: NHIỆT ĐỘ (Tâm biểu đồ = 805) ---
        self.ui.lbl_temperature.setGeometry(710, 430, 100, 31)
        
        setup_student_info(self.ui)
        setup_images(self.ui)
        
        # =================================================================
        # 2. CẤU HÌNH NÚT BẤM VÀ ĐIỀU KHIỂN (Tách ra từ main)
        # =================================================================
        setup_buttons(self.ui)
        connect_buttons(self.ui)
        
        # =================================================================
        # 3. KHỞI TẠO ĐỐI TƯỢNG XỬ LÝ SỐ LIỆU MÔI TRƯỜNG
        # =================================================================
        self.sensor_values = SensorValues(self.ui)
        
        # =================================================================
        # 4. KHỞI TẠO 3 BIỂU ĐỒ (PYQTGRAPH)
        # =================================================================
        graph_t, graph_h, graph_l = setup_graphs(self.ui)
        self.graph_plotter = GraphPlotter(graph_t, graph_h, graph_l)
        
        # =================================================================
        # 5. TIMER ĐỊNH KỲ CẬP NHẬT GIAO DIỆN VÀ BIỂU ĐỒ
        # =================================================================
        self.sensor_timer = QTimer()
        self.sensor_timer.timeout.connect(self.update_system)
        self.sensor_timer.start(1000) # Cập nhật mỗi 1 giây
        
        print("Hệ thống IoT đã sẵn sàng với cấu trúc Modular!")

    def update_system(self):
        """Được gọi mỗi 1 giây để sinh số liệu mới và vẽ lên biểu đồ"""
        # Sinh số liệu mới và cập nhật text
        t, h, l = self.sensor_values.generate_new_values()
        
        # Đẩy dữ liệu vào 3 biểu đồ
        self.graph_plotter.update_plots(t, h, l)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = IoTController()
    main_window.show()
    sys.exit(app.exec_())