from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from tools.save_user_memory_tool import save_user_memory_tool
from tools.regex_validator import validate_phone_tool, validate_email_tool

from clinic_agent.callbacks.log_callbacks import (
    before_agent, after_agent,
    before_model, after_model,
    before_tool, after_tool
)

agent_patient = LlmAgent(
    name="agent_patient",
    model=LiteLlm(model="ollama_chat/qwen2.5:7b"),
    tools=[validate_phone_tool, validate_email_tool, save_user_memory_tool],
    instruction=(
        "Collecte: nom, age, ville, telephone (et email si possible).\n"
        "1) Valide le téléphone via validate_phone_tool.\n"
        "2) Si email fourni, valide via validate_email_tool.\n"
        "3) Appelle UNE SEULE FOIS save_user_memory_tool(user_id='user', patient_data={...}).\n"
        "4) Réponds: '✅ Infos enregistrées. Quelle spécialité souhaitez-vous ?'\n"
    ),
    before_agent_callback=before_agent,
    after_agent_callback=after_agent,
    before_model_callback=before_model,
    after_model_callback=after_model,
    before_tool_callback=before_tool,
    after_tool_callback=after_tool,
)
