from typing import List

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain_google_genai import ChatGoogleGenerativeAI
from prompts import REACT_PROMPT
from schemas import AgentResponse


prompt_str = REACT_PROMPT.format(
    tools="TavilySearch: Search web (query: str)",
    question=""  # Agent tự fill
)
tools = [TavilySearch()]
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.2)

agent = create_agent(model=llm, tools=tools, system_prompt=prompt_str, response_format=AgentResponse)

def main():
    print("Starting the agent...")
    result = agent.invoke({
        "messages": [{"role": "user", "content":"Công nghệ AI mới nhất 2026?"}]
    })

    # 6. Typed output!
    response: AgentResponse = result["structured_response"]
    print("✅ Answer:", response.answer)
    print("📚 Sources:")
    for source in response.sources:
        print(f"  - {source.url}")

if __name__ == "__main__":
    main()
