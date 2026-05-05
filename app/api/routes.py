from fastapi import FastAPI, HTTPException, Request
from httpcore import request
from pydantic import BaseModel, HttpUrl
from app.services.recipe_item import call_agent
from app.services.extraction import extract_recipes_from_url
from app.db.repo import get_recipes, save_recipe
import json
app = FastAPI()

# class RecipeUploadRequest(BaseModel):
#     url: HttpUrl

@app.post("/upload")
async def upload_recipe(payload: Request):
    try:
        data = await payload.json()
        url = data["url"]
        recipe = extract_recipes_from_url(url)
        response=call_agent(recipe)
        #response= agent.invoke(recipe)
        recipe_dict=response["messages"][0].content
        print("Agent response:", recipe_dict)
        recipe_dict=json.loads(recipe_dict)
        save_recipe(recipe_dict)
        return {
            "message": "Recipe extracted and saved",
            "recipe": recipe_dict,
        }
        
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.get("/recipes")
def list_recipes():
    recipes = get_recipes()
    return {"recipes": recipes}

@app.post("/meal_plan")
def generate_meal_plan():
    pass

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)