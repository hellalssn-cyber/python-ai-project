AI Web Research and Negotiation System

An AI-powered web research system built with Python, Tavily API, and Groq API.

The system searches the web, collects relevant information, generates an initial answer, evaluates it, and improves the final response through a two-stage negotiation process between two AI agents.

Project Overview

This project implements a multi-agent workflow involving two specialized AI agents:

- Researcher Agent: Analyzes retrieved web sources and generates answers.
- Evaluator Agent: Reviews the researcher's first answer and suggests one specific improvement.

The Researcher then generates a second, improved answer based on the evaluator's feedback.

System Architecture

        User Question
              |
              v
         Tavily Search
              |
              v
       Prepare Web Sources
              |
              v
       Researcher Agent
              |
              v
        First Answer
              |
              v
        Evaluator Agent
              |
              v
       Improvement Suggestion
              |
              v
       Researcher Agent
              |
              v
        Second Answer
              |
              v
          Final Output

Technologies Used

- Python
- Tavily API (Web Search)
- Groq API (LLM Inference)
- OpenAI GPT-OSS 120B model
- python-dotenv (Environment Variables)

Project Structure

python-ai-project/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

Installation

1. Clone the repository:

git clone https://github.com/hellalssn-cyber/python-ai-project.git

2. Navigate to the project directory:

cd python-ai-project

3. Install dependencies:

pip install -r requirements.txt

Configuration

Create a ".env" file in the project directory.

Add your API keys:

TAVILY_API_KEY=your_tavily_api_key
GROQ_API_KEY=your_groq_api_key

You can use ".env.example" as a reference.

Usage

Run the application:

python main.py

Enter your question when prompted.

The system will:

1. Search the web using Tavily.
2. Retrieve relevant web content.
3. Generate an initial answer.
4. Evaluate the answer.
5. Suggest one improvement.
6. Generate a second, improved answer.

Security

API keys are stored in environment variables using a ".env" file.

Never publish your real API keys or commit your ".env" file to GitHub.

Project Goals

- Explore multi-agent AI systems.
- Understand LLM and API integration.
- Implement AI-based evaluation and improvement.
- Experiment with web-grounded question answering.
- Study negotiation between specialized AI agents.

Author

hellalssn-cyber

GitHub: https://github.com/hellalssn-cyber

License

This project is open for educational and experimental purposes. A license has not yet been selected.
