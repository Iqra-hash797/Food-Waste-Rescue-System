# Food Waste Rescue System

A beginner-friendly Django project for sharing surplus food with people who need it.

## Features
- Register and log in
- Add a food donation with quantity, pickup address and description
- Browse and search available donations
- Claim a donation
- Donors can delete their own donations
- Simple dashboard

## Run the project

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment:

   Windows:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install Django:
   ```
   pip install -r requirements.txt
   ```

5. Create the database:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

6. Start the website:
   ```
   python manage.py runserver
   ```

7. Open http://127.0.0.1:8000/ in your browser.

## Notes
- Pickup address is entered manually by the donor. This project does not use GPS or live location tracking.
- The first registered user can use the website immediately; no admin account is required.
- To create an admin account, run `python manage.py createsuperuser` and visit `/admin/`.
