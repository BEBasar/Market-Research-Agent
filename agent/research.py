from agent.graph import research_graph


def research_company(company_name):

    print("MARKET RESEARCH STARTED")
    print("Company:", company_name)

    initial_state = {
        "company_name": company_name,
        "search_results": [],
        "analysis": "",
        "evaluation": "",
        "search_count": 0
    }

    result = research_graph.invoke(initial_state)

    print("MARKET RESEARCH COMPLETED")

    return result["analysis"]
