
import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain_google_genai import ChatGoogleGenerativeAI
from weather_tool import get_weather


load_dotenv()

@tool
def calculate_compound_interest(
    principal: float,
    annual_rate: float,
    years: int
) -> float:
    """
    Calculate compound interest.

    annual_rate should be expressed as a percentage.
    """
    rate = annual_rate / 100

    amount = principal * (1 + rate) ** years

    return round(amount, 2)



# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.7-flash",
#     max_retries=3,
#     timeout=60
# )
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    max_retries=3,
    timeout=60
)

# model = init_chat_model(
#     "google_genai:gemini-3.8-flash",
#     max_retries=10,
#     timeout=120
# )

agent = create_agent(
    model=llm,
    tools=[calculate_compound_interest, get_weather],
    system_prompt="""
       You are a helpful financial and weather assistant.

       Use the calculator tool whenever the user
       asks for compound interest calculations.
       Explain the calculation in simple terms.
       
       When users ask about weather, use the
       get_weather tool. For requests comparing multiple
       cities, call get_weather once for each city, then
       compare the returned conditions. Do not guess or
       reuse one city's weather for another.
       Explain the weather in a friendly way. Include
       temperature, feels-like temperature, humidity and
       wind speed when available.

       
       """
)

# # Create Gemini model
# model = "google_genai:gemini-3.8-flash"
#
# # Create agent
# agent = create_agent(
#     model=model,
#     tools=[calculate_compound_interest],
#     system_prompt="""
#     You are a helpful financial assistant.
#
#     Use the calculator tool whenever the user
#     asks for compound interest calculations.
#
#     Explain the calculation in simple terms.
#     """
# )


# Run agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "If I invest $10,000 at 5% annual interest for 10 years, how much will I have?"
        }
    ]
})

print(response["messages"][-1].content)

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Compare the current weather in Toronto, Vancouver, and Montreal. Include temperature, feels-like temperature, humidity, and wind speed for each city, then summarize the main differences."
        }
    ]
})

print(response["messages"][-1].content)
