from app.core.config import settings
class LLMService:
    def complete(self, prompt: str) -> str:
        provider = settings.LLM_PROVIDER.lower()
        if provider == "openai" and settings.OPENAI_API_KEY:
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(model="gpt-4o-mini", temperature=0.2, api_key=settings.OPENAI_API_KEY).invoke(prompt).content
        if provider == "groq" and settings.GROQ_API_KEY:
            from langchain_groq import ChatGroq
            return ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2, api_key=settings.GROQ_API_KEY).invoke(prompt).content
        return "Demo Mode Answer:\n\nThis system shows GenAI end-to-end: Next.js captures the request, FastAPI handles APIs, LangGraph controls the agent flow, RAG retrieves context, and the LLM generates the response.\n\nPrompt: " + prompt[:600]
llm_service = LLMService()
