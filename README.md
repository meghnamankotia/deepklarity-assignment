# Recipe Extractor & Meal Planner

A web application that extracts structured recipe data from blog URLs using AI and generates meal plans.

## Features

- **Recipe Extraction**: Input a recipe blog URL to automatically scrape and extract structured recipe data including title, ingredients, instructions, nutritional info, and more.
- **Meal Planning**: Generate customized meal plans based on extracted recipes.
- **Database Storage**: Persist recipes in PostgreSQL.
- **Web UI**: Simple HTML/JS interface with tabs for extraction and planning.

## Tech Stack

- **Backend**: FastAPI (Python)
- **AI**: LangChain with OpenAI GPT-4.1
- **Database**: PostgreSQL
- **Frontend**: HTML, CSS, JavaScript
- **Scraping**: BeautifulSoup

## Prerequisites

- Python 3.8+
- PostgreSQL
- Git
- Open AI API Key (for Gpt-4.1)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd deepklarity
```

### 2. Set Up Virtual Environment

```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root with the following variables:

```env
# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=deepklarity
DB_USER=postgres
DB_PASSWORD=your_postgres_password

# Open AI API Key
OPENAI_API_KEY=your_open_ai_api_key
```

### 5. Set Up PostgreSQL Database

1. Install PostgreSQL if not already installed
2. Create a database named `deepklarity`
3. Set up a user with password (or use default postgres user)
4. Ensure the database is running on localhost:5432

### 6. Run the Application

#### Start the Backend API

```bash
uvicorn app.api.routes:app --reload
```

The API will be available at `http://localhost:8000`

#### Start the Frontend

```bash
python -m http.server 3000 --directory frontend
```

The frontend will be available at `http://localhost:3000`

### 7. Access the Application

Open your browser and go to `http://localhost:3000`

- **Extract Recipe Tab**: Enter a recipe URL (e.g., `https://www.allrecipes.com/recipe/23891/grilled-cheese-sandwich/`) and click "Extract"
- **View Recipes Tab**: Load recipes by clicking the button

## API Endpoints

- `POST /upload` - Extract recipe from URL
- `GET /recipes` - List all stored recipes
- `POST /meal_plan` - Generate meal plan (not implemented)

## Project Structure

```
deepklarity/
├── app/
│   ├── api/
│   │   └── routes.py          # FastAPI routes
│   ├── db/
│   │   └── repo.py            # Database operations
|   ├── prompts/
|   |   └──recipe_prompt.py    #LLM prompt
│   └── services/
│       ├── extraction.py      # Web scraping logic
|       ├── meal_plan.py       # Not implemented yet
│       └── recipe_item.py     # AI agent for recipe processing
├── frontend/
│   └── index.html             # Web UI
├── sample_data/
|   └── samples.py             # Contains test cases
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables
└── README.md                  # This file
```

## Troubleshooting

### Database Connection Issues

- Ensure PostgreSQL is running
- Check your `.env` database credentials
- Verify the database `deepklarity` exists

### API Key Issues

- Ensure `OPENAI_API_KEY` is set in `.env`
- Check that the key is valid and has quota

### Port Conflicts

- If port 8000 or 3000 is in use, change the port in the commands
