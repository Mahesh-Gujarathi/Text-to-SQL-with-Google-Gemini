# Text-to-SQL with Google Gemini

An end-to-end app that turns plain English questions into SQL queries using Google Gemini, runs them on a SQLite database, and shows the results in a Streamlit web page.

Instead of writing SQL by hand, you can type something like *"How many students are in the Data Science class?"* and get the answer instantly.

## How It Works

1. You type a question in English in the Streamlit app.
2. The question, along with a prompt describing the database tables, is sent to Google Gemini.
3. Gemini returns the matching SQL query.
4. The query runs on the SQLite database (`student.db`).
5. The generated SQL and the results are displayed on the page.

## Tech Stack

- **Python 3**
- **Streamlit** for the web interface
- **Google Gemini API** (`google-generativeai`) for text-to-SQL conversion
- **SQLite** for the database
- **python-dotenv** for managing the API key

## Database Structure

**STUDENT table**

| Column  | Description              |
|---------|--------------------------|
| NAME    | Student name             |
| CLASS   | Class or course name     |
| SECTION | Section                  |
| MARKS   | Marks obtained           |

**Teachers table**

| Column  | Description              |
|---------|--------------------------|
| NAME    | Teacher name             |
| CLASS   | Class taught             |
| SECTION | Section                  |
| AGE     | Teacher's age            |

## Project Structure

```
TexttoSQL/
├── app.py              # Streamlit app (main file)
├── sql.py              # Creates and fills student.db (run once)
├── student.db          # SQLite database
├── requirements.txt    # Python dependencies
├── .env                # Your API key (not uploaded to Git)
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository


git clone https://github.com/Mahesh-Gujarathi/Text-to-SQL-with-Google-Gemini
cd Text-to-SQL-with-Google-Gemini


### 2. Create and activate a virtual environment


python -m venv venv


Windows (Command Prompt):


venv\Scripts\activate


Windows (PowerShell):

venv\Scripts\Activate.ps1

Mac / Linux:


source venv/bin/activate


### 3. Install the dependencies


pip install -r requirements.txt


### 4. Add your Gemini API key

Get a free API key from [Google AI Studio](https://aistudio.google.com/), then create a file named `.env` in the project folder:


GOOGLE_API_KEY=your_api_key_here


Never share this file or upload it to GitHub.

### 5. Create the database

Skip this step if `student.db` is already in the folder.


python sql.py


### 6. Run the app


streamlit run app.py


The app opens in your browser at `http://localhost:8501`.

## Example Questions

- How many entries of records are present?
- Tell me all the students studying in Data Science class.
- Which student has the highest marks?
- Show the average marks for each class.
- List all teachers older than 40.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `404 model is not found` | Google retires old Gemini models. Change the model name in `app.py` to a current one, for example `gemini-3.5-flash-lite`. |
| `streamlit is not recognized` | Activate the virtual environment and run `pip install -r requirements.txt`, or use `python -m streamlit run app.py`. |
| PowerShell blocks activation | Run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`, or use Command Prompt. |
| App keeps loading with no output | Check the terminal for errors such as quota limits (429). Make sure `student.db` exists. |
| SQL syntax error | The model may have wrapped the SQL in code fences. The app already removes them, but check the generated SQL shown on the page. |

## Notes

- The Gemini model may occasionally generate an incorrect query. Always check the SQL shown on the page.
- This project is for learning. Do not connect it to a production database, since AI-generated queries could modify or delete data.

## Acknowledgements

Built while following a tutorial on end-to-end Text-to-SQL apps with Google Gemini.

## Author

Mahesh Gujarathi