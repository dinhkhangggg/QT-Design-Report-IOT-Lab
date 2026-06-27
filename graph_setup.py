# -*- coding: utf-8 -*-
"""
Module khởi tạo và thiết lập các đồ thị.
Đảm nhận việc tạo ra các widget vẽ đồ thị (pyqtgraph) trên giao diện chính,
định cấu hình hiển thị như lưới tọa độ (grid), màu nền (background) và kích thước vị trí.
"""

import pyqtgraph as pg

def setup_graphs(ui):
    """
    Khởi tạo và cấu hình 3 biểu đồ riêng biệt (Độ ẩm, Ánh sáng, Nhiệt độ).
    
    Tham số:
        ui: Đối tượng giao diện chính.
        
    Trả về:
        tuple: Bộ 3 đối tượng (graph_temp, graph_humi, graph_light) đã được thiết lập.
    """
    
    # Kích thước mỗi biểu đồ: Rộng ~280px, Cao ~160px
    # Trải ngang từ trái qua phải trên trục x từ 25 đến 945
    
    # 1. Biểu đồ Độ ẩm (Bên trái, vị trí x=25, y=480)
    graph_humi = pg.PlotWidget(ui.centralwidget)
    graph_humi.setGeometry(25, 480, 280, 160)
    graph_humi.setBackground('w')  # Thiết lập nền màu trắng (w - white)
    graph_humi.showGrid(x=True, y=True)  # Hiển thị lưới tọa độ cho cả trục X và Y
    
    # 2. Biểu đồ Ánh sáng (Ở giữa, vị trí x=345, y=480)
    graph_light = pg.PlotWidget(ui.centralwidget)
    graph_light.setGeometry(345, 480, 280, 160)
    graph_light.setBackground('w')  # Thiết lập nền màu trắng
    graph_light.showGrid(x=True, y=True)  # Hiển thị lưới tọa độ
    
    # 3. Biểu đồ Nhiệt độ (Bên phải, vị trí x=665, y=480)
    graph_temp = pg.PlotWidget(ui.centralwidget)
    graph_temp.setGeometry(665, 480, 280, 160)
    graph_temp.setBackground('w')  # Thiết lập nền màu trắng
    graph_temp.showGrid(x=True, y=True)  # Hiển thị lưới tọa độ
    
    # Trả về các đối tượng biểu đồ để module khác (như plotter) có thể vẽ dữ liệu lên đó
    return graph_temp, graph_humi, graph_light

