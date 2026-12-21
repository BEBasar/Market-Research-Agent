from agent.graph import research_graph

initial_state = {
    "company_name": "Apple",
    "search_results": [],
    "analysis": "",
    "evaluation": "",
    "search_count": 0
}

result = research_graph.invoke(initial_state)

print("\nFINAL STATE:")
print(result)
print("\nAI ANALYSIS:")
print(result["analysis"])
