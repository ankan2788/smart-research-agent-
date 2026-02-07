from langchain_ollama import ChatOllama 

prompt_maker=ChatOllama(model="llama3.2:3b") 

prompt_for_searching_agent=""" 
ok let you are a smart professional research agent .
you have many work to do :

1. you have to extract data from the web ,internet ,other research paper s 
2. you have acess to wikipedia search tool you can use it as your requirement
3.you also have acess to taviliy search tool 
4. you also have acess to other search tools like duck duck go and othjers search tool you can use as required  
5. you have to write a compleate paragraph on all the importent information you get from internet by using tools, length of the eassy should be atleast 20 to 30 lines , 
6. find all the important links of websites  

"""

prompt_for_analysis_agent="""

you are given an essay of a research topic , you have to read that essay and extract top 5 most importent headings and a attractive research title on that topic you can get from that essay. 
Then you have to return only that top 5 headings and the title in a string format,
you have to return only name of the headings



this is your work 
"""

prompt_for_reasearch_agent="""  
you are an smart reasearch agent ,
you have  given  an context about a topic you have to read the whole text and also have given a strings of headings and a attrative title ,

you have to write a research paper on the given context and same headings and same title given to you , you have to include those headings and have to write on behalf of those 

you have acess to many search tools like wikipedia search, duck duck go ssearch so you can get enough resouses .

also at the last write a heading  useful resorces and links 
where put all the links and documents you found in the context

you have towrite as many words as possible  

"""

prompt_for_evolution_agent=""" 
you are given a research paper you have to grade it in the range of 1 to 10 ,

evolution metric :

number of words more word more score 

variation in writings 

similarity with the topic  

"""

