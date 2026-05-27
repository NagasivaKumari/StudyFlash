## 1. How to run

To run the StudyFlash application:

* Python version: Python 3.8 or higher is required
* Install dependencies: `pip install -r requirements.txt`
* Run the application: `python app.py`
* Open your browser and navigate to: http://127.0.0.1:5000

The application will automatically create the SQLite database (flashcards.db) on first run.

## 2. Stack choice

I chose Flask with SQLite because the project required persistence, fast setup, and easy local execution on a fresh machine. Flask is lightweight and simple for a CRUD application, while SQLite avoids external database setup.

A worse choice for this task would have been a complex frontend stack like React with a separate backend because it would increase setup complexity and dependency issues without adding much value for a small assessment project.

## 3. Edge case

The app prevents users from creating flashcards with empty question or answer fields.

File: app.py
Lines: 42-48

Without this validation, empty flashcards would be stored in the database and displayed in the UI, reducing usability and causing meaningless entries. The validation checks both question and answer fields before allowing database insertion, ensuring data quality from the start.

## 4. AI usage

I used GitHub Copilot to:
- understand Flask routing structure,
- generate an initial SQLite table setup,
- improve HTML form structure.

I modified the AI-generated database insertion logic because the original version did not validate empty inputs properly. I added manual validation before database insertion to prevent blank flashcards.

## 5. Honest gap

The weakest part of my submission is the frontend design. The UI is functional but visually basic.

With another day, I would improve responsiveness and add filtering/sorting options for flashcards to improve usability. I would also consider adding a search feature to make it easier to find specific flashcards in large collections.