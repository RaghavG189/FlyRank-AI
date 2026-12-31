# Background Job


## What this assignment is about
This assignment has endpoints which call inngest functions that perform background work. The goal of this assignment is to see exactly how a user request returns an immediate response and does work in the background which then returns the final output.

## How to run
Type ``uvicorn src.main:app --reload`` in the root directory terminal and then click on the URL where it is running - Ex. http://127.0.0.1:8000
You can run the endpoints using swagger UI or curl.exe commands

Then type ``npx inngest-cli@latest dev -u http://localhost:8000/api/inngest``
This will launch the inngest dev server where you can watch the status and ouput of the inngest functions

## Table of endpoints

| Method | Endpoint | Input | Description |
| --- | --- | --- | --- |
| `GET` | `/health` | None | Returns `200` with `{"status": "ok"}`. |
| `POST` | `/reports` | JSON body: `{"topic": "example"}` | Creates a report with status `pending`, sends a `report/requested` event, and returns `202` with the report's ID, topic, and status. |
| `GET` | `/reports/{report_id}` | Integer report ID in the path | Returns the report and its current status, or `404` if the report does not exist. |

The Inngest SDK is also mounted at `/api/inngest` so the Inngest server can register and invoke the background functions.

## Inngest functions

| Python function | Inngest function ID | Trigger | Description |
| --- | --- | --- | --- |
| `say_hello` | `say_hello` | Event: `test/hello` | Logs the event, waits 5 seconds, and returns `Hello from the background!`. |
| `make_report` | `make_report` | Event: `report/requested` | Waits 8 seconds to simulate slow work, then marks the report as `done`. A topic of `fail` (ignoring case and surrounding whitespace) raises an error. Configured with `retries=2`; after retries are exhausted, the `failed_report` callback marks the report as `failed`. |
| `log_reports` | `heartbeat` | Cron: `* * * * *` (every minute) | Counts reports with status `pending`, `done`, and `failed`, then logs and returns the summary. |


## Which input needs a retry
When passing input to an endpoint, the word "fail" or a hiccup will result in inngest function retries up to 3 times. This is different then missing input and invalid input. Missing input will throw a 400 while invalid input will throw a 402. Missing and invalid inputs do not result in retries, only a mistake will.


## Cron Tab Jobs
cron expression: 0 8 * * * Will run this everyday at 8:00
cron expression: 0 22 * * 7 Will run every Sunday at 22:00


## Output Screenshots
Calling POST endpoint:
<img width="1547" height="570" alt="Screenshot 2026-12-31 160044" src="https://github.com/user-attachments/assets/c994a14a-1658-4678-b96b-9f4a44109a96" />

Getting report 1 Before:
<img width="1504" height="575" alt="Screenshot 2026-12-31 160139" src="https://github.com/user-attachments/assets/21562cfe-0fa6-4f8d-a108-f816258b939b" />

Getting report 1 After:
<img width="1591" height="533" alt="Screenshot 2026-12-31 160158" src="https://github.com/user-attachments/assets/06f93b53-13c8-4f57-99ef-b6b463dff369" />

Inngest Dev Server Runs:
<img width="1483" height="234" alt="Screenshot 2026-12-31 160219" src="https://github.com/user-attachments/assets/f9763502-be39-435b-a0f1-6771cc3f6d4e" />



