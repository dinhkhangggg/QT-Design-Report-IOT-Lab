from image_display import set_device_image

def connect_buttons(ui):
    """Kết nối các nút bấm trên giao diện với hàm xử lý đổi ảnh"""
    ui.btn_tv_on.clicked.connect(lambda: set_device_image(ui, 'tv', True))
    ui.btn_tv_off.clicked.connect(lambda: set_device_image(ui, 'tv', False))
    
    ui.btn_fan_on.clicked.connect(lambda: set_device_image(ui, 'fan', True))
    ui.btn_fan_off.clicked.connect(lambda: set_device_image(ui, 'fan', False))
    
    ui.btn_lamp_on.clicked.connect(lambda: set_device_image(ui, 'lamp', True))
    ui.btn_lamp_off.clicked.connect(lambda: set_device_image(ui, 'lamp', False))
