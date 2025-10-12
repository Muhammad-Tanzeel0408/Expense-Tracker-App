Expense Tracker Django Frontend - README
=========================================

Overview
--------
This is the frontend part of the Expense Tracker application built using Django. 
It provides the user interface for login, signup, expense management, and dashboard visualization.
The project connects with a Django backend API to fetch and store user expenses.

---------------------------------------------------------
Setup and Installation
---------------------------------------------------------

1. Clone the repository:
   git clone https://github.com/Muneeb19h/Expense-Tracker-Django-frontend.git
   cd Expense-Tracker-Django-frontend

2. Create a virtual environment:
   python -m venv venv
   venv\Scripts\activate     (on Windows)
   source venv/bin/activate    (on macOS/Linux)

3. Install dependencies:
   pip install -r requirements.txt

4. Run database migrations (if applicable):
   python manage.py migrate

5. Run the development server:
   python manage.py runserver

6. Open your browser and go to:
   http://127.0.0.1:8000/ExpApp/

---------------------------------------------------------
Project Structure
---------------------------------------------------------

Expense-Tracker-Django-frontend/
│
├── ExpApp/               # Django app folder (main logic and views)
├── templates/            # HTML templates for pages
├── static/               # CSS, JS, and image files
├── manage.py             # Django management script

---------------------------------------------------------
Author
---------------------------------------------------------
Developed by Muneeb Rehman
GitHub: https://github.com/Muneeb19h
├── requirements.txt      # List of dependencies
└── README.txt            # Project information file
