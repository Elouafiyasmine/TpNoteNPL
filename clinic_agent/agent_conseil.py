from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

from clinic_agent.callbacks.log_callbacks import (
    before_agent, after_agent,
    before_model, after_model,
    before_tool, after_tool
)

agent_conseil = LlmAgent(
    name="agent_conseil",
    model=LiteLlm(model="ollama_chat/qwen2.5:7b"),
    instruction="Donne des conseils médicaux généraux après le rendez-vous.",
    before_agent_callback=before_agent,
    after_agent_callback=after_agent,
    before_model_callback=before_model,
    after_model_callback=after_model,
    before_tool_callback=before_tool,
    after_tool_callback=after_tool,
)
