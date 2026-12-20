# AGENTS.md

## Project
- This is the leave calculator project, located in `leave-calculator/`.
- It helps employees calculate leave entitlement and balances.
- The web page uses HTML and JavaScript.
- The backend uses Python with FastAPI.
- There is no database.
- The live version runs on Vercel's Hobby plan, with `leave-calculator` as the Root Directory.
- Feature plans are saved in `leave-calculator/plans/`.

## Rules
- Use UK English in code, documentation, and user-facing text.
- Never put real personal data in the code or test fixtures.
- Follow the leave-policy skill exactly.
- Do not change `leave_calculator.py` unless the user explicitly asks.
- Before you say a task on the leave calculator is done, go through `leave-calculator/checklist.md` and report each item as passed or failed, with how you checked it.
- Data in this app follows a traffic-light rule. Green: made-up or public data, allowed. Amber: company information that is not about people, only on tools and hosts the company has approved, and only after my manager agrees. Red: personal data, customer data, health data, financial details, passwords and keys, never. If a request would add amber or red data, stop and tell me before you do anything.
