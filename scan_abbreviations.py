# -*- coding: utf-8 -*-
"""
Module quét từ viết tắt trong tài liệu báo cáo Word (.docx).
Đọc trực tiếp cấu trúc XML của tệp nén docx để trích xuất văn bản thô,
sử dụng Regex để tìm các từ viết tắt in hoa, tra cứu định nghĩa và
xuất ra bảng danh mục từ viết tắt dưới dạng Markdown (.md).
"""

import zipfile
import re
import xml.etree.ElementTree as ET

def extract_text_from_docx(docx_path):
    """
    Giải nén file .docx để đọc tệp XML nội dung chính và trích xuất toàn bộ văn bản.
    
    Tham số:
        docx_path (str): Đường dẫn đến tệp Word (.docx).
        
    Trả về:
        str: Chuỗi văn bản thô trích xuất từ tài liệu, rỗng nếu có lỗi xảy ra.
    """
    try:
        # File .docx thực chất là một file zip. Ta dùng ZipFile để mở đọc.
        with zipfile.ZipFile(docx_path, 'r') as docx:
            # Đọc file XML chứa nội dung văn bản chính của tài liệu Word
            xml_content = docx.read('word/document.xml')
            tree = ET.XML(xml_content)
            
            # Khai báo XML Namespace của OpenXML WordprocessingML
            WORD_NAMESPACE = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
            PARA = WORD_NAMESPACE + 'p' # Thẻ Paragraph (đoạn văn)
            TEXT = WORD_NAMESPACE + 't' # Thẻ Text (chứa nội dung chữ)
            
            text = []
            # Duyệt qua tất cả các đoạn văn trong tài liệu
            for paragraph in tree.iter(PARA):
                # Gom nội dung text của tất cả các node text con trong đoạn văn đó
                texts = [node.text for node in paragraph.iter(TEXT) if node.text]
                if texts:
                    text.append(''.join(texts))
            # Ghép nối các đoạn văn lại cách nhau bởi ký tự xuống dòng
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

    # Quét tất cả các từ in hoa có độ dài từ 2 ký tự trở lên (ví dụ: IOT, CPU,...)
    words = re.findall(r'\b[A-Z][A-Z0-9]+\b', text)
    abbreviations = set(words) # Sử dụng set để lọc trùng lặp các từ viết tắt
    
    # Bắt thêm một số từ hỗn hợp viết hoa xen kẽ thường gặp
    if re.search(r'\bIoT\b', text, re.IGNORECASE):
        abbreviations.add('IoT')
    if re.search(r'\bPyQt5\b', text, re.IGNORECASE):
        abbreviations.add('PyQt5')

    # Danh sách các từ tiếng Việt viết hoa ở đầu câu/tiêu đề cần bỏ qua (Stopwords)
    # Tránh việc nhầm lẫn các từ tiếng Việt này là thuật ngữ viết tắt
    vietnamese_stopwords = {
        'VÀ', 'CÁC', 'CỦA', 'TRONG', 'LÀ', 'CÓ', 'ĐỂ', 'VỚI', 'THÌ', 'CHO', 'SỰ', 'ĐƯỢC', 
        'NHỮNG', 'ĐẾN', 'TỪ', 'NHƯ', 'NÀY', 'MỘT', 'NHIỆT', 'ĐỘ', 'ÁNH', 'SÁNG', 'ĐIỀU', 
        'KHIỂN', 'HỆ', 'THỐNG', 'THIẾT', 'BỊ', 'GIAO', 'DIỆN', 'BÁO', 'CÁO', 'MÔI', 'TRƯỜNG', 
        'SINH', 'VIÊN', 'GIÁM', 'SÁT', 'ĐẠI', 'HỌC', 'CÔNG', 'NGHỆ', 'KỸ', 'THUẬT', 'MÃ', 
        'SỐ', 'TÊN', 'HỌ', 'ĐỒ', 'ÁN', 'PHẦN', 'MỀM', 'QUẢN', 'LÝ', 'CHƯƠNG', 'TRÌNH', 'KẾT', 'LUẬN'
    }

    # Bắt đầu xây dựng chuỗi bảng kết quả theo định dạng Markdown
    result_md = "### Danh mục các từ viết tắt tìm thấy trong báo cáo:\n\n"
    result_md += "| Từ viết tắt | Cụm từ tiếng Anh đầy đủ | Giải nghĩa tiếng Việt |\n"
    result_md += "|---|---|---|\n"
    
    # Duyệt qua các từ viết tắt đã sắp xếp theo bảng chữ cái tự điển
    for abbrev in sorted(abbreviations, key=lambda x: x.upper()):
        upper_abbrev = abbrev.upper()
        
        # Lọc bỏ các từ tiếng Việt viết hoa không phải là thuật ngữ kỹ thuật
        if upper_abbrev in vietnamese_stopwords and upper_abbrev not in tech_abbrevs:
            continue
            
        desc = tech_abbrevs.get(upper_abbrev, "...")
        english_full = desc
        vietnamese_meaning = ""
        
        # Phân tách cụm tiếng Anh đầy đủ và phần giải nghĩa tiếng Việt từ chuỗi từ điển
        # Ví dụ: "Internet of Things (Internet vạn vật)" -> English: "Internet of Things", Vietnamese: "Internet vạn vật"
        if "(" in desc:
            english_full = desc.split(" (")[0].strip()
            vietnamese_meaning = desc.split(" (")[1].replace(")", "").strip()
            
        result_md += f"| **{abbrev}** | {english_full} | {vietnamese_meaning} |\n"
        
    # Ghi nội dung bảng Markdown ra tệp danh_muc_viet_tat.md
    output_file = 'danh_muc_viet_tat.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(result_md)
        
    print(f"\n✅ Đã quét xong! Hãy mở file {output_file} để xem bảng danh mục từ viết tắt nhé.\n")

if __name__ == "__main__":
    main()

