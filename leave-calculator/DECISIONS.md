# Decision log

| Date | Decision | Why | What else we considered |
|---|---|---|---|
| 12 Jan | A Python backend with FastAPI and a plain HTML and JavaScript page, live on Vercel's free Hobby plan | The leave calculation was already in Python. FastAPI gives a test page at `/docs`. A plain page needs no build step, and Vercel runs both from the GitHub repository | An app builder such as Lovable; Streamlit; Flask |
| 12 Jan | No database | Every answer is worked out from what the person types in, so there's nothing to keep, and no personal data is stored | A CSV file or a database of everyone's leave |
| 14 Jan | The backend uses `leave_calculator.py`, and the page does no calculation of its own | The page, the backend, the script and the test cases must always give the same answer | The leave rules written again in the page's JavaScript |
| 21 Jan | Bank holidays come from the GOV.UK API, for England and Wales only, and the backend fetches them | It's the official source, free and needs no key. One list keeps the first version simple. Fetching in the backend means the page does no counting | A list of dates typed into the code; all three UK lists with a choice on the page |
