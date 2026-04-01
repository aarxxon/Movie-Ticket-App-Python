🎬 Movie Ticket Booking System (CLI)
====================================

Welcome to the **BookMyShow CLI**, a lightweight, terminal-based application for managing movie reservations. This system handles everything from seat visualization to persistent record storage.

🚀 Features
-----------

-   **Interactive Seat Map:** Visual representation of available (`0`) vs. taken (`1`) seats in a 4x4 grid.

-   **Validation Logic:** Built-in checks for 10-digit phone numbers and seat availability.

-   **Persistent Storage:** Automatically generates and appends all bookings to a `details.txt` file.

-   **Modular Design:** Codebase is split into logical segments (Setup, Helpers, Logic, and UI).

* * * * *

🛠️ Project Structure
---------------------

The script is organized into four distinct modules to ensure maintainability:

| Module | Purpose |
| --- | --- |
| **Module 1: Global Setup** | Initializes the movie catalog (`Batman v Superman`, `Endgame`, `ZSJL`) and seat maps. |
| **Module 2: Helpers** | Contains utility functions for regex-like phone validation and seat grid rendering. |
| **Module 3: Logic** | Handles the core booking workflow, including seat selection and collision detection. |
| **Module 4: File Saving** | Manages the generation of unique Ticket IDs and file I/O operations. |

Export to Sheets

* * * * *

💻 How to Run
-------------

1.  **Prerequisites:** Ensure you have [Python 3.x](https://www.python.org/downloads/) installed.

2.  **Clone/Copy:** Save the `movie.py` file to your local machine.

3.  **Execute:**

    Bash

    ```
    python movie.py

    ```

* * * * *

🎟️ User Workflow
-----------------

1.  **Select a Movie:** Choose from the currently screening blockbusters.

2.  **Enter Details:** Provide your name and a valid 10-digit phone number.

3.  **Pick Your Seat:** * Rows are labeled **A through D**.

    -   Columns are numbered **1 through 4**.

    -   If you pick a "Taken" seat, the system will allow you to retry.

4.  **Get Your Receipt:** A digital receipt is printed to the console and saved for posterity.

* * * * *

📂 Data Storage
---------------

The system generates a `details.txt` file in the same directory. Each entry follows this format:

> **Ticket ID:** 1
> ----------------
>
> **Name:** John Doe
>
> **Movie:** Endgame
>
> **Seats:** A1, A2

* * * * *

📝 Note on Scalability
----------------------

The current seat map is a 4×4 matrix. To increase capacity, simply modify the `range(4)` parameters and the `row_map` dictionary in **Module 1**.

**Happy Coding!** 🍿
