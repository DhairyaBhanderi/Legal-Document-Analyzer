from langchain_google_genai import ChatGoogleGenerativeAI
from app.prompts import SUMMARIZATION_PROMPT

class TermsAnalyzer:
    def __init__(self, google_api_key: str):
        self.llm = ChatGoogleGenerativeAI(
            model="models/gemini-2.5-flash",
            google_api_key=google_api_key,
            temperature=0.3
        )
    
    def analyze_document(self, text: str) -> str:
        """Analyze document and return Good vs Risk summary."""
        max_length = 30000
        if len(text) > max_length:
            text = text[:max_length]
        
        prompt = SUMMARIZATION_PROMPT.format(document=text)
        result = self.llm.invoke(prompt)
        return result.content
