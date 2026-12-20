# Test cases for the leave calculator

| # | Start date | Date to check | Carried over | Taken | Expected | Why it's there | Actual | Pass? |
|---|---|---|---|---|---|---|---|---|
| 1 | 2020-01-01 | 2027-01-01 | 0 | 0 | 0 | Edge: first day of the year | | |
| 2 | 2020-01-01 | 2027-06-30 | 0 | 0 | 12.5 | Normal: mid-year | | |
| 3 | 2020-01-01 | 2027-12-31 | 0 | 0 | 25 | Edge: last day of the year | | |
| 4 | 2027-10-01 | 2027-12-31 | 0 | 0 | 6.5 | Normal: started during the year | | |
| 5 | 2020-01-01 | 2027-01-01 | 8 | 0 | 3 | Edge: more carried over than allowed | | |
| 6 | 2020-01-01 | 2027-12-31 | 3 | 0 | 28 | Edge: carry-over at the limit | | |
| 7 | 2020-01-01 | 2027-03-01 | 0 | 6 | -2 | Edge: more taken than built up | | |
| 8 | 2020-01-01 | 2028-12-30 | 0 | 0 | 25 | Edge: leap year | | |
| 9 | 2027-10-01 | 2027-09-15 | 0 | 0 | The date to check is before the start date. | Wrong input: date before the start date | | |
