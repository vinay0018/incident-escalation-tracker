# Incident Escalation Tracker

A simple, functional web-based Incident Escalation Tracker built with Flask and PostgreSQL. Designed for a ServiceNow Escalation & Performance team interview demonstration.

## Features
- **Create Incidents**: Simplified form at the top.
- **Incident List**: Displayed at the bottom with details.
- **Update Status**: Change status through a simple interface.
- **Escalate**: Trigger a state machine that increments escalation levels (0 -> 1 -> 2 -> 3/Critical).
- **ServiceNow Alignment**: Uses `sys_id` as the primary key.

## Prerequisites
- **Python 3.x**
- **PostgreSQL** installed locally.

## Setup Instructions

### 1. PostgreSQL Setup (Mac)
If you don't have PostgreSQL installed, you can install it via Homebrew:
```bash
brew install postgresql
brew services start postgresql
```

Create the database:
```bash
createdb incident_db
```

### 2. Project Installation
1. Navigate to the project directory.
2. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 3. Running the Application
Set environment variables (if your PostgreSQL credentials differ from the defaults):
```bash
export DB_USER='vinay.kalakuntla'
export DB_NAME='incident_db'
export DB_HOST='127.0.0.1'
python app.py
```

Start the Flask server:
```bash
python app.py
```
The application will automatically create the necessary tables on first run.

### 4. Access the App
Open your browser and go to:
[http://localhost:5000](http://localhost:5000)

## Demonstration Workflow
1. **Create**: Fill in "INC0001", "Database timeout in production", and set priority to "High". Click "Create Incident".
2. **List**: Observe the incident appears in the table at the bottom.
3. **Update**: Click "Update" on the incident and change the status to "In Progress".
4. **Escalate**: Click "Escalate". The level will change from `Level 0` to `Level 1`. Click it again to see it progress.
5. **Persistence**: Refresh the page to verify that all data is persisted in PostgreSQL.
