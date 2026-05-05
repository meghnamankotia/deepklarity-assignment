from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
from app.prompts.recipe_prompt import prompt
load_dotenv()

def call_agent(recipe):
    final_prompt = prompt + "\n\nInput Recipe JSON:\n" + str(recipe)
    print("Final prompt for agent:", final_prompt)
    agent = create_agent(
    model="gpt-4.1",
    system_prompt=final_prompt,
    )
    return agent.invoke({"input": "Return the structured recipe JSON as per the schema."})