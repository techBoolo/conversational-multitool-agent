# LangChain Conversational Multi-Tool Agent

This project is an interactive, conversational agent built with LangChain that uses a locally running Ollama model (e.g., Llama 3) to answer questions and hold a conversation. The agent is equipped with a set of tools that allow it to perform actions beyond simple text generation, such as searching Wikipedia, fetching the current time, or performing calculations.

## Features

- **Conversational Memory**: Remembers previous parts of the conversation to understand context.
- **Local First**: Runs entirely on your machine using Ollama, ensuring privacy and zero API costs.
- **Extensible Toolset**: Easily add new custom tools by defining a Python function and adding it to the tool list.
- **Interactive CLI**: Engage in a continuous conversation with the agent directly from your terminal.

### Included Tools

- `get_current_time`: Retrieves the current system date and time.
- `calculate_square_root`: Calculates the square root of a given number.
- `count_letters_in_word`: Counts the number of letters in a word.
- `search_wikipedia`: Searches Wikipedia for a topic and returns a brief summary.

## Prerequisites

- Python 3.8+
- Ollama installed and running.
- An Ollama model pulled, for example: `ollama pull llama3`

## Installation

1.  **Clone the repository:**
    ```sh
    git clone <your-repository-url>
    cd <repository-directory>
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**
    ```sh
    pip install -r requirements.txt
    ```

4.  **Set up your environment:**
    Create a `.env` file in the root of the project and specify the Ollama model you want to use. If this file is omitted, the agent will default to `llama3`.
    ```env
    OLLAMA_MODEL=llama3
    ```

## Usage

Run the agent from the command line. Make sure your Ollama application is running in the background.

```sh
python main.py
```

The script will start an interactive session. Type your questions and press Enter. To end the session, type `exit` or `quit`.

### Example Conversation

```
Agent is ready. Type 'exit' or 'quit' to end the conversation.

You: Who was Marie Curie?

Agent: Marie Curie was a Polish and naturalized-French physicist and chemist who conducted pioneering research on radioactivity. She was the first woman to win a Nobel Prize, the first person and the only woman to win the Nobel Prize twice, and the only person to win the Nobel Prize in two different scientific fields.

You: What was her second Nobel Prize for?

Agent: Her second Nobel Prize was in Chemistry in 1911, "in recognition of her services to the advancement of chemistry by the discovery of the elements radium and polonium, by the isolation of radium and the study of the nature and compounds of this remarkable element."

You: exit

Exiting agent.
```