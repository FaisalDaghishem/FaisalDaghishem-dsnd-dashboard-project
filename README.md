# Employee Performance Dashboard

A FastHTML dashboard that reports on employee and team activity from a SQLite database. It also shows a recruitment risk score from a logistic regression model. Built for Udacity's Data Science Nanodegree.

![Dashboard preview](assets/preview.png)

## What it shows

- An employee or team picker
- Cumulative positive and negative events over time
- Predicted recruitment risk. For a team, this is the average risk of its employees.
- Manager notes for the selected employee or team

## Project layout

| Folder | Contents |
| --- | --- |
| `python-package/employee_events/` | Query package (`Employee`, `Team`, `QueryBase`) and the SQLite database |
| `report/` | FastHTML app and its components |
| `assets/` | Trained model (`model.pkl`) |
| `tests/` | pytest checks for the database and the queries |

## Database

```mermaid
erDiagram

  employee {
    INTEGER employee_id
    TEXT first_name
    TEXT last_name
    INTEGER team_id
  }

  employee_events {
    TEXT event_date
    INTEGER employee_id
    INTEGER team_id
    INTEGER positive_events
    INTEGER negative_events
  }

  notes {
    INTEGER employee_id
    INTEGER team_id
    TEXT note
    TEXT note_date
  }

  team {
    INTEGER team_id
    TEXT team_name
    TEXT shift
    TEXT manager_name
  }

  team ||--o{ employee : has
  employee ||--o{ employee_events : logs
  employee ||--o{ notes : receives
```

## Run it

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python report/dashboard.py
```

Then open http://localhost:5001.

## Tests

```bash
pytest tests
```
