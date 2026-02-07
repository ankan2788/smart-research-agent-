from langchain_ollama import ChatOllama 
from langchain.agents import create_agent 
from .tavily_search_agent import tavily_search,wikipedia_search
from prompt_templates.agent_prompts import prompt_for_searching_agent 
from langchain_core.output_parsers import StrOutputParser  
import  os  
from langchain_community.tools import DuckDuckGoSearchRun   
import random as rd

# creating the llm

llm = ChatOllama(model="llama3.2:3b") 

ddg_search=DuckDuckGoSearchRun()
# search and summarise agent 


search_summarize_agent=create_agent(
    model=llm,
    tools=[wikipedia_search,ddg_search],
    system_prompt=prompt_for_searching_agent
)  


def run_search_agent(topic):

    result=search_summarize_agent.invoke(
        {"messages": [{"role": "user", "content": topic}]}
    ) 
    
    return result



parser = StrOutputParser()



