
from crewai import Agent, Task, Crew, Process
from crewai_tools import FileWriterTool
from dotenv import load_dotenv

load_dotenv()

def main():

#--------------------------------------
# Define Agents (using ai models)
#-------------------------------------

    # Set the model name
    llm="mistral/open-mistral-7b"

    planner_agent = Agent(
        role="Planner",
        goal="Break the plan into clear development steps",
        backstory="You are a senior software architect.",
        llm=llm,
        verbose=True
    )

    file_writer = FileWriterTool()

    developer_agent = Agent(
        role="Developer",
        goal="Write clean, correct Python code to the file",
        backstory="You are an expert Python developer.",
        llm=llm,
        tools=[file_writer],
        verbose=True
    )

    reviewer_agent = Agent(
        role="Reviewer",
        goal="Review the code and suggest improvements",
        backstory="You are an expert Python code reviewer.",
        llm=llm,
        verbose=True
    )

    # Define Tasks 

    planning_task = Task(
        description="Create a step by step plan to build a CLI calculator.",
        agent=planner_agent,
        expected_output="A clean development plan."
    )

    development_task = Task(
        description=(
            "Write python cli calculator that supports add and subtract."
            "Save the code to a file named `calculator.py` using the file writing tool."
        ),
        agent=developer_agent,
        expected_output="Clean python code saved to calculator.py file"
    )

    review_task=Task(
        description="Review the code and suggest improvements",
        agent=reviewer_agent,
        expected_output="Improved and reviewed code"
    )

    # Create the Crew
    crew = Crew(
        agents=[planner_agent, developer_agent, reviewer_agent],
        tasks=[planning_task, development_task, review_task],
        process=Process.sequential,
        verbose=True
    )

    # Run code
    result = crew.kickoff(
        inputs={"task": "Build a simple cli calculator"}
    )

    print("\n ============== Final Output ============== \n")
    print(result)

if __name__ == "__main__":
    main()
