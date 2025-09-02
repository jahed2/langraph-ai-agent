# LangGraph AI Agent Chatbot

A powerful chatbot application built with LangGraph, FastAPI, and Streamlit that supports multiple AI models and web search capabilities.

## Features

- 🤖 Support for multiple AI models (Groq and OpenAI)
- 🔍 Web search integration using Tavily
- 🎯 ReAct agent implementation
- 💻 Clean UI with Streamlit
- 🚀 FastAPI backend for robust API handling

## Prerequisites

- Python 3.8+
- Groq API key
- Tavily API key

## Installation

1. Clone the repository:
```bash
git clone https://github.com/jahed2/langraph-ai-agent.git
cd langraph-ai-agent
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory with your API keys:
```
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

## Project Structure

```
langraph-ai-agent/
├── frontend.py      # Streamlit UI
├── backend.py       # FastAPI server
├── ai_agent.py      # Core agent logic
├── requirements.txt # Dependencies
└── .env            # API keys
```

## Running the Application

1. Start the backend server:
```bash
python backend.py
```

2. In a new terminal, start the frontend:
```bash
streamlit run frontend.py
```

3. Open your browser and navigate to `http://localhost:8501`

## Available Models

### Groq Models
- llama-3.3-70b-versatile
- mixtral-8x7b-32768

### OpenAI Models
- gpt-4o-mini

## Usage

1. Select your preferred model provider (Groq or OpenAI)
2. Choose a specific model
3. Enable/disable web search capability
4. Enter a system prompt to define your AI agent's behavior
5. Type your query and click "Ask Agent!"

## API Endpoints

### POST /chat
- Endpoint: `http://127.0.0.1:9999/chat`
- Request body:
```json
{
    "model_name": "string",
    "model_provider": "string",
    "system_prompt": "string",
    "messages": ["string"],
    "allow_search": boolean
}
```

## License

MIT

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a new Pull Request
