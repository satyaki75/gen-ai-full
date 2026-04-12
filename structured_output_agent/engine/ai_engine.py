from langchain.agents import create_agent
from schemas.contact_schema import ContactInfo
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')


llm = ChatGroq(
    model_name="llama-3.3-70b-versatile", 
    )


agent = create_agent(
    model=llm,
    tools=[],
    response_format=ContactInfo,
)


def extract_contact_info(text: str) -> ContactInfo:
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"Extract contact information from the following text: {text}"
                }
            ]
        }
    )
    return result["structured_response"]