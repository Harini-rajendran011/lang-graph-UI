
# app/gemini_llm.py
# Mock Gemini LLM to avoid import errors
def get_gemini_llm():
    class MockLLM:
        def __call__(self, query):
            return f"Answer for: {query}"
    return MockLLM()
