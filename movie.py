# --- Module 1: Global Setup ---
ticket_id = 1
movies = {
    "1": {"name": "Batman v Superman", "time": "9:00 PM", "seats": [[0]*4 for _ in range(4)]},
    "2": {"name": "Endgame", "time": "11:00 AM", "seats": [[0]*4 for _ in range(4)]},
    "3": {"name": "ZSJL", "time": "3:00 PM", "seats": [[0]*4 for _ in range(4)]}
}
row_map = {'A': 0, 'B': 1, 'C': 2, 'D': 3}

# --- Module 2: Helper Functions ---
def is_valid_phone(phone):
    return len(phone) == 10 and phone.isdigit()

def display_seats(seat_map):
    print("\n******* Seats Available *********")
    print("0 - Available | 1 - Taken")
    print("    1 2 3 4")
    rows = ['A', 'B', 'C', 'D']
    for i, row in enumerate(seat_map):
        print(f"{rows[i]}   {' '.join(map(str, row))}")
    print("*********************************")

# --- Module 3 & 4: Logic & File Saving ---
def start_booking():
    print("\nMovies Screening:")
    for key, data in movies.items():
        print(f"{key}. {data['name']} - {data['time']}")
    
    choice = input("Enter Movie ID: ")
    if choice not in movies:
        print("Invalid Movie ID!")
        return

    name = input("Enter Name: ")
    phone = input("Enter 10-digit Phone: ")
    while not is_valid_phone(phone):
        phone = input("Invalid! Try again: ")

    try:
        num = int(input("How many tickets? "))
        display_seats(movies[choice]["seats"])
        
        booked = []
        for i in range(num):
            row_letter = input(f"Seat {i+1} Row (A-D): ").upper()
            col = int(input(f"Seat {i+1} Number (1-4): ")) - 1
            
            if row_letter in row_map and 0 <= col <= 3:
                r_idx = row_map[row_letter]
                if movies[choice]["seats"][r_idx][col] == 0:
                    movies[choice]["seats"][r_idx][col] = 1
                    booked.append(f"{row_letter}{col+1}")
                else:
                    print("Seat taken! Restarting booking for this seat...")
                    # Decrement loop to retry this specific ticket
                    num += 1 
            else:
                print("Invalid seat!")
        
        # Save and Print (Module 4 logic)
        save_and_print(name, phone, choice, booked)
    except ValueError:
        print("Please enter numbers only for seat/ticket counts.")

def save_and_print(name, phone, mid, booked):
    global ticket_id
    receipt = (f"\nTicket ID: {ticket_id}\nName: {name}\nMovie: {movies[mid]['name']}\n"
               f"Seats: {', '.join(booked)}\n-------------------")
    print(receipt)
    with open("details.txt", "a") as f:
        f.write(receipt + "\n")
    ticket_id += 1

def view_records():
    try:
        with open("details.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("No records found.")

# --- THE MAIN LOOP ---
def main():
    while True:
        print("\n=== WELCOME TO BOOKMYSHOW ===")
        print("1. Buy Ticket")
        print("2. View All Bookings")
        print("3. Exit")
        
        cmd = input("Choice: ")
        if cmd == "1":
            start_booking()
        elif cmd == "2":
            view_records()
        elif cmd == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid Choice.")

if __name__ == "__main__":
    main()
