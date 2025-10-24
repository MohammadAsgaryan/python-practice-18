def skyline(*args):
    """تابعی که بلندترین ساختمان (بیشترین عدد) را از بین ورودی‌ها پیدا می‌کند."""
    if not args:  # اگر هیچ عددی وارد نشد
        return 0
    return max(args)  # بیشترین مقدار را برمی‌گرداند


while True:
    user_input = input("ارتفاع ساختمان‌ها را با فاصله وارد کن (برای خروج بنویس exit): ")
    
    if user_input.lower() == "exit":
        print("برنامه تمام شد 👋")
        break

    try:
        # جدا کردن و تبدیل ورودی‌ها به عدد صحیح
        heights = [int(x) for x in user_input.split()]
    except ValueError:
        print("ورودی نامعتبر! لطفاً فقط عدد وارد کن.")
        continue

    # ارسال مقادیر به تابع با استفاده از unpacking
    tallest = skyline(*heights)
    print(f"بلندترین ساختمان: {tallest}")
