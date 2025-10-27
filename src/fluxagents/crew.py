from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task, before_kickoff
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from src.fluxagents.tools.find_news import GetNewsTool
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators
news_tool = GetNewsTool()

@CrewBase
class Fluxagents():
    """Fluxagents crew"""

    agents: List[BaseAgent]
    tasks: List[Task]
    
    @before_kickoff
    def before_kickoff_function(self, inputs):
        return inputs

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools

    @agent
    def writer(self) -> Agent:
        return Agent(
            config=self.agents_config['writer'], # type: ignore[index]
            verbose=True
        )

    @agent
    def curator(self) -> Agent:
        return Agent(
            config=self.agents_config['curator'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def scheduler(self) -> Agent:
        return Agent(
            config=self.agents_config['scheduler'], # type: ignore[index]
            verbose=True
        )

    @task
    def writer_task(self) -> Task:
        return Task(
            config=self.tasks_config['writer_task'], # type: ignore[index]
        )

    @task
    def curator_task(self) -> Task:
        return Task(
            config=self.tasks_config['curator_task'], # type: ignore[index]
            output_file='output/report.md'
        )

    @task
    def scheduler_task(self) -> Task:
        return Task(
            config=self.tasks_config['scheduler_task'], # type: ignore[index]
        )
    
    @crew
    def crew(self) -> Crew:
        """Creates the Fluxagents crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=[
                self.writer(),
                self.curator(),
                self.scheduler()
            ],
            tasks=[
                self.writer_task(),
                self.curator_task(),
                self.scheduler_task()
            ],
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
