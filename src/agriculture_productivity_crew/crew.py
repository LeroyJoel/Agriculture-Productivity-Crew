"""
Main crew file for the African Crop Advisor project
"""

import os
from crewai import Agent, Crew, Process, Task
from typing import List
# import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
# load_dotenv()

# Configure Gemini
# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

# def gemini_llm(prompt: str) -> str:
#     """Custom LLM function using Gemini"""
#     try:
#         model = genai.GenerativeModel(GEMINI_MODEL)
#         response = model.generate_content(prompt)
#         return response.text
#     except Exception as e:
#         return f"Error generating response: {str(e)}"


class AgricultureProductivityCrew():
    """African Crop Advisor crew"""

    def __init__(self):
        """Initialize the crew"""
        self.agents_config = self._load_agents_config()
        self.tasks_config = self._load_tasks_config()
        self.agents = []
        self.tasks = []

    def _load_agents_config(self):
        """Load agents configuration from YAML file"""
        # This would load from your agents.yaml file
        # For now, returning a basic structure
        return {
            'agri_crop_advisor': {
                'name': 'Agri Crop Advisor', 
                'role': 'Agricultural Expert',
                'goal': 'Provide expert agricultural advice for African farmers',
                'backstory': 'Experienced agricultural consultant with deep knowledge of African farming practices'
            },
            'soil_irrigation_planner': {
                'name': 'Soil Irrigation Planner', 
                'role': 'Soil Expert',
                'goal': 'Plan optimal soil management and irrigation strategies',
                'backstory': 'Soil scientist specializing in African soil types and irrigation systems'
            },
            'pest_disease_triage': {
                'name': 'Pest Disease Triage', 
                'role': 'Plant Health Expert',
                'goal': 'Identify and provide solutions for pest and disease issues',
                'backstory': 'Plant pathologist with extensive experience in African crop diseases'
            },
            'market_price_scout': {
                'name': 'Market Price Scout', 
                'role': 'Market Analyst',
                'goal': 'Monitor and report on agricultural market prices and trends',
                'backstory': 'Market analyst specializing in African agricultural commodity markets'
            },
            'agri_finance_coach': {
                'name': 'Agri Finance Coach', 
                'role': 'Financial Advisor',
                'goal': 'Provide financial guidance for agricultural investments and operations',
                'backstory': 'Financial advisor with expertise in agricultural financing and risk management'
            }
        }

    def _load_tasks_config(self):
        """Load tasks configuration from YAML file"""
        # This would load from your tasks.yaml file
        # For now, returning a basic structure
        return {
            'agri_crop_advisor_task': {'description': 'Provide crop advice based on local conditions and farmer needs'},
            'soil_irrigation_planner_task': {'description': 'Analyze soil conditions and recommend irrigation strategies'},
            'pest_disease_triage_task': {'description': 'Assess plant health issues and recommend treatment solutions'},
            'market_price_scout_task': {'description': 'Research current market prices for agricultural products'},
            'agri_finance_coach_task': {'description': 'Provide financial planning advice for agricultural operations'},
            'agriculture_report_aggregator_task': {'description': 'Compile comprehensive agricultural advisory report'}
        }

    def agri_crop_advisor(self) -> Agent:
        config = self.agents_config['agri_crop_advisor']
        return Agent(
            name=config['name'],
            role=config['role'],
            goal=config['goal'],
            backstory=config['backstory'],
            verbose=True
        )

    def soil_irrigation_planner(self) -> Agent:
        config = self.agents_config['soil_irrigation_planner']
        return Agent(
            name=config['name'],
            role=config['role'],
            goal=config['goal'],
            backstory=config['backstory'],
            verbose=True
        )

    def pest_disease_triage(self) -> Agent:
        config = self.agents_config['pest_disease_triage']
        return Agent(
            name=config['name'],
            role=config['role'],
            goal=config['goal'],
            backstory=config['backstory'],
            verbose=True
        )

    def market_price_scout(self) -> Agent:
        config = self.agents_config['market_price_scout']
        return Agent(
            name=config['name'],
            role=config['role'],
            goal=config['goal'],
            backstory=config['backstory'],
            verbose=True
        )

    def agri_finance_coach(self) -> Agent:
        config = self.agents_config['agri_finance_coach']
        return Agent(
            name=config['name'],
            role=config['role'],
            goal=config['goal'],
            backstory=config['backstory'],
            verbose=True
        )

    def agri_crop_advisor_task(self) -> Task:
        return Task(
            description=self.tasks_config['agri_crop_advisor_task']['description'],
            agent=self.agri_crop_advisor(),
            expected_output="Detailed crop advisory report with recommendations"
        )

    def soil_irrigation_planner_task(self) -> Task:
        return Task(
            description=self.tasks_config['soil_irrigation_planner_task']['description'],
            agent=self.soil_irrigation_planner(),
            expected_output="Soil analysis report with irrigation recommendations"
        )

    def pest_disease_triage_task(self) -> Task:
        return Task(
            description=self.tasks_config['pest_disease_triage_task']['description'],
            agent=self.pest_disease_triage(),
            expected_output="Pest and disease assessment with treatment recommendations"
        )

    def market_price_scout_task(self) -> Task:
        return Task(
            description=self.tasks_config['market_price_scout_task']['description'],
            agent=self.market_price_scout(),
            expected_output="Market price analysis report with trends and insights"
        )

    def agri_finance_coach_task(self) -> Task:
        return Task(
            description=self.tasks_config['agri_finance_coach_task']['description'],
            agent=self.agri_finance_coach(),
            expected_output="Financial planning report with investment recommendations"
        )

    def agriculture_report_aggregator_task(self) -> Task:
        return Task(
            description=self.tasks_config['agriculture_report_aggregator_task']['description'],
            agent=self.agri_crop_advisor(),
            expected_output="Comprehensive agricultural advisory report",
            output_file='report.md'
        )

    def crew(self) -> Crew:
        """Creates the Agriculture Productivity Crew"""
        return Crew(
            agents=[
                self.agri_crop_advisor(),
                self.soil_irrigation_planner(),
                self.pest_disease_triage(),
                self.market_price_scout(),
                self.agri_finance_coach()
            ],
            tasks=[
                self.agri_crop_advisor_task(),
                self.soil_irrigation_planner_task(),
                self.pest_disease_triage_task(),
                self.market_price_scout_task(),
                self.agri_finance_coach_task(),
                self.agriculture_report_aggregator_task()
            ],
            process=Process.sequential,
            verbose=True
        )
