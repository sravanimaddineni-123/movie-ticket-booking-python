movies = {
    "1": "Harahara Veeramallu",
    "2": "Kingdom",
    "3": "Bhairavam",
    "4": "KGF"
}

cities = {
    "1": "Tirupati",
    "2": "Pileru",
    "3": "Bangalore"
}

theaters = {
    "Tirupati": [
        "NVR Jayashyam Cinema Hall",
        "NVR Sandhya Cinema Hall",
        "S V Cineplex"
    ],
    "Pileru": [
        "SV Mahal",
        "GV Cinemas (Ajantha Theater)"
    ],
    "Bangalore": [
        "PVR Orion Mall",
        "PVR Vega City",
        "PVR Phoenix Mall"
    ]
}

show_timings = ["10:00 AM", "1:00 PM", "4:00 PM", "7:00 PM"]

bookings = []


def display_options(options):
    for key, value in options.items():
        print(f"{key}. {value}")


def select_movie():
    print("\n🎬 Available Movies:")
    display_options(movies)
    choice = input("Enter movie number: ")
    return movies.get(choice)


def select_city():
    print("\n🏙️ Available Cities:")
    display_options(cities)
    choice = input("Enter city number: ")
    return cities.get(choice)


def select_theater(city):
    print(f"\n🏢 Available Theaters in {city}:")
    for i, theater in enumerate(theaters[city], start=1):
        print(f"{i}. {theater}")

    try:
        choice = int(input("Enter theater number: "))
        return theaters[city][choice - 1]
    except (ValueError, IndexError):
        print("❌ Invalid theater selection.")
        return None


def select_timing():
    print("\n🕒 Available Show Timings:")
    for i, timing in enumerate(show_timings, start=1):
        print(f"{i}. {timing}")

    try:
        choice = int(input("Enter timing number: "))
        return show_timings[choice - 1]
    except (ValueError, IndexError):
        print("❌ Invalid timing selection.")
        return None


def book_tickets():
    print("\n📖 Booking Tickets...")
    name = input("Enter your name: ")

    movie = select_movie()
    if not movie:
        print("❌ Invalid movie.")
        return

    city = select_city()
    if not city:
        print("❌ Invalid city.")
        return

    theater = select_theater(city)
    if not theater:
        return

    timing = select_timing()
    if not timing:
        return

    try:
        seats = int(input("🎟️ Enter number of seats: "))
        if seats <= 0:
            print("❌ Seats must be greater than zero.")
            return
    except ValueError:
        print("❌ Invalid seat number.")
        return

    booking = {
        "Name": name,
        "Movie": movie,
        "City": city,
        "Theater": theater,
        "Timing": timing,
        "Seats": seats
    }

    bookings.append(booking)

    print("\n" + "=" * 45)
    print(" ✅ BOOKING CONFIRMED ")
    print("=" * 45)
    for key, value in booking.items():
        print(f"{key}: {value}")

    print("\n🎉 Your tickets are booked! Enjoy your show 🍿🎬")
    print("=" * 45)


# View all bookings
def view_bookings():
    if not bookings:
        print("\n📄 No bookings yet.")
        return

    print("\n📄 Booking History:")
    for i, booking in enumerate(bookings, start=1):
        print(f"\nBooking {i}")
        for key, value in booking.items():
            print(f"{key}: {value}")


def main_menu():
    while True:
        print("\n==== 🎟️ Online Movie Ticket Booking System ====")
        print("1. Book Tickets")
        print("2. View Bookings")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_tickets()
        elif choice == "2":
            view_bookings()
        elif choice == "3":
            print("\n👋 Thank you for using the Movie Ticket Booking System!")
            break
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main_menu()

