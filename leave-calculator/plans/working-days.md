# Plan: count leave in working days

Brief: add a working-days counter to the leave calculator, for employees who want to know how many days of leave a request will use.

## What it must do

- The page gets a second section, **Working days**, with two date inputs, **First day of leave** and **Last day of leave**, and a **Count working days** button. Enter in either input does the same as the button.
- The backend, `app.py`, gets a new endpoint: `GET /api/working-days?first_day=YYYY-MM-DD&last_day=YYYY-MM-DD`. It gives back `{"working_days": n}`.
- It counts Monday to Friday from the first day to the last day, both included, and leaves out the bank holidays in England and Wales.
- The backend gets the bank holidays from GOV.UK's API, `https://www.gov.uk/bank-holidays.json`, as `bank_holidays.py` does. It waits at most 5 seconds for an answer, and keeps the dates in memory so it doesn't ask GOV.UK again for every request.
- Instead of a number, the backend gives a clear message (HTTP 400, or 503 when GOV.UK can't be reached), and the page shows it:
  - last day before the first day: "The last day of leave is before the first day."
  - a date that isn't real: "The first day of leave must be a real date written as YYYY-MM-DD." (or "last day of leave")
  - GOV.UK can't be reached: "Could not get the bank holidays from GOV.UK. Please try again later."
  - dates outside the years GOV.UK lists: "GOV.UK only lists bank holidays from 2021 to 2029. Choose dates in those years." The years come from GOV.UK's own list, so they move on when GOV.UK adds a year.
- The page does no counting of its own: it only sends the two dates and shows the answer.

Question from planning: what should happen for dates after the last year GOV.UK lists? Answer: say so, rather than give a count that leaves out the bank holidays.

## Out of scope

- Half days.
- Bank holidays in Scotland or Northern Ireland.
- Any change to `leave_calculator.py`.
- Booking leave, or taking the working days off the leave balance.

## How to check it

GOV.UK's live data, checked on 19 December 2026, lists England and Wales bank holidays from 2021 to 2029. In December 2027, Christmas Day and Boxing Day fall on a Saturday and a Sunday, so the bank holidays move to Monday 27 and Tuesday 28 December ("Christmas Day" and "Boxing Day", both marked "Substitute day").

| # | First day | Last day | Expected | Why it's there |
|---|---|---|---|---|
| 1 | 2027-12-20 | 2027-12-31 | 8 | Two weeks of 5 weekdays, minus the bank holidays on 27 and 28 December |
| 2 | 2027-12-04 | 2027-12-05 | 0 | A Saturday and a Sunday |
| 3 | 2027-12-31 | 2027-12-20 | The last day of leave is before the first day. | Last day before the first day |
| 4 | 2027-06-07 | 2027-06-11 | 5 | Monday to Friday with no bank holiday |
| 5 | 2027-03-22 | 2027-04-02 | 8 | Easter: Good Friday 26 March and Easter Monday 29 March |
| 6 | 2027-05-03 | 2027-05-03 | 0 | One day, and it's the early May bank holiday |
| 7 | 2027-06-02 | 2027-06-02 | 1 | One working day, a Wednesday |
| 8 | 2035-01-01 | 2035-01-31 | GOV.UK only lists bank holidays from 2021 to 2029. Choose dates in those years. | Past the years GOV.UK lists |

Also: `leave-calculator/run_tests.py` still passes every row, and the leave balance section works as before.

## Steps

1. [x] In `app.py`, add a function that gets the England and Wales bank holidays from GOV.UK, waits at most 5 seconds, and keeps them in memory.
2. [x] In `app.py`, add a function that counts Monday to Friday between two dates, both included, leaving out bank holidays.
3. [x] In `app.py`, add the `/api/working-days` endpoint, with the messages above.
4. [x] In `public/index.html`, add the **Working days** section: two date inputs with labels, a button, and an answer area that screen readers read out.
5. [x] In `public/app.js`, send the two dates to `/api/working-days` and show the count or the backend's message.
6. [x] Start the app and try every check in "How to check it". Run `leave-calculator/run_tests.py`.
7. [x] Go through `checklist.md` and paste the report into the pull request.
