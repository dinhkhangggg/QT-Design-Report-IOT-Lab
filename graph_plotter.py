import pyqtgraph as pg

class GraphPlotter:
    """Quản lý việc nhận dữ liệu và vẽ đường lên 3 biểu đồ khác nhau"""
    
    def __init__(self, graph_temp, graph_humi, graph_light):
        self.graph_temp = graph_temp
        self.graph_humi = graph_humi
        self.graph_light = graph_light
        
        # Khởi tạo mảng dữ liệu với 60 điểm (tương ứng 60 giây)
        self.time_data = list(range(60))  
        self.temp_data = [28.0] * 60
        self.humi_data = [65.0] * 60
        self.light_data = [350] * 60 
        
        # Bút vẽ màu tương ứng
        pen_temp = pg.mkPen(color=(255, 0, 0), width=2)
        pen_humi = pg.mkPen(color=(0, 0, 255), width=2)
        pen_light = pg.mkPen(color=(173, 131, 46), width=2)
        
        # Khởi tạo các Line
        self.line_temp = self.graph_temp.plot(self.time_data, self.temp_data, pen=pen_temp)
        self.line_humi = self.graph_humi.plot(self.time_data, self.humi_data, pen=pen_humi)
        self.line_light = self.graph_light.plot(self.time_data, self.light_data, pen=pen_light)

    def update_plots(self, temp, humi, light):
        """Hàm này được gọi mỗi giây để trượt đồ thị sang trái và thêm số liệu mới"""
        
        # Đẩy dữ liệu cũ ra và thêm số mới vào cuối mảng
        self.temp_data = self.temp_data[1:] + [temp]
        self.humi_data = self.humi_data[1:] + [humi]
        self.light_data = self.light_data[1:] + [light]
        
        # Set lại data cho Line
        self.line_temp.setData(self.time_data, self.temp_data)
        self.line_humi.setData(self.time_data, self.humi_data)
        self.line_light.setData(self.time_data, self.light_data)
