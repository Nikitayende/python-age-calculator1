from datetime import date

print("===== Age Calculator =====")

name = input("Enter Your Name: ")

birth_day = int(input("Enter Birth Day (DD): "))
birth_month = int(input("Enter Birth Month (MM): "))
birth_year = int(input("Enter Birth Year (YYYY): "))

today = date.today()

# Validation
if birth_year > today.year:
    print("Invalid Birth Year")

else:
    years = today.year - birth_year
    months = today.month - birth_month
    days = today.day - birth_day

    # Adjust days
    if days < 0:
        months -= 1
        days += 30

    # Adjust months
    if months < 0:
        years -= 1
        months += 12

    print("\n===== Result =====")
    print(f"Hello {name}!")
    print(f"You are {years} Years, {months} Months and {days} Days old.")


    