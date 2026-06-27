# -*- coding: utf-8 -*-
"""
Module quản lý dữ liệu đồ thị và vẽ đường đồ thị.
Cung cấp lớp GraphPlotter để lưu trữ chuỗi dữ liệu lịch sử và cập nhật đường vẽ
theo thời gian thực (real-time plotting) cho cả 3 thông số môi trường.
"""

import pyqtgraph as pg

class GraphPlotter:
    """
    Quản lý việc nhận dữ liệu cảm biến và vẽ đường đồ thị thời gian thực lên 3 biểu đồ khác nhau.
    """
    
    def __init__(self, graph_temp, graph_humi, graph_light):
        """
        Khởi tạo đối tượng vẽ đồ thị và chuẩn bị sẵn dữ liệu ban đầu.
        
        Tham số:
            graph_temp: Đối tượng biểu đồ Nhiệt độ.
            graph_humi: Đối tượng biểu đồ Độ ẩm.
            graph_light: Đối tượng biểu đồ Ánh sáng.
        """
        self.graph_temp = graph_temp
        self.graph_humi = graph_humi
        self.graph_light = graph_light
        
        # Khởi tạo mảng dữ liệu thời gian làm trục hoành (0 đến 59 điểm tương ứng với 60 giây)
        self.time_data = list(range(60))  
        
        # Khởi tạo mảng dữ liệu mặc định ban đầu cho 3 cảm biến (60 phần tử)
        self.temp_data = [28.0] * 60   # Nhiệt độ mặc định ban đầu là 28.0
        self.humi_data = [65.0] * 60   # Độ ẩm mặc định ban đầu là 65.0%
        self.light_data = [350] * 60   # Ánh sáng mặc định ban đầu là 350 lux
        
        # Tạo bút vẽ (Pen) xác định màu sắc và độ dày của đường vẽ đồ thị:
        # - pen_temp: màu Đỏ (RGB: 255, 0, 0), nét vẽ rộng 2px
        pen_temp = pg.mkPen(color=(255, 0, 0), width=2)
        # - pen_humi: màu Xanh dương (RGB: 0, 0, 255), nét vẽ rộng 2px
        pen_humi = pg.mkPen(color=(0, 0, 255), width=2)
        # - pen_light: màu Vàng cam đất (RGB: 173, 131, 46), nét vẽ rộng 2px
        pen_light = pg.mkPen(color=(173, 131, 46), width=2)
        
        # Khởi tạo các đường vẽ (Line) thực tế và gán vào biểu đồ tương ứng
        self.line_temp = self.graph_temp.plot(self.time_data, self.temp_data, pen=pen_temp)
        self.line_humi = self.graph_humi.plot(self.time_data, self.humi_data, pen=pen_humi)
        self.line_light = self.graph_light.plot(self.time_data, self.light_data, pen=pen_light)

    def update_plots(self, temp, humi, light):
        """
        Cập nhật đồ thị với số liệu cảm biến mới bằng cơ chế cuộn mảng (sliding window).
        Hàm này được gọi định kỳ (ví dụ mỗi giây) để trượt đồ thị sang trái và thêm số liệu mới.
        
        Tham số:
            temp (float): Giá trị nhiệt độ mới.
            humi (float): Giá trị độ ẩm mới.
            light (int/float): Giá trị ánh sáng mới.
        """
        # Đẩy dữ liệu cũ nhất ra (bỏ phần tử đầu tiên index 0) và nối giá trị mới vào cuối mảng
        self.temp_data = self.temp_data[1:] + [temp]
        self.humi_data = self.humi_data[1:] + [humi]
        self.light_data = self.light_data[1:] + [light]
        
        # Thiết lập lại dữ liệu mới cập nhật cho các đường vẽ trên biểu đồ
        self.line_temp.setData(self.time_data, self.temp_data)
        self.line_humi.setData(self.time_data, self.humi_data)
        self.line_light.setData(self.time_data, self.light_data)

