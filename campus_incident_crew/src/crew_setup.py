from dotenv import load_dotenv
from crewai import Crew
from .agents import analyst_agent, coordinator_agent
from .tasks import analysis_task, coordination_task

load_dotenv()

def run_crew(description):
    # создаём агентов
    analyst = analyst_agent()
    coordinator = coordinator_agent()

    # создаём задачи
    task1 = analysis_task(analyst, description)
    task2 = coordination_task(coordinator)

    # создаём команду агентов
    crew = Crew(
        agents=[analyst, coordinator],
        tasks=[task1, task2],
        verbose=True
    )

    # запускаем выполнение
    result = crew.kickoff()

    return result