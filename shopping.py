
try:
    shopping_items = [
        "شیر\n",
        "نان\n",
        "تخم مرغ\n",
        "پنیر\n",
        "ماست\n"
    ]

    with open("shopping.txt", "w", encoding="utf-8") as file:
        file.writelines(shopping_items)

    with open("shopping.txt", "r", encoding="utf-8") as file:
        content = file.read()

    print("محتوای فایل:")
    print(content)

    if "شیر" in content:
        print("کلمه شیر در لیست خرید وجود دارد.")
    else:
        print("کلمه شیر در لیست خرید وجود ندارد.")

except Exception as error:
    print("خطایی هنگام کار با فایل رخ داده است:", error)
