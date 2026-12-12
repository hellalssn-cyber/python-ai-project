
import os
from dotenv import load_dotenv
from tavily import TavilyClient
from groq import Groq


# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not TAVILY_API_KEY or not GROQ_API_KEY:
    raise ValueError("Missing API keys. Check your .env file.")

MODEL = "openai/gpt-oss-120b"

MAX_RESULTS = 5
MAX_CONTENT_PER_SITE = 4000
MAX_TOTAL_CONTENT = 15000

tavily = TavilyClient(api_key=TAVILY_API_KEY)
client = Groq(api_key=GROQ_API_KEY)


# ==========================================
# 2. SEARCH WEB
# ==========================================

def search_web(query):

    print("\nSearching the web...")

    try:
        response = tavily.search(
            query=query,
            search_depth="basic",
            max_results=MAX_RESULTS,
            include_raw_content="markdown"
        )

        return response.get("results", [])

    except Exception as e:
        print("Tavily error:", e)
        return []


# ==========================================
# 3. PREPARE CONTENT
# ==========================================

def prepare_content(results):

    sources = []
    total_content = 0

    for result in results:

        title = result.get("title", "Unknown")
        url = result.get("url", "")

        content = (
            result.get("raw_content")
            or result.get("content", "")
        )

        content = str(content)
        content = content[:MAX_CONTENT_PER_SITE]

        remaining = MAX_TOTAL_CONTENT - total_content

        if remaining <= 0:
            break

        content = content[:remaining]

        if content.strip():

            sources.append(
                f"Title: {title}\n"
                f"URL: {url}\n"
                f"Content: {content}"
            )

            total_content += len(content)

    return "\n\n".join(sources)


# ==========================================
# 4. ASK GROQ
# ==========================================

def ask_groq(role, task, context, max_tokens=2048):

    for attempt in range(2):

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": role},
                    {
                        "role": "user",
                        "content": task + "\n\nSources:\n" + context
                    }
                ],
                max_completion_tokens=max_tokens,
                reasoning_effort="low"
            )

            message = response.choices[0].message
            answer = message.content

            if answer and answer.strip():
                return answer.strip()

            print("Groq returned an empty response. Retrying...")

        except Exception as e:
            print("Groq API error:", e)
            return None

    return None


# ==========================================
# 5. RESEARCHER AGENT
# ==========================================

def researcher_agent(question, sources, improvement=None):

    role = """
    You are a Researcher Agent.

    Answer the user's question using the provided sources.

    Rules:
    - Be accurate and concise.
    - Use simple, clear language.
    - Do not invent facts.
    - Do not use tables.
    - Give a well-organized answer.
    - Include relevant source URLs.
    - If an improvement is provided, apply it.
    """

    task = f"""
    Question:
    {question}

    Improvement to apply:
    {improvement if improvement else "This is your first answer."}

    Write your answer in approximately 3 to 5 sentences.
    """

    return ask_groq(role, task, sources, max_tokens=4096)


# ==========================================
# 6. EVALUATOR AGENT
# ==========================================

def evaluator_agent(question, first_answer, sources):

    role = """
    You are an Evaluator Agent.

    Examine the Researcher's answer using the provided sources.

    Your task:
    - Identify the SINGLE most important improvement.
    - Give only ONE specific and actionable suggestion.
    - Do not give multiple suggestions.
    - Do not rewrite the answer.
    - Do not ask for more than one change.

    Your response must follow this format:

    IMPROVEMENT: [one specific improvement]
    """

    task = f"""
    Original question:
    {question}

    Researcher's first answer:
    {first_answer}

    Identify exactly ONE improvement.
    """

    return ask_groq(role, task, sources, max_tokens=1024)


# ==========================================
# 7. NEGOTIATION
# ==========================================

def negotiation(question, sources):

    print("\n========== FIRST ANSWER ==========\n")

    # Step 1: First answer
    first_answer = researcher_agent(question, sources)

    if not first_answer:
        print("Could not generate the first answer.")
        return

    print(first_answer)

    # Step 2: Evaluator suggests ONE improvement
    print("\n========== EVALUATOR ==========\n")

    improvement = evaluator_agent(
        question,
        first_answer,
        sources
    )

    if not improvement:
        print("Evaluator failed. Keeping the first answer.")
        return

    print(improvement)

    # Step 3: Researcher generates second answer
    print("\n========== SECOND ANSWER ==========\n")

    second_answer = researcher_agent(
        question,
        sources,
        improvement=improvement
    )

    if not second_answer:
        print("Could not generate the second answer.")
        print("Keeping the first answer.")
        return

    print(second_answer)

    print("\n========== NEGOTIATION FINISHED ==========")


# ==========================================
# 8. MAIN
# ==========================================

def main():

    question = input("\nAsk your question: ").strip()

    if not question:
        print("Please enter a question.")
        return

    results = search_web(question)

    if not results:
        print("No web results found.")
        return

    sources = prepare_content(results)

    if not sources:
        print("No usable source content found.")
        return

    print(f"Retrieved {len(results)} web results.")

    negotiation(question, sources)


# ==========================================
# 9. RUN
# ==========================================

if __name__ == "__main__":
    main()
