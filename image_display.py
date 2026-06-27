# -*- coding: utf-8 -*-
"""
Module quản lý hiển thị hình ảnh thiết bị.
Đảm nhận việc thay đổi trạng thái hình ảnh của các thiết bị (TV, Quạt, Đèn)
trên giao diện dựa vào trạng thái Bật/Tắt.
"""

def setup_images(ui):
    """
    Cài đặt/Định vị lại kích thước và vị trí của nhãn tiêu đề (label_5) để hiển thị đẹp hơn.
    
    Tham số:
        ui: Đối tượng giao diện chính.
    """
    # Thay đổi vị trí (x=100, y=160) và kích thước (rộng=800, cao=40) cho label_5 (thường là tiêu đề)
    ui.label_5.setGeometry(100, 160, 800, 40)

def set_device_image(ui, device, state):
    """
    Thay đổi hình ảnh đại diện của thiết bị tương ứng với trạng thái Bật hoặc Tắt.
    
    Tham số:
        ui: Đối tượng giao diện chính.
        device (str): Tên thiết bị cần thay đổi ('tv', 'fan', 'lamp').
        state (bool): Trạng thái thiết bị (True = Bật, False = Tắt).
    """
    if device == 'tv':
        # Chọn tên file ảnh tương ứng với trạng thái Bật/Tắt của TV
        img = 'tv_on.png' if state else 'tv_off.png'
        # Thay đổi StyleSheet để cập nhật hình ảnh lấy từ resource file (:/newPrefix/...)
        ui.lbl_tv_img.setStyleSheet(f"image: url(:/newPrefix/{img});")
        
    elif device == 'fan':
        # Chọn tên file ảnh tương ứng với trạng thái Bật/Tắt của Quạt
        img = 'fan_on.png' if state else 'fan_off.png'
        # Thay đổi StyleSheet để cập nhật hình ảnh của Quạt
        ui.lbl_fan_img.setStyleSheet(f"image: url(:/newPrefix/{img});")
        
    elif device == 'lamp':
        # Chọn tên file ảnh tương ứng với trạng thái Bật/Tắt của Đèn (bóng đèn)
        img = 'bulb_on.png' if state else 'bulb_off.png'
        # Thay đổi StyleSheet để cập nhật hình ảnh của Đèn
        ui.lbl_lamp_img.setStyleSheet(f"image: url(:/newPrefix/{img});")

