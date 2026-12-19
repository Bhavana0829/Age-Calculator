
from datetime import date

def calculate_age(dob):
    today = date.today()

    if dob > today:
        raise ValueError("Date of birth cannot be in the future!")

    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        months -= 1

        # Get the number of days in the previous month
        if today.month == 1:
            previous_month = 12
            previous_year = today.year - 1
        else:
            previous_month = today.month - 1
            previous_year = today.year

        days += (date(previous_year, previous_month + 1, 1)
                 - date(previous_year, previous_month, 1)).days

    if months < 0:
        years -= 1
        months += 12

    return years, months, days


def main():
    print("\n===== AGE CALCULATOR =====")

    try:
        dob_input = input("Enter your DOB (YYYY-MM-DD): ")

        dob = date.fromisoformat(dob_input)

        years, months, days = calculate_age(dob)

        print("\n===== YOUR AGE =====")
        print(f"Years  : {years}")
        print(f"Months : {months}")
        print(f"Days   : {days}")

    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
