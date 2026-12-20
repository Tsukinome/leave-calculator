from datetime import date, datetime

ANNUAL_LEAVE = 25
MAX_CARRY_OVER = 3


def parse_date(text):
    return datetime.strptime(text.strip(), "%Y-%m-%d").date()


def days_in_year(year):
    return 366 if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0 else 365


def leave_built_up(start_date, check_date):
    first_day = max(date(check_date.year, 1, 1), start_date)
    days = (check_date - first_day).days + 1
    raw = ANNUAL_LEAVE * days / days_in_year(check_date.year)
    return round(raw * 2) / 2


def leave_balance(start_date, check_date, carried_over, taken):
    """Return the balance in days, or raise ValueError if the date to check is before the start date."""
    if check_date < start_date:
        raise ValueError("The date to check is before the start date.")
    return leave_built_up(start_date, check_date) + min(carried_over, MAX_CARRY_OVER) - taken


def main():
    start_date = parse_date(input("Start date (YYYY-MM-DD): "))
    check_date = parse_date(input("Date to check (YYYY-MM-DD): "))
    carried_over = float(input("Days carried over from last year: "))
    taken = float(input("Days taken this year: "))
    try:
        balance = leave_balance(start_date, check_date, carried_over, taken)
    except ValueError as error:
        print(error)
        return
    print(f"Leave balance: {balance:g} days")


if __name__ == "__main__":
    main()
