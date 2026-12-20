// The page only collects the answers and asks the backend.
// All the leave and working-day calculations happen in the backend.

const COULD_NOT_REACH = "Could not reach the leave calculator. Please try again.";

const balanceForm = document.getElementById("balance-form");
const balanceAnswer = document.getElementById("balance-answer");
const checkDate = document.getElementById("check-date");
const workingDaysForm = document.getElementById("working-days-form");
const workingDaysAnswer = document.getElementById("working-days-answer");

// Today's date as YYYY-MM-DD, using the date on this computer
function todayText() {
  const now = new Date();
  const month = String(now.getMonth() + 1).padStart(2, "0");
  const day = String(now.getDate()).padStart(2, "0");
  return `${now.getFullYear()}-${month}-${day}`;
}

// "1 day" but "2 days", "0.5 days" and "-1 days"
function daysText(number) {
  return number === 1 ? "1 day" : `${number} days`;
}

// Ask the backend. Returns the answer, or { message } if something went wrong.
async function askBackend(path, values) {
  try {
    const response = await fetch(`${path}?${new URLSearchParams(values)}`);
    const data = await response.json();
    if (!response.ok) {
      return { message: data.detail || COULD_NOT_REACH };
    }
    return data;
  } catch (error) {
    return { message: COULD_NOT_REACH };
  }
}

// Setting defaultValue means Reset also puts today's date back
checkDate.defaultValue = todayText();

balanceForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  balanceAnswer.textContent = "Checking…";
  const answer = await askBackend("/api/balance", {
    start_date: document.getElementById("start-date").value,
    check_date: checkDate.value,
    carried_over: document.getElementById("carried-over").value,
    taken: document.getElementById("taken").value,
  });
  if (answer.message) {
    balanceAnswer.textContent = answer.message;
  } else {
    balanceAnswer.textContent = `Leave balance: ${daysText(answer.balance)}`;
  }
});

balanceForm.addEventListener("reset", () => {
  balanceAnswer.textContent = "";
});

workingDaysForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  workingDaysAnswer.textContent = "Counting…";
  const answer = await askBackend("/api/working-days", {
    first_day: document.getElementById("first-day").value,
    last_day: document.getElementById("last-day").value,
  });
  if (answer.message) {
    workingDaysAnswer.textContent = answer.message;
  } else {
    workingDaysAnswer.textContent = `Working days: ${answer.working_days}`;
  }
});
