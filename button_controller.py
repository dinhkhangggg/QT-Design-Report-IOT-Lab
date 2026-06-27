# -*- coding: utf-8 -*-
"""
Module điều khiển nút bấm.
Chịu trách nhiệm liên kết các sự kiện clicked của nút bấm trên giao diện
với các hàm xử lý logic tương ứng (bật/tắt thiết bị).
"""

from image_display import set_device_image

def connect_buttons(ui):
    """
    Kết nối sự kiện clicked của các nút bấm trên giao diện với hàm xử lý đổi ảnh.
    
    Tham số:
        ui: Đối tượng giao diện chính chứa các thành phần widget.
    """
    # --- Thiết lập sự kiện cho TV ---
    # Khi nhấn nút Bật TV (btn_tv_on), gọi hàm set_device_image để đổi ảnh sang trạng thái True (Bật)
    ui.btn_tv_on.clicked.connect(lambda: set_device_image(ui, 'tv', True))
    # Khi nhấn nút Tắt TV (btn_tv_off), gọi hàm set_device_image để đổi ảnh sang trạng thái False (Tắt)
    ui.btn_tv_off.clicked.connect(lambda: set_device_image(ui, 'tv', False))
    
    # --- Thiết lập sự kiện cho Quạt (Fan) ---
    # Khi nhấn nút Bật Quạt (btn_fan_on), gọi hàm set_device_image để đổi ảnh sang trạng thái True (Bật)
    ui.btn_fan_on.clicked.connect(lambda: set_device_image(ui, 'fan', True))
    # Khi nhấn nút Tắt Quạt (btn_fan_off), gọi hàm set_device_image để đổi ảnh sang trạng thái False (Tắt)
    ui.btn_fan_off.clicked.connect(lambda: set_device_image(ui, 'fan', False))
    
    # --- Thiết lập sự kiện cho Đèn (Lamp) ---
    # Khi nhấn nút Bật Đèn (btn_lamp_on), gọi hàm set_device_image để đổi ảnh sang trạng thái True (Bật)
    ui.btn_lamp_on.clicked.connect(lambda: set_device_image(ui, 'lamp', True))
    # Khi nhấn nút Tắt Đèn (btn_lamp_off), gọi hàm set_device_image để đổi ảnh sang trạng thái False (Tắt)
    ui.btn_lamp_off.clicked.connect(lambda: set_device_image(ui, 'lamp', False))

