import zipfile
import re
import xml.etree.ElementTree as ET

def extract_text_from_docx(docx_path):
    try:
        with zipfile.ZipFile(docx_path, 'r') as docx:
            xml_content = docx.read('word/document.xml')
            tree = ET.XML(xml_content)
            WORD_NAMESPACE = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
            PARA = WORD_NAMESPACE + 'p'
            TEXT = WORD_NAMESPACE + 't'
            
            text = []
            for paragraph in tree.iter(PARA):
                texts = [node.text for node in paragraph.iter(TEXT) if node.text]
                if texts:
                    text.append(''.join(texts))
            return '\n'.join(text)
    except Exception as e:
        print(f"Không thể đọc file Word: {e}")
        return ""

def main():
    docx_file = "Báo cáo IOTs QT Design.docx"
    text = extract_text_from_docx(docx_file)
    
    if not text:
        return

    # Từ điển tra cứu nhanh các từ viết tắt phổ biến trong đồ án IoT/QT
    tech_abbrevs = {
        'IOT': 'Internet of Things (Internet vạn vật)',
        'IOTS': 'Internet of Things (Internet vạn vật)',
        'QT': 'Qt Framework (Nền tảng phát triển ứng dụng đa nền tảng)',
        'UI': 'User Interface (Giao diện người dùng)',
        'GUI': 'Graphical User Interface (Giao diện đồ họa người dùng)',
        'IDE': 'Integrated Development Environment (Môi trường phát triển tích hợp)',
        'LED': 'Light Emitting Diode (Đi-ốt phát quang)',
        'LCD': 'Liquid Crystal Display (Màn hình tinh thể lỏng)',
        'TV': 'Television (Tivi)',
        'PC': 'Personal Computer (Máy tính cá nhân)',
        'OS': 'Operating System (Hệ điều hành)',
        'RAM': 'Random Access Memory (Bộ nhớ truy cập ngẫu nhiên)',
        'CPU': 'Central Processing Unit (Bộ xử lý trung tâm)',
        'IP': 'Internet Protocol (Giao thức Internet)',
        'WIFI': 'Wireless Fidelity (Mạng không dây)',
        'USB': 'Universal Serial Bus (Chuẩn kết nối USB)',
        'HTML': 'HyperText Markup Language (Ngôn ngữ đánh dấu siêu văn bản)',
        'CSS': 'Cascading Style Sheets (Ngôn ngữ định dạng web)',
        'DHT': 'Digital Humidity & Temperature (Cảm biến nhiệt độ, độ ẩm)',
        'ON': 'Trạng thái Bật',
        'OFF': 'Trạng thái Tắt',
        'API': 'Application Programming Interface (Giao diện lập trình ứng dụng)',
        'HCMUTE': 'Ho Chi Minh City University of Technology and Education (Đại học Sư phạm Kỹ thuật TP.HCM)',
        'UTE': 'University of Technology and Education',
        'PYQT5': 'Python Qt5 (Thư viện Python ràng buộc với Qt5)',
        'PYQTGRAPH': 'Python Qt Graph (Thư viện vẽ đồ thị khoa học cho PyQt)',
        'OOP': 'Object-Oriented Programming (Lập trình hướng đối tượng)',
        'MQTT': 'Message Queuing Telemetry Transport (Giao thức truyền dữ liệu IoT)'
    }

    # Quét tất cả các từ in hoa có độ dài >= 2
    words = re.findall(r'\b[A-Z][A-Z0-9]+\b', text)
    abbreviations = set(words)
    
    # Bắt thêm một số từ hỗn hợp như "IoT", "PyQt5"
    if re.search(r'\bIoT\b', text, re.IGNORECASE):
        abbreviations.add('IoT')
    if re.search(r'\bPyQt5\b', text, re.IGNORECASE):
        abbreviations.add('PyQt5')

    # Bỏ qua các từ in hoa thuần tiếng Việt thường xuất hiện ở tiêu đề
    vietnamese_stopwords = {
        'VÀ', 'CÁC', 'CỦA', 'TRONG', 'LÀ', 'CÓ', 'ĐỂ', 'VỚI', 'THÌ', 'CHO', 'SỰ', 'ĐƯỢC', 
        'NHỮNG', 'ĐẾN', 'TỪ', 'NHƯ', 'NÀY', 'MỘT', 'NHIỆT', 'ĐỘ', 'ÁNH', 'SÁNG', 'ĐIỀU', 
        'KHIỂN', 'HỆ', 'THỐNG', 'THIẾT', 'BỊ', 'GIAO', 'DIỆN', 'BÁO', 'CÁO', 'MÔI', 'TRƯỜNG', 
        'SINH', 'VIÊN', 'GIÁM', 'SÁT', 'ĐẠI', 'HỌC', 'CÔNG', 'NGHỆ', 'KỸ', 'THUẬT', 'MÃ', 
        'SỐ', 'TÊN', 'HỌ', 'ĐỒ', 'ÁN', 'PHẦN', 'MỀM', 'QUẢN', 'LÝ', 'CHƯƠNG', 'TRÌNH', 'KẾT', 'LUẬN'
    }

    result_md = "### Danh mục các từ viết tắt tìm thấy trong báo cáo:\n\n"
    result_md += "| Từ viết tắt | Cụm từ tiếng Anh đầy đủ | Giải nghĩa tiếng Việt |\n"
    result_md += "|---|---|---|\n"
    
    for abbrev in sorted(abbreviations, key=lambda x: x.upper()):
        upper_abbrev = abbrev.upper()
        
        # Lọc bỏ các từ tiếng Việt in hoa không phải là thuật ngữ kỹ thuật
        if upper_abbrev in vietnamese_stopwords and upper_abbrev not in tech_abbrevs:
            continue
            
        desc = tech_abbrevs.get(upper_abbrev, "...")
        english_full = desc
        vietnamese_meaning = ""
        
        # Tách phần tiếng Anh và tiếng Việt dựa vào dấu ngoặc đơn
        if "(" in desc:
            english_full = desc.split(" (")[0].strip()
            vietnamese_meaning = desc.split(" (")[1].replace(")", "").strip()
            
        result_md += f"| **{abbrev}** | {english_full} | {vietnamese_meaning} |\n"
        
    # Ghi ra file Markdown
    output_file = 'danh_muc_viet_tat.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(result_md)
        
    print(f"\n✅ Đã quét xong! Hãy mở file {output_file} để xem bảng danh mục từ viết tắt nhé.\n")

if __name__ == "__main__":
    main()
