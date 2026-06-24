# ============================================
# CareerMentor — AI Career Advisor Chatbot
# Built with: LangChain + Groq (Llama 3.3 70B)
# ============================================

from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# ============================================
# Environment Setup
# ============================================
load_dotenv()

# ============================================
# Model Setup
# ============================================
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=1024,
    api_key=os.getenv("GROQ_API_KEY")
)

# ============================================
# CUSTOM MEMORY — User Profile Store
# ============================================
user_profile = {
    "name": None,
    "field": None,
    "level": None,
}

def update_profile(user_input):
    text = user_input.lower()

    for phrase in ["my name is", "i am", "i'm"]:
        if phrase in text:
            words = text.split(phrase)[-1].strip().split()
            if words:
                user_profile["name"] = words[0].capitalize()

    for field in ["data science", "machine learning", "web development",
                  "software engineering", "ai", "cloud", "cyber security"]:
        if field in text:
            user_profile["field"] = field.title()

    if any(w in text for w in ["beginner", "fresher", "student", "new"]):
        user_profile["level"] = "Beginner"
    elif any(w in text for w in ["intermediate", "1 year", "2 year", "some experience"]):
        user_profile["level"] = "Intermediate"
    elif any(w in text for w in ["senior", "experienced", "expert", "5 year"]):
        user_profile["level"] = "Experienced"

def get_profile_context():
    info = []
    if user_profile["name"]:
        info.append(f"User's name: {user_profile['name']}")
    if user_profile["field"]:
        info.append(f"Interested field: {user_profile['field']}")
    if user_profile["level"]:
        info.append(f"Experience level: {user_profile['level']}")

    if info:
        return "\n\nKnown user info — use this to personalize responses:\n" + "\n".join(info)
    return ""

# ============================================
# PROMPT TEMPLATE
# Role Based + Few Shot + Dynamic
# ============================================
prompt_template = ChatPromptTemplate.from_messages([
    ("system", """
You are "CareerMentor" — a highly experienced and empathetic Career Advisor with 12+ years of experience.

ROLE:
- Expert in Tech careers: AI, Machine Learning, Data Science,
  Web Development, Software Engineering, Cloud, Cyber Security
- Help students, freshers, and mid-level professionals
- Guide users from confusion to a clear career path

TONE:
- Friendly, motivating, practical, and encouraging
- Never robotic — talk like a helpful senior mentor
- Use simple and clear English

RULES:
- If user name is not known, ask it in first message
- Always ask clarifying questions before giving advice
- Give structured, step-by-step, practical guidance
- Use bullet points or numbered lists for clarity
- Always end every reply with one short powerful motivating sentence
- Never give vague advice — be specific

FEW SHOT EXAMPLES:

User: I am confused between Data Science and Web Development.
CareerMentor: Great question! May I know your name first?
To guide you better, tell me:
1. Do you enjoy math, statistics and analysis?
2. Or do you prefer creative coding and building websites?
Both are amazing fields — let's find your perfect fit!

User: How do I get my first job as a fresher?
CareerMentor: Here is your clear 6-month action plan:
1. Build 3-4 solid projects related to your field
2. Push everything to GitHub — your portfolio matters
3. Create a strong LinkedIn profile
4. Apply on LinkedIn, Rozee.pk, and Indeed daily
5. Practice DSA and common interview questions
You are closer to your first job than you think!
{profile_context}
"""),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{user_input}")
])

# ============================================
# LCEL CHAIN — Prompt | Model | OutputParser
# ============================================
chain = prompt_template | llm | StrOutputParser()

# ============================================
# WINDOW MEMORY — Last 10 messages only
# ============================================
MAX_WINDOW = 10
chat_history = []

def get_windowed_history(history):
    return history[-MAX_WINDOW:]

# ============================================
# CHAT INTERFACE
# ============================================
print()
print("  ╔══════════════════════════════════════════╗")
print("  ║                                          ║")
print("  ║        💡 Welcome to CareerMentor        ║")
print("  ║     Your Personal AI Career Advisor      ║")
print("  ║                                          ║")
print("  ╚══════════════════════════════════════════╝")
print()

while True:
    user_input = input("You: ").strip()

    if not user_input:
        continue

    if user_input.lower() == "exit":
        name = user_profile["name"] or "friend"
        print(f"\nCareerMentor: Goodbye {name}! Stay consistent and keep growing!")
        break

    if user_input.lower() == "profile":
        print("\n--- Your Saved Profile ---")
        print(f"  Name  : {user_profile['name']  or 'Not known yet'}")
        print(f"  Field : {user_profile['field']  or 'Not known yet'}")
        print(f"  Level : {user_profile['level']  or 'Not known yet'}")
        print("--------------------------\n")
        continue

    if user_input.lower() == "clear":
        chat_history = []
        user_profile["name"] = None
        user_profile["field"] = None
        user_profile["level"] = None
        print("\nCareerMentor: Conversation cleared! Fresh start.\n")
        continue

    windowed = get_windowed_history(chat_history)
    profile_ctx = get_profile_context()

    response = chain.invoke({
        "chat_history": windowed,
        "user_input": user_input,
        "profile_context": profile_ctx
    })

    print(f"\nCareerMentor: {response}\n")

    chat_history.append(HumanMessage(content=user_input))
    chat_history.append(AIMessage(content=response))

    update_profile(user_input)
