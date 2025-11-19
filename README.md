Django Fitness Tracker

A comprehensive fitness tracking application built with Django. This web app allows users to log their daily food intake, exercise routines, and track their weight progress over time.

Features

User Authentication: Secure Signup and Login system.

Dashboard: Real-time summary of daily calories (In vs. Out).

Food Logging: Database of foods with the ability to add custom items.

Exercise Logging: Track duration and calories burned.

Data Visualization: Interactive weight progress chart using Chart.js.

BMI Calculator: Instant Body Mass Index calculation.

User Privacy: Data is exclusive to the logged-in user.

Installation

Clone the repository:

git clone [https://github.com/YOUR-USERNAME/fitness-tracker.git](https://github.com/YOUR-USERNAME/fitness-tracker.git)
cd fitness-tracker


Create a Virtual Environment:

pip install pipenv 
pipenv install Django
pipenv shell


Install Dependencies:

pip install -r requirements.txt


Apply Migrations:

python manage.py migrate


Run the Server:

python manage.py runserver 0.0.0.0:8000
