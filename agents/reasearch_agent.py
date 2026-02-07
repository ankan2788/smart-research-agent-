from langchain_ollama import ChatOllama 
from langchain.agents import create_agent 
from prompt_templates.agent_prompts import prompt_for_reasearch_agent 
from .tavily_search_agent import wikipedia_search 
from langchain_community.tools import DuckDuckGoSearchRun

llm = ChatOllama(model="llama3.2:3b") 

search=DuckDuckGoSearchRun()


research_agent=create_agent(
    model=llm,
    tools=[wikipedia_search,search],
    system_prompt=prompt_for_reasearch_agent
) 


def run_research_agent(headings,context):
    result4=research_agent.invoke(
        {"messages": [{"role": "user", "content": f" headings and title are : {headings} , the context is : {context}"}]} 
    ) 
    
    return result4 
