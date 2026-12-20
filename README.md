# Leave calculator

A small web app that works out an employee's annual leave balance and counts the working days in a stretch of leave. It's the example project from Module 3 of the AI Automation course, as it looks at the end of Sprint 3. It uses made-up data only.

- `leave-calculator/leave_calculator.py`: the leave calculation, which follows the leave-policy skill in `.agents/skills/leave-policy/`
- `leave-calculator/app.py`: the FastAPI backend, with `/api/balance` and `/api/working-days`
- `leave-calculator/public/`: the web page. It asks the backend for every answer and does no calculation of its own.
- `leave-calculator/run_tests.py` and `test_cases.md`: the table of test cases
- `leave-calculator/plans/`, `checklist.md`, `USER_GUIDE.md` and `DECISIONS.md`: the saved plan, the checklist, the user guide and the decision log

## Run it in a Codespace or on your computer

You need Python 3.12 or later.

```bash
cd leave-calculator
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open <http://127.0.0.1:8000> for the page and <http://127.0.0.1:8000/docs> for FastAPI's test page. In a Codespace, open the **Ports** tab and select **Open in Browser** on port 8000 instead.

To run the table of test cases, from the top folder: `python leave-calculator/run_tests.py`

## Put it live on Vercel

Vercel runs the backend and serves the page from one project, with no settings file. The free Hobby plan is for personal or non-commercial use, which suits a course prototype with made-up data.

1. Commit and sync the project to GitHub. Keep the repository under your own GitHub account: on the Hobby plan, Vercel can't deploy a private repository that belongs to a GitHub organisation.
2. Go to [vercel.com/signup](https://vercel.com/signup), choose the Hobby plan, and continue with GitHub.
3. Go to [vercel.com/new](https://vercel.com/new) and select **Import** next to your repository. If it isn't listed, select **Adjust GitHub App Permissions** and give Vercel access to it.
4. On the next screen, set **Root Directory** to `leave-calculator`. **Framework Preset** should then show **FastAPI**. Leave the other settings as they are: the app needs no environment variables.
5. Select **Deploy** and wait for the build to finish.
6. Open the project's domain, which ends in `.vercel.app`, and check one known answer: 1 January 2020, 31 December 2027, 8 carried over and 0 taken gives 28. Share that domain. Links to single deployments ask visitors to log in to Vercel.

From then on, each push to `main` updates the live app, and each push to another branch gets its own preview link.

**Why there's no `vercel.json`:** Vercel finds `app.py` in the Root Directory, installs `requirements.txt`, uses Python 3.12 by default, and serves the files in `public/` itself. So `app.py` only serves `public/` when it isn't running on Vercel.

Vercel's docs:

- [Deploy a FastAPI app on Vercel](https://vercel.com/docs/frameworks/backend/fastapi): entrypoint file names, the `public/` folder
- [Python runtime](https://vercel.com/docs/functions/runtimes/python) and [Python version](https://vercel.com/docs/functions/runtimes/python/python-version)
- [Deploying Git repositories](https://vercel.com/docs/git) and [Vercel for GitHub](https://vercel.com/docs/git/vercel-for-github): importing a repository, Hobby and organisation repositories
- [Root Directory](https://vercel.com/docs/builds/configure-a-build#root-directory)
- [Hobby plan](https://vercel.com/docs/plans/hobby), [Terms of Service](https://vercel.com/legal/terms) (Hobby is for personal or non-commercial use) and [Deployment Protection](https://vercel.com/docs/deployment-protection)
