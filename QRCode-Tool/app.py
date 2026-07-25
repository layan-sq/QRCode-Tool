import qrcode

def generate_qr():
    print("--- أهلاً بكِ في أداة توليد الـ QR Code ---")
    url = input("الرجاء إدخال الرابط أو النص هنا: ").strip()
    
    if not url:
        print("عذراً، لم تقومي بإدخال أي رابط!")
        return

    # إنشاء الـ QR Code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    # تحويله لصورة
    img = qr.make_image(fill_color="black", back_color="white")
    
    # حفظ الصورة
    file_name = "my_qrcode.png"
    img.save(file_name)
    print(f"تم توليد وحفظ الكود بنجاح باسم: {file_name}")

if __name__ == "__main__":
    generate_qr()