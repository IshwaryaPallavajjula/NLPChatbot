import wikipedia
from duckduckgo_search import DDGS

def get_answer(query: str) -> str:
    # Try Wikipedia first
    try:
        wikipedia.set_lang("en")
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except:
        pass

    # Fallback to DuckDuckGo
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=1)
            for r in results:
                return r["body"]
    except:
        pass

    return "Sorry, I could not find information on that."
