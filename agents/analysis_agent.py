from langchain_ollama import ChatOllama 
from langchain.agents import create_agent 
from prompt_templates.agent_prompts import prompt_for_analysis_agent
import os 
# from .search_summarise_agent import result
import random as rd

llm = ChatOllama(model="llama3.2:3b") 

analysis_agent=create_agent(
    model=llm,
    system_prompt=prompt_for_analysis_agent
)

def run_analysis_agent(result):
    result2=analysis_agent.invoke(
        {"messages": [{"role": "user", "content": result}]}
    )
    return result2




  
