from typing import Optional, Dict, Any
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest, LlmResponse
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext

# 1) Agent callbacks
def before_agent(callback_context: CallbackContext):
    print(f"[BEFORE_AGENT] {callback_context.agent_name} inv={callback_context.invocation_id}")
    return None

def after_agent(callback_context: CallbackContext):
    print(f"[AFTER_AGENT] {callback_context.agent_name} inv={callback_context.invocation_id}")
    return None

# 2) Model callbacks
def before_model(callback_context: CallbackContext, llm_request: LlmRequest) -> Optional[LlmResponse]:
    print(f"[BEFORE_MODEL] agent={callback_context.agent_name} model={llm_request.model}")
    return None

def after_model(callback_context: CallbackContext, llm_response: LlmResponse) -> Optional[LlmResponse]:
    print(f"[AFTER_MODEL] agent={callback_context.agent_name}")
    return None

# 3) Tool callbacks
def before_tool(tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext) -> Optional[Dict]:
    print(f"[BEFORE_TOOL] agent={tool_context.agent_name} tool={tool.name} args={args}")
    return None

def after_tool(tool: BaseTool, args: Dict[str, Any], tool_context: ToolContext, tool_response: Dict) -> Optional[Dict]:
    print(f"[AFTER_TOOL] agent={tool_context.agent_name} tool={tool.name} resp={tool_response}")
    return None
