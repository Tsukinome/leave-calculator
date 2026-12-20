import json
import math
import os
from datetime import timedelta
from pathlib import Path
from urllib.request import urlopen

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from leave_calculator import leave_balance, parse_date

BANK_HOLIDAYS_URL = "https://www.gov.uk/bank-holidays.json"
PUBLIC_FOLDER = Path(__file__).parent / "public"

app = FastAPI(title="Leave calculator")

# Bank holiday dates are kept here after the first time GOV.UK answers,
# so the backend doesn't ask GOV.UK again for every request.
bank_holidays = set()


def read_date(text, name):
    """Turn text like 2027-12-31 into a date, or give a clear message if it isn't one."""
    try:
        return parse_date(text)
    except ValueError:
        raise HTTPException(status_code=400, detail=f"The {name} must be a real date written as YYYY-MM-DD.")


def read_days(text, name):
    """Turn text like 2 or 2.5 into a number of days, or give a clear message if it isn't one."""
    try:
        days = float(text)
    except ValueError:
        days = None
    # Python also accepts "nan" and "inf" as numbers, so turn those away too
    if days is None or not math.isfinite(days):
        raise HTTPException(status_code=400, detail=f"The {name} must be a number, for example 2 or 2.5.")
    return days


def get_bank_holidays():
    """Return the England and Wales bank holidays from GOV.UK."""
    if not bank_holidays:
        with urlopen(BANK_HOLIDAYS_URL, timeout=5) as response:
            data = json.load(response)
        dates = {parse_date(event["date"]) for event in data["england-and-wales"]["events"]}
        bank_holidays.update(dates)
    return bank_holidays


def count_working_days(first_day, last_day, holidays):
    """Count Monday to Friday from first_day to last_day, both included, skipping bank holidays."""
    count = 0
    day = first_day
    while day <= last_day:
        if day.weekday() < 5 and day not in holidays:  # Monday is 0, Friday is 4
            count += 1
        day += timedelta(days=1)
    return count


@app.get("/api/balance")
def balance(start_date: str, check_date: str, carried_over: str, taken: str):
    start = read_date(start_date, "start date")
    check = read_date(check_date, "date to check")
    carried = read_days(carried_over, "days carried over")
    days_taken = read_days(taken, "days taken")
    try:
        result = leave_balance(start, check, carried, days_taken)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    # Show 28 rather than 28.0, but keep half days such as 12.5
    if result == int(result):
        result = int(result)
    return {"balance": result}


@app.get("/api/working-days")
def working_days(first_day: str, last_day: str):
    first = read_date(first_day, "first day of leave")
    last = read_date(last_day, "last day of leave")
    if last < first:
        raise HTTPException(status_code=400, detail="The last day of leave is before the first day.")
    try:
        holidays = get_bank_holidays()
    except (OSError, ValueError, KeyError):
        # OSError: no connection or no answer in time. ValueError or KeyError: an answer we can't read.
        raise HTTPException(status_code=503, detail="Could not get the bank holidays from GOV.UK. Please try again later.")
    first_year = min(holidays).year
    last_year = max(holidays).year
    if first.year < first_year or last.year > last_year:
        raise HTTPException(
            status_code=400,
            detail=f"GOV.UK only lists bank holidays from {first_year} to {last_year}. Choose dates in those years.",
        )
    return {"working_days": count_working_days(first, last, holidays)}


# On Vercel, the files in public/ are served automatically, so the app only serves
# them itself when it runs on your computer. This comes last so /api and /docs still work.
if not os.environ.get("VERCEL"):
    app.mount("/", StaticFiles(directory=PUBLIC_FOLDER, html=True), name="page")
