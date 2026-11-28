import os
from datetime import datetime
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

load_dotenv()

if not os.getenv("OPENAI_API_KEY") or not os.getenv("SERPER_API_KEY"):
    raise ValueError("Missing OPENAI_API_KEY or SERPER_API_KEY in .env file.")

search_tool = SerperDevTool()
today_date = datetime.now().strftime("%B %d, %Y")

researcher = Agent(
    role="Senior Tech News Researcher",
    goal=f"Find the top 3 breaking technology news stories for {today_date}.",
    backstory=(
        "You are a sharp technology analyst who monitors breaking AI, software, "
        "and hardware developments daily. You verify sources and extract the core "
        "facts of the top 3 most impactful tech stories happening today."
    ),
    tools=[search_tool],
    verbose=True
)

writer = Agent(
    role="Concise Tech Newsletter Writer",
    goal="Distill researched tech news into a crisp, high-impact 5-line newsletter.",
    backstory=(
        "You are an editor known for ultra-concise executive tech briefings. "
        "You rely strictly on the research handed to you without searching the web, "
        "turning complex news into punchy, single-line takeaways."
    ),
    verbose=True
)

find_task = Task(
    description=(
        f"Search the web for today's ({today_date}) top 3 biggest technology news stories. "
        "For each story, gather the headline, key facts, and why it matters to the tech industry."
    ),
    expected_output=(
        "A clean numbered list of exactly 3 tech news stories from today, each containing "
        "a clear title, a 2-sentence factual summary, and the source name."
    ),
    agent=researcher
)

write_task = Task(
    description=(
        "Using ONLY the 3 tech stories provided by the Researcher, write a tech newsletter. "
        "Your output MUST be strictly 5 lines total—no introductory chatter, no markdown code blocks, "
        "and no extra blank lines."
    ),
    expected_output=(
        "Strictly 5 lines formatted exactly as follows:\n"
        "Tech in 5 lines\n"
        "1. <first story, one concise line>\n"
        "2. <second story, one concise line>\n"
        "3. <third story, one concise line>\n"
        "Why it matters: <one concise line summarizing the overarching takeaway>"
    ),
    agent=writer,
    context=[find_task]
)

crew = Crew(
    agents=[researcher, writer],
    tasks=[find_task, write_task],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    result = crew.kickoff()
    print("\n--- FINAL NEWSLETTER ---\n")
    print(result)