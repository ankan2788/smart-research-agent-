import os
from .search_summarise_agent import run_search_agent
from .analysis_agent import run_analysis_agent 
from .reasearch_agent import run_research_agent  
import random as rd

topic=input("enter a research topic you want a paper : ")

result = run_search_agent(topic)


result = result["messages"][-1].content


path=r"C:\Users\Ankan\Desktop\ai_research_agent\extracted_data\search_results"
file_path=os.path.join(path,f"output{rd.random()*10}.txt")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(result)




print("search data saved sucessfully") 





result2=run_analysis_agent(result)


result2=result2["messages"][-1].content


path=r"C:\Users\Ankan\Desktop\ai_research_agent\extracted_data\analysis_reslts"
file_path=os.path.join(path,f"output{rd.random()*10}.txt")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(result2)


print("analysis data saved sucessfully")





result3=run_research_agent(result2,result) 

result3=result3["messages"][-1].content

path=r"C:\Users\Ankan\Desktop\ai_research_agent\extracted_data\evolution_results"
file_path=os.path.join(path,f"output{rd.random()*10}.txt")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(result3) 
    
print("research paper saved")    