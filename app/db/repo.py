import os
import psycopg2
from psycopg2.extras import Json, RealDictCursor
from dotenv import load_dotenv
import json
load_dotenv()


def connect_db():
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        return psycopg2.connect(database_url, cursor_factory=psycopg2.extras.RealDictCursor)

    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "deepklarity"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
        cursor_factory=psycopg2.extras.RealDictCursor,
    )

def save_recipe(recipe: dict) -> dict:
    if not isinstance(recipe, dict):
        raise ValueError("Recipe must be a dictionary with url and title.")
    url = recipe.get("url")
    title = recipe.get("title")
    cuisine = recipe.get("cuisine")
    prep_time = recipe.get("prep_time")
    cook_time = recipe.get("cook_time")
    total_time = recipe.get("total_time")
    servings = recipe.get("servings")
    difficulty = recipe.get("difficulty")
    content = recipe.get("content") or recipe.get("raw_content") or ""
    ingredients = recipe.get("ingredients")
    instructions = recipe.get("instructions")
    nutrition_estimate = recipe.get("nutrition_estimate")
    substitutions = recipe.get("substitutions")
    shopping_list = recipe.get("shopping_list")
    related_recipes = recipe.get("related_recipes")

    if not url or not title:
        raise ValueError("Recipe payload must include url and title.")

    conn = connect_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS recipes (
                    id SERIAL PRIMARY KEY,
                    url TEXT NOT NULL UNIQUE,
                    title TEXT,
                    cuisine TEXT,
                    prep_time TEXT,
                    cook_time TEXT,
                    total_time TEXT,
                    servings TEXT,
                    difficulty TEXT,
                    content TEXT,
                    ingredients JSONB,
                    instructions JSONB,
                    nutrition_estimate JSONB,
                    substitutions JSONB,
                    shopping_list JSONB,
                    related_recipes JSONB,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                )
                """
            )
            cursor.execute(
                """
                INSERT INTO recipes (
                    url, title, cuisine, prep_time, cook_time, total_time, servings, difficulty,
                    content, ingredients, instructions, nutrition_estimate, substitutions, shopping_list,
                    related_recipes
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (url)
                DO UPDATE SET
                    title = EXCLUDED.title,
                    cuisine = EXCLUDED.cuisine,
                    prep_time = EXCLUDED.prep_time,
                    cook_time = EXCLUDED.cook_time,
                    total_time = EXCLUDED.total_time,
                    servings = EXCLUDED.servings,
                    difficulty = EXCLUDED.difficulty,
                    content = EXCLUDED.content,
                    ingredients = EXCLUDED.ingredients,
                    instructions = EXCLUDED.instructions,
                    nutrition_estimate = EXCLUDED.nutrition_estimate,
                    substitutions = EXCLUDED.substitutions,
                    shopping_list = EXCLUDED.shopping_list,
                    related_recipes = EXCLUDED.related_recipes
                RETURNING id, url, title, cuisine, prep_time, cook_time, total_time, servings,
                    difficulty, content, ingredients, instructions, nutrition_estimate,
                    substitutions, shopping_list, related_recipes, created_at
                """,
                (
                    url,
                    title,
                    cuisine,
                    prep_time,
                    cook_time,
                    total_time,
                    servings,
                    difficulty,
                    content,
                    Json(ingredients),
                    Json(instructions),
                    Json(nutrition_estimate),
                    Json(substitutions),
                    Json(shopping_list),
                    Json(related_recipes),
                ),
            )
            saved = cursor.fetchone()
            conn.commit()
            return dict(saved) if saved else {}
    finally:
        conn.close()


def get_recipes() -> list:
    conn = connect_db()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM recipes ORDER BY created_at DESC"
            )
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    finally:
        conn.close()