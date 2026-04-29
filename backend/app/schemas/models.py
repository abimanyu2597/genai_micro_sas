from pydantic import BaseModel
from typing import List, Optional, Dict, Any
class PromptRequest(BaseModel):
    prompt: str
    mode: str = "genai"
    model: Optional[str] = None
class RagQuery(BaseModel):
    question: str
class AgentRequest(BaseModel):
    goal: str
    tools: List[str] = ["calculator", "rag"]
    memory: bool = True
