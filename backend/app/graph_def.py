from langgraph_sdk.graph import Graph

def build_graph():
    g = Graph()
    
    # Example: Conditional nodes
    g.add_node("start")
    g.add_node("general_qa")
    g.add_node("weather_info")
    g.add_node("news_info")
    g.add_node("dictionary_lookup")

    # Conditional edges
    g.add_edge("start", "general_qa", condition=lambda q: "who" in q.lower() or "what" in q.lower())
    g.add_edge("start", "weather_info", condition=lambda q: "weather" in q.lower())
    g.add_edge("start", "news_info", condition=lambda q: "news" in q.lower())
    g.add_edge("start", "dictionary_lookup", condition=lambda q: "define" in q.lower())

    return g
