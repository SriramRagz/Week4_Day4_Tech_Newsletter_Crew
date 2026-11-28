# Tech Newsletter Two-Agent Crew (CrewAI)

A sequential multi-agent workflow built with **CrewAI** and **SerperDevTool** that researches the top 3 breaking technology news stories of the day and distills them into a crisp 5-line executive newsletter.

## Architecture
- **Senior Tech News Researcher:** Equipped with `SerperDevTool` to search the web for the top 3 daily tech stories with verified sources.
- **Concise Tech Newsletter Writer:** Operates without web search tools, relying strictly on `context=[find_task]` to format the research into a strict 5-line briefing.
- **Process:** `Process.sequential`

## Setup & Execution
1. Install dependencies:
   ```bash
   pip install -r requirements.txt