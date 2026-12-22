# بيانات الأفلام
movie_names = ["Inception", "Interstellar", "The Dark Knight"]
movie_prices = [12, 14, 10]
movie_times = [
    ["10:00 AM", "2:30 PM", "7:00 PM"],
    ["11:30 AM", "4:00 PM", "8:30 PM"],
    ["1:00 PM", "5:30 PM", "9:45 PM"]
]

# تجهيز الكراسي: 3 أفلام × 3 مواعيد × 3 صفوف × 4 أعمدة
# O = فاضي ، X = محجوز
seats = []
for m in range(3):
    movie_seats = []
    for t in range(3):
        grid = [
            ["O", "O", "O", "O"],
            ["O", "O", "O", "O"],
            ["O", "O", "O", "O"]
        ]
        movie_seats.append(grid)
    seats.append(movie_seats)

# القائمة الرئيسية
while True:
    print("\n1. View movies")
    print("2. Reserve tickets")
    print("3. Cancel reservation")
    print("4. Admin")
    print("5. Exit")

    choice = input("Your choice: ")

    # 1. عرض الأفلام
    if choice == "1":
        print("\n--- Movies ---")
        for i in range(3):
            print(i + 1, "-", movie_names[i], "| Price:", movie_prices[i], "| Times:", movie_times[i])

    # 2. حجز تذاكر
    elif choice == "2":
        # عرض الأفلام واختيار الفيلم
        print("\n--- Movies ---")
        for i in range(3):
            print(i + 1, "-", movie_names[i], "| Price:", movie_prices[i], "| Times:", movie_times[i])

        while True:
            text = input("Choose movie (1-3): ")
            if text.isdigit() and 1 <= int(text) <= 3:
                m = int(text) - 1
                break
            print("Please enter a number between 1 and 3")

        # عرض المواعيد واختيار الميعاد
        times = movie_times[m]
        for i in range(3):
            print(i + 1, "-", times[i])

        while True:
            text = input("Choose time (1-3): ")
            if text.isdigit() and 1 <= int(text) <= 3:
                t = int(text) - 1
                break
            print("Please enter a number between 1 and 3")

        # عرض الكراسي
        grid = seats[m][t]
        print("\n      Col1 Col2 Col3 Col4")
        for i in range(3):
            print("Row", i + 1, " ", grid[i][0], "  ", grid[i][1], "  ", grid[i][2], "  ", grid[i][3])

        # سؤال المستخدم عن عدد التذاكر
        while True:
            text = input("How many tickets (1-12)? ")
            if text.isdigit() and 1 <= int(text) <= 12:
                count = int(text)
                break
            print("Please enter a number between 1 and 12")

        # حجز كل كرسي
        booked = ""
        for i in range(count):
            print("Seat", i + 1)
            while True:
                while True:
                    text = input("Row (1-3): ")
                    if text.isdigit() and 1 <= int(text) <= 3:
                        r = int(text) - 1
                        break
                    print("Please enter a number between 1 and 3")

                while True:
                    text = input("Column (1-4): ")
                    if text.isdigit() and 1 <= int(text) <= 4:
                        c = int(text) - 1
                        break
                    print("Please enter a number between 1 and 4")

                if grid[r][c] == "X":
                    print("This seat is already booked")
                else:
                    grid[r][c] = "X"
                    if booked != "":
                        booked = booked + ", "
                    booked = booked + "Row " + str(r + 1) + " Col " + str(c + 1)
                    break

        # طباعة الإيصال وحفظه في ملف
        total = count * movie_prices[m]
        receipt = (
            "Movie: " + movie_names[m] +
            "\nTime: " + movie_times[m][t] +
            "\nSeats: " + booked +
            "\nTotal: $" + str(total)
        )
        print("\nBooking confirmed!\n" + receipt)

        file = open("ticket_receipt.txt", "w")
        file.write(receipt)
        file.close()
        print("Receipt saved to ticket_receipt.txt")

    # 3. إلغاء الحجز
    elif choice == "3":
        # اختيار الفيلم
        print("\n--- Movies ---")
        for i in range(3):
            print(i + 1, "-", movie_names[i], "| Price:", movie_prices[i], "| Times:", movie_times[i])

        while True:
            text = input("Choose movie (1-3): ")
            if text.isdigit() and 1 <= int(text) <= 3:
                m = int(text) - 1
                break
            print("Please enter a number between 1 and 3")

        # اختيار الميعاد
        times = movie_times[m]
        for i in range(3):
            print(i + 1, "-", times[i])

        while True:
            text = input("Choose time (1-3): ")
            if text.isdigit() and 1 <= int(text) <= 3:
                t = int(text) - 1
                break
            print("Please enter a number between 1 and 3")

        # عرض الكراسي
        grid = seats[m][t]
        print("\n      Col1 Col2 Col3 Col4")
        for i in range(3):
            print("Row", i + 1, " ", grid[i][0], "  ", grid[i][1], "  ", grid[i][2], "  ", grid[i][3])

        # اختيار الكرسي للإلغاء
        while True:
            text = input("Row to cancel (1-3): ")
            if text.isdigit() and 1 <= int(text) <= 3:
                r = int(text) - 1
                break
            print("Please enter a number between 1 and 3")

        while True:
            text = input("Column to cancel (1-4): ")
            if text.isdigit() and 1 <= int(text) <= 4:
                c = int(text) - 1
                break
            print("Please enter a number between 1 and 4")

        if grid[r][c] == "X":
            grid[r][c] = "O"
            print("Reservation cancelled")
        else:
            print("This seat is not booked")

    # 4. لوحة الأدمن
    elif choice == "4":
        password = input("Password: ")
        if password != "1234":
            print("Wrong password")
        else:
            tickets = 0
            revenue = 0
            total_seats = 3 * 3 * 3 * 4  # 3 أفلام × 3 مواعيد × 3 صفوف × 4 أعمدة

            for m in range(3):
                for t in range(3):
                    for r in range(3):
                        for c in range(4):
                            if seats[m][t][r][c] == "X":
                                tickets = tickets + 1
                                revenue = revenue + movie_prices[m]

            occupancy = (tickets / total_seats) * 100
            print("\n--- Admin Dashboard ---")
            print("Tickets sold:", tickets)
            print("Revenue: $", revenue)
            print("Occupancy:", round(occupancy, 1), "%")

    # 5. الخروج
    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid choice")