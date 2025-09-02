# if you dont use pipenv uncomment the following:
from dotenv import load_dotenv
load_dotenv()

#Step1: Setup API Keys for Groq and Tavily
import os

GROQ_API_KEY=os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY=os.environ.get("TAVILY_API_KEY")

#Step2: Setup LLM & Tools
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch  # Updated import
from langchain_core.messages import SystemMessage, HumanMessage

#Step3: Setup AI Agent with Search tool functionality
from langgraph.prebuilt import create_react_agent
from langchain_core.messages.ai import AIMessage

def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
    # Initialize the LLM
    llm = ChatGroq(
        model=llm_id,
        api_key=GROQ_API_KEY,
    )

    # Initialize search tool if needed
    tools = []
    if allow_search:
        search_tool = TavilySearch(
            max_results=2,
            api_key=TAVILY_API_KEY
        )
        tools.append(search_tool)
    
    # Create the agent without state_modifier (removed this parameter)
    agent = create_react_agent(
        model=llm,
        tools=tools
    )
    
    # Format messages properly with system message
    messages = [
        SystemMessage(content=system_prompt)
    ]
    
    # Add user query
    if isinstance(query, list):
        for q in query:
            messages.append(HumanMessage(content=q))
    else:
        messages.append(HumanMessage(content=query))
    
    # Create state with properly formatted messages
    state = {"messages": messages}
    
    # Invoke agent and extract response
    response = agent.invoke(state)
    messages = response.get("messages")
    ai_messages = [message.content for message in messages if isinstance(message, AIMessage)]
    
    return ai_messages[-1] if ai_messages else "No response generated"