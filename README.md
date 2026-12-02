📊 Booklytics – Live Website Analytics Dashboard

Booklytics is a web-based analytics dashboard that scrapes book information from a practice website and presents useful insights through interactive charts and tables.

🚀 Features

- Web scraping using Python, Requests and BeautifulSoup
- Scrapes data from multiple website pages
- Stores book details in an SQLite database
- Analyzes pricing, ratings and availability using Pandas
- Flask REST APIs for fetching data
- Interactive dashboard with Chart.js
- Search books by title
- Filter books by rating
- Sort books by price

🛠️ Technologies Used

- Backend: Python, Flask
- Web Scraping: Requests, BeautifulSoup
- Database: SQLite
- Data Analysis: Pandas
- Frontend: HTML, CSS, JavaScript
- Visualization: Chart.js

📁 Project Structure


Live_Website_Analytics/
│
├── scraper.py
├── database.py
├── analytics.py
├── app.py
├── books.db
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── app.js


⚙️ Installation & Setup

1. Clone the repository


git clone YOUR_GITHUB_REPOSITORY_URL
cd Live_Website_Analytics


2. Create a virtual environment


python -m venv venv


3. Activate the environment

Windows:


venv\Scripts\activate


4. Install dependencies


pip install flask requests beautifulsoup4 pandas


5. Run the web scraper


python scraper.py


6. Run the Flask application


python app.py

7. Open the dashboard

Visit:


http://127.0.0.1:5000/


📈 Dashboard Insights

The dashboard displays:
- Total number of books
- Average book price
- Highest book price
- In-stock books
- Price comparison chart
- Rating distribution chart
- Searchable and filterable book collection

📚 Data Source

Data is collected from [Books to Scrape](https://books.toscrape.com/), a fictional practice website designed for web scraping exercises. This project is developed for educational and learning purposes.

👩‍💻 Author

Developed as a learning project to practice Python web scraping, database management, data analysis, REST APIs and frontend development.

👩‍💻Developed By
UNNATI RASTOGI (MCA SYUDENT)
