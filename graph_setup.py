import pyqtgraph as pg

def setup_graphs(ui):
    """Khởi tạo và cấu hình 3 biểu đồ riêng biệt (Nhiệt độ, Độ ẩm, Ánh sáng)"""
    
    # Kích thước mỗi biểu đồ: Rộng ~280px, Cao ~160px
    # Trải ngang từ x=40 đến khoảng x=920
    
    # 1. Biểu đồ Độ ẩm (Bên trái, x=25)
    graph_humi = pg.PlotWidget(ui.centralwidget)
    graph_humi.setGeometry(25, 480, 280, 160)
    graph_humi.setBackground('w')
    graph_humi.showGrid(x=True, y=True)
    
    # 2. Biểu đồ Ánh sáng (Ở giữa, x=345)
    graph_light = pg.PlotWidget(ui.centralwidget)
    graph_light.setGeometry(345, 480, 280, 160)
    graph_light.setBackground('w')
    graph_light.showGrid(x=True, y=True)
    
    # 3. Biểu đồ Nhiệt độ (Bên phải, x=665)
    graph_temp = pg.PlotWidget(ui.centralwidget)
    graph_temp.setGeometry(665, 480, 280, 160)
    graph_temp.setBackground('w')
    graph_temp.showGrid(x=True, y=True)
    
    return graph_temp, graph_humi, graph_light
