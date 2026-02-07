from tavily import TavilyClient 
from langchain_community.tools import tool
import  wikipedia 



# client = TavilyClient(api_key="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")
# response = client.search(
#     query="What is agentic AI?",
#     search_depth="advanced",   
#     max_results=1,
# ) 

@tool 
def tavily_search(query):
    """
    
         search the web using tavily client during research data extraction 
    """
    client = TavilyClient(api_key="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")
    response = client.search(
        query="What is agentic AI?",
        search_depth="advanced",   
        max_results=1,
    )  
    return response  


@tool 
def wikipedia_search(query):
    """search  in wikipedia about the topic given by the user 
    """
    search=wikipedia.search(query,results=3)
    return search         
