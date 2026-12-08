# Student Opportunity Tracker

## About the Project
The Student Opportunity Tracker is a Python-based project designed to help students explore and manage learning opportunities.

## Technologies Used
- Python
- Streamlit
- SQLite
- Requests

## Project Features
- Interactive web interface using Streamlit
- API integration using Python Requests
- Secure API key handling using environment variables
- SQLite database connectivity
- CSV file processing and automated daily summary reports

## Project Structure
```text
Student_Opportunity_Tracker_New/
│
├── app.py
├── api_demo.py
├── secure_api_demo.py
├── database.py
├── daily_summary.py
├── learning_app.db
├── requirements.txt
├── README.md
├── .gitignore
├── input/
├── output/
└── logs/
```

## Installation

1. Clone or download this repository.
2. Create a virtual environment:

   `python -m venv .venv`

3. Install dependencies:

   `python -m pip install -r requirements.txt`

4. Run the application:

   `streamlit run app.py`