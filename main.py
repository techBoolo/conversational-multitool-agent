"""
An interactive, conversational LangChain agent that answers questions using tools.

This script uses an Ollama model (e.g., llama3) and LangChain's agent framework
to respond to user queries. It is equipped with a tool to get the current date
and time.

Usage:
    python main.py
"""
import os
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain import hub
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.messages import HumanMessage, AIMessage

import datetime
import math
import wikipedia

# --- Constants ---
DEFAULT_OLLAMA_MODEL = "llama3"
AGENT_PROMPT_HUB_PATH = "hwchase17/openai-tools-agent"

# --- Tool Definitions ---
@tool
def get_current_time() -> str:
  """Gets the current local date and time, formatted as a string.

  Returns:
      The current date and time in "YYYY-MM-DD HH:MM:SS" format.
  """
  now = datetime.datetime.now()
  return now.strftime("%Y-%m-%d %H:%M:%S")

@tool
def calculate_square_root(number: float) -> float | str:
  """Calculates the square root of a non-negative number.

  Args:
      number: The number to calculate the square root of. Must be non-negative.

  Returns:
      The square root of the number or an error message if the number is negative.
  """
  if number < 0:
      return "Error: Cannot calculate the square root of a negative number."
  return math.sqrt(number)

@tool
def count_letters_in_word(word: str) -> int:
  """Counts the number of letters in a given word.

  Args:
      word: The word to count the letters of.

  Returns:
      The number of letters in the word.
  """
  return len(word)

@tool
def search_wikipedia(query: str) -> str:
  """Searches Wikipedia for a given query and returns a summary of the article.

  Args:
      query: The topic to search for on Wikipedia.

  Returns:
      A 2-sentence summary of the Wikipedia article, or an error message if not found.
  """
  try:
    # Limit summary to 2 sentences to keep the context concise for the LLM
    return wikipedia.summary(query, sentences=2)
  except wikipedia.exceptions.PageError:
    return f"Error: Could not find a Wikipedia page for '{query}'."
  except wikipedia.exceptions.DisambiguationError as e:
    # Provide suggestions if the query is ambiguous
    return f"Error: '{query}' is ambiguous. Try one of these: {', '.join(e.options[:3])}"
  except Exception as e:
    return f"An unexpected error occurred while searching Wikipedia: {e}"


def main() -> None:
    """
    Initializes and runs a conversational LangChain agent in a loop.
    """
    load_dotenv()

    # 1. Initialize the LLM
    model = os.getenv("OLLAMA_MODEL", DEFAULT_OLLAMA_MODEL)
    llm = ChatOllama(model=model, temperature=0)

    # 2. Define the tools
    tools = [
        get_current_time,
        calculate_square_root,
        count_letters_in_word,
        search_wikipedia,
    ]

    # 3. Create the agent and executor
    prompt = hub.pull(AGENT_PROMPT_HUB_PATH)
    agent = create_tool_calling_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

    # 4. Start the conversation loop
    chat_history = []
    print("Agent is ready. Type 'exit' or 'quit' to end the conversation.")
    while True:
        user_query = input("\nYou: ")
        if user_query.lower() in ["exit", "quit"]:
            print("Exiting agent.")
            break

        response = agent_executor.invoke({
            "input": user_query,
            "chat_history": chat_history
        })

        print(f"\nAgent: {response['output']}")
        chat_history.extend([
            HumanMessage(content=user_query),
            AIMessage(content=response["output"]),
        ])

if __name__ == "__main__":
   main()
