from langchain_ollama import ChatOllama 
from langchain.agents import create_agent 
from prompt_templates.agent_prompts import prompt_for_evolution_agent

llm = ChatOllama(model="llama3.2:3b")  



eval_agent = create_agent(
    model=llm ,
    prompt=prompt_for_evolution_agent
) 


def run_eval_agent(topic):

    result3=eval_agent.invoke(
        {"messages": [{"role": "user", "content": topic}]}
    ) 
    
    return result3 



 