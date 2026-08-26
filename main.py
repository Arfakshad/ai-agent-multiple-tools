from dotenv import load_dotenv
from google import genai
from datetime import datetime

# Load environment variables from .env
load_dotenv()

# Create Gemini client
client = genai.Client()


# ==============================
# Tool 1: Calculator
# ==============================
def calculator(expression: str) -> str:
    """Calculate a mathematical expression."""

    try:
        result = eval(expression)
        return str(result)

    except Exception:
        return "Sorry, I could not calculate that."


# ==============================
# Tool 2: Current Time
# ==============================
def get_current_time() -> str:
    """Get the current date and time from the computer."""

    return datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")


# ==============================
# Tool 3: Word Counter
# ==============================
def count_words(text: str) -> str:
    """Count the number of words in the given text."""

    return str(len(text.split()))


# ==============================
# Create AI Agent with Tools
# ==============================
chat = client.chats.create(
    model="gemini-3.6-flash",
    config={
        "tools": [
            calculator,
            get_current_time,
            count_words
        ]
    }
)


# ==============================
# Start AI Agent
# ==============================
print("=" * 40)
print("       ARFAKSHAD'S AI AGENT")
print("Type 'exit' to stop")
print("=" * 40)


while True:
    question = input("\nYou: ")

    # Exit condition
    if question.lower() == "exit":
        print("AI Agent: Goodbye!")
        break

    try:
        # Send message to AI Agent
        response = chat.send_message(question)

        # Print AI response
        print("AI Agent:", response.text)

    except Exception as e:
        error_message = str(e)

        # Handle Gemini quota error
        if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            print(
                "AI Agent: API quota reached. "
                "Please wait and try again."
            )

        # Handle temporary server errors
        elif "503" in error_message or "UNAVAILABLE" in error_message:
            print(
                "AI Agent: The AI model is temporarily busy. "
                "Please try again later."
            )

        # Handle other errors
        else:
            print("Error:", e)