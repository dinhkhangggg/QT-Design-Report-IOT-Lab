def setup_images(ui):
    ui.label_5.setGeometry(100, 160, 800, 40)

def set_device_image(ui, device, state):
    if device == 'tv':
        img = 'tv_on.png' if state else 'tv_off.png'
        ui.lbl_tv_img.setStyleSheet(f"image: url(:/newPrefix/{img});")
    elif device == 'fan':
        img = 'fan_on.png' if state else 'fan_off.png'
        ui.lbl_fan_img.setStyleSheet(f"image: url(:/newPrefix/{img});")
    elif device == 'lamp':
        img = 'bulb_on.png' if state else 'bulb_off.png'
        ui.lbl_lamp_img.setStyleSheet(f"image: url(:/newPrefix/{img});")
