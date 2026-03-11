import json
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# 1. Setup & Security
# Make sure you have a .env file with GEMINI_API_KEY=sk-...
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-2.5-flash"  # or your preferred Gemini model

# 2. Define Mock Functions (Logic remains the same)
def get_exchange_rate(currency_pair: str) -> str:
    """Get exchange rate for a currency pair.
    
    Args:
        currency_pair: The pair to check (e.g., USD_TWD)
    """
    print(f"[Mock] Getting exchange rate for {currency_pair}...")
    rates = {"USD_TWD": 32.0, "JPY_TWD": 0.2, "EUR_USD": 1.2}
    result = {"currency_pair": currency_pair, "rate": rates.get(currency_pair, "Unknown")}
    return json.dumps(result)

def get_stock_price(symbol: str) -> str:
    """Get stock price for a symbol.
    
    Args:
        symbol: The stock ticker (e.g., AAPL)
    """
    print(f"[Mock] Getting stock price for {symbol}...")
    prices = {"AAPL": 260.00, "TSLA": 430.00, "NVDA": 190.00}
    result = {"symbol": symbol, "price": prices.get(symbol, "Unknown")}
    return json.dumps(result)

# 3. Create Tool List (Pass functions directly)
tools = [get_exchange_rate, get_stock_price]

def run_agent():
    print("Agent Started. Type 'exit' to quit.")
    
    # Initialize chat session with tools
    # 'config' here is where you define tools and system instructions
    chat = client.chats.create(
        model=MODEL_ID,
        config=types.GenerateContentConfig(
            system_instruction="You are a Financial Assistant that helps users with exchange rates and stock prices.",
            tools=tools,
        ),
    )

    while True:
        user_input = input("User: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        # Send message
        # The SDK handles the tool execution loop AUTOMATICALLY 
        # if you provide the functions in the tools list!
        response = chat.send_message(user_input)

        # Print the final result
        print(f"Agent: {response.text}")

if __name__ == "__main__":
    run_agent()