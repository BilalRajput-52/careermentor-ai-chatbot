#  CareerMentor - AI Career Advisor Chatbot

CareerMentor is an AI-powered career guidance chatbot built using LangChain and Groq's Llama 3.3 70B model. It helps students, fresh graduates, and professionals receive personalized career advice, learning roadmaps, and job preparation guidance.

## Features

* AI-powered career guidance
* Personalized recommendations based on user profile
* Conversation memory with context retention
* Career advice for:

  * Data Science
  * Machine Learning
  * Artificial Intelligence
  * Web Development
  * Software Engineering
  * Cloud Computing
  * Cyber Security
* Interactive command-line interface
* Dynamic prompt engineering using LangChain
* Groq Llama 3.3 70B integration

## Project Structure

```text
CareerMentor/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/careermentor.git
cd careermentor
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

Windows:

```bash
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

## Run Application

```bash
python main.py
```

## Available Commands

| Command | Description                |
| ------- | -------------------------- |
| profile | Show saved user profile    |
| clear   | Clear conversation history |
| exit    | Exit chatbot               |

## Example Conversation

```text
You: My name is Bilal

CareerMentor:
Nice to meet you Bilal!

You: I want to become a Data Scientist

CareerMentor:
Great choice! To guide you better:
1. What's your current education level?
2. Are you familiar with Python?
3. Have you worked on any projects before?
```

## Technologies Used

* Python
* LangChain
* Groq API
* Llama 3.3 70B Versatile
* Python Dotenv

## Future Improvements

* Streamlit Web Interface
* User Authentication
* Resume Analysis
* Career Roadmap Generator
* Job Recommendation Engine
* Vector Database Integration

## License

This project is created for learning and educational purposes.
