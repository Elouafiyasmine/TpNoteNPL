from google.adk.agents import SequentialAgent

from .agent_patient import agent_patient
from .agent_specialite import agent_specialite
from .agent_rdv import agent_rdv
from .agent_meteo import agent_meteo
from .agent_conseil import agent_conseil


root_agent = SequentialAgent(
    name="medical_workflow",
    description="Workflow de prise de rendez-vous médical",
    sub_agents=[
        agent_patient,
        agent_specialite,
        agent_rdv,
        agent_meteo,
        agent_conseil,
    ],
)
