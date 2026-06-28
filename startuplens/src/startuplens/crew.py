from dotenv import load_dotenv
load_dotenv()
import warnings
warnings.filterwarnings('ignore')
import os
import yaml
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool

# Load yaml configs
with open('src/startuplens/config/agents.yaml', 'r') as f:
    agents_config = yaml.safe_load(f)

with open('src/startuplens/config/tasks.yaml', 'r') as f:
    tasks_config = yaml.safe_load(f)

llm = LLM(
    model="ollama/qwen3:4b",
    base_url="http://localhost:11434"
)
search_tool = SerperDevTool()

# Creating Agents
idea_interpreter = Agent(config=agents_config['idea_interpreter'],llm=llm)
competitor_scout = Agent(config=agents_config['competitor_scout'], tools=[search_tool],llm=llm)
feature_analyst = Agent(config=agents_config['feature_analyst'], tools=[search_tool],llm=llm)
review_analyst = Agent(config=agents_config['review_analyst'], tools=[search_tool],llm=llm)
gap_analyst = Agent(config=agents_config['gap_analyst'],llm=llm)
report_writer = Agent(config=agents_config['report_writer'],llm=llm)

# Creating Tasks
interpret_idea = Task(config=tasks_config['interpret_idea'], agent=idea_interpreter)
scout_competitors = Task(config=tasks_config['scout_competitors'], agent=competitor_scout, context=[interpret_idea])
analyze_features = Task(config=tasks_config['analyze_features'], agent=feature_analyst, context=[scout_competitors])
analyze_reviews = Task(config=tasks_config['analyze_reviews'], agent=review_analyst, context=[scout_competitors])
identify_gaps = Task(config=tasks_config['identify_gaps'], agent=gap_analyst, context=[analyze_features, analyze_reviews])
write_report = Task(config=tasks_config['write_report'], agent=report_writer, output_file='report.md',
                    context=[interpret_idea, scout_competitors, analyze_features, analyze_reviews, identify_gaps])

# Creating Crew
startuplens_crew = Crew(
    agents=[idea_interpreter, competitor_scout, feature_analyst, review_analyst, gap_analyst, report_writer],
    tasks=[interpret_idea, scout_competitors, analyze_features, analyze_reviews, identify_gaps, write_report],
    verbose=True
)