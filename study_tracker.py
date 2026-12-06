
import csv
import os


CSV_FILE = "study_log.csv"


class StudySession:
    def __init__(self, date, day, subject, hours):
        self.date = date
        self.day = day
        self.subject = subject
        self.hours = hours


def add_session():
    print("\n===== ADD STUDY SESSION =====")

    date = input("Enter date (YYYY-MM-DD): ")
    day = input("Enter day: ")
    subject = input("Enter subject: ")

    try:
        hours = float(input("Enter study hours: "))

        if hours <= 0:
            print("Study hours must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number of hours.")
        return

    session = StudySession(date, day, subject, hours)

    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(CSV_FILE) == 0:
            writer.writerow(["Date", "Day", "Subject", "Hours"])

        writer.writerow([
            session.date,
            session.day,
            session.subject,
            session.hours
        ])

    print("Study session saved successfully!")


def view_sessions():
    print("\n===== SAVED STUDY SESSIONS =====")

    if not os.path.exists(CSV_FILE):
        print("No study sessions found.")
        return

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader, None)

        found = False

        for row in reader:
            if row:
                print(
                    f"Date: {row[0]} | Day: {row[1]} | "
                    f"Subject: {row[2]} | Hours: {row[3]}"
                )
                found = True

        if not found:
            print("No study sessions found.")


def show_summary():
    print("\n===== STUDY TIME SUMMARY =====")

    if not os.path.exists(CSV_FILE):
        print("No study sessions found.")
        return

    import pandas as pd

    df = pd.read_csv(CSV_FILE)

    if df.empty:
        print("No study sessions found.")
        return

    total_hours = df["Hours"].sum()
    average_hours = df["Hours"].mean()

    print(f"Total Study Hours: {total_hours:.2f}")
    print(f"Average Study Hours: {average_hours:.2f}")

    print("\nSubject-wise Study Hours:")
    print(df.groupby("Subject")["Hours"].sum())


def display_charts():
    import pandas as pd
    import matplotlib.pyplot as plt

    print("\n===== STUDY TIME CHARTS =====")

    if not os.path.exists(CSV_FILE):
        print("No study sessions found.")
        return

    df = pd.read_csv(CSV_FILE)

    if df.empty:
        print("No study data available.")
        return

    # Subject-wise Bar Chart
    subject_hours = df.groupby("Subject")["Hours"].sum()

    plt.figure()
    subject_hours.plot(kind="bar", title="Subject-wise Study Hours")
    plt.xlabel("Subject")
    plt.ylabel("Hours")
    plt.tight_layout()
    plt.savefig("subjectbarchart.png")
    plt.show()
    plt.close()

    # Daily Line Chart
    daily_hours = df.groupby("Date")["Hours"].sum()

    plt.figure()
    daily_hours.plot(kind="line", marker="o", title="Daily Study Hours")
    plt.xlabel("Date")
    plt.ylabel("Hours")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("dailylinechart.png")
    plt.show()
    plt.close()


def show_menu():
    print("\n===== WEEKLY STUDY TIME TRACKER =====")
    print("1. Add Study Session")
    print("2. View Saved Sessions")
    print("3. Show Study Summary")
    print("4. Display Charts")
    print("5. Exit")


def main():
    while True:
        show_menu()

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker!")
            break
        else:
            print("Invalid choice! Please enter 1-5.")


if __name__ == "__main__":
    main()
