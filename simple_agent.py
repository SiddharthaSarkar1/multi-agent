
import os
from crewai import Agent, Task, Crew, Process
from dotenv import load_dotenv

load_dotenv()

print(os.environ.get('MISTRAL_API_KEY'))


# 1. Define the Agent
research_agent = Agent(
    role='Tech Researcher',
    goal='Identify emerging trends in AI for 2026',
    backstory='You are an expert at scanning technical documentation and news to find the next big thing in AI.',
    verbose=True,
    allow_delegation=False,
    llm="mistral/open-mistral-7b"
)

# 2. Define the Task
research_task = Task(
    description='Analyze the current state of AI agents and provide a list of 3 key trends for 2026.',
    expected_output='A bulleted list of 3 emerging AI trends.',
    agent=research_agent
)

# 3. Form the Crew and Kickoff
crew = Crew(
    agents=[research_agent],
    tasks=[research_task],
    process=Process.sequential
)

result = crew.kickoff()

print("\n\n########################")
print("## FINAL RESULT")
print("########################\n")
print(result)
