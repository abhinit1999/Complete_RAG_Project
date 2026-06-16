from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import asyncio
import os
load_dotenv()

PYTHON_EXE = r"C:\Users\krabh\OneDrive\Desktop\complete_RAG_Agentic_AI\.venv\Scripts\python.exe"

async def main():
    client = MultiServerMCPClient(
        {
            "math":{
                "command":PYTHON_EXE,
                "args":["mathserver.py"],
                "transport":"stdio"
            },
            "weather":{
                "url":"http://127.0.0.1:8000/mcp",
                "transport":"streamable-http",
            }
        }
    )

    groq_api_key = os.getenv("GROQ_API_KEY")
    tools = await client.get_tools()
    model = ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)
    agent = create_react_agent(model, tools)

    math_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"what is (3+8)*10 ?"}]}
    )
    print("math Response = ",math_response["messages"][-1].content)


    weather_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"what is the weather in Pune ?"}]}
    )
    print("Weather Response = ",weather_response["messages"][-1].content)

asyncio.run(main())