
from typing import TypedDict, Literal

from langgraph.graph import StateGraph, START, END

from tools.search_tool import search_web
from agent.ai_analyzer import analyze_research, evaluate_research


class ResearchState(TypedDict):

    company_name: str
    search_results: list
    analysis: str
    evaluation: str
    search_count: int


# 1. Araştırma düğümü
def research_node(state: ResearchState):

    print("\n--- RESEARCH NODE ---")

    company_name = state["company_name"]

    if state["search_count"] == 0:

        query = f"{company_name} company overview products competitors market position"

    else:

        missing_info = state["evaluation"].replace(
            "INSUFFICIENT:", ""
        ).strip()

        query = f"{company_name} {missing_info}"

    print(f"Searching: {query}")

    new_results = search_web(query)

    print(f"Found {len(new_results)} new results.")

    existing_results = state["search_results"]

    existing_urls = {
        result["url"] for result in existing_results
    }

    combined_results = existing_results + [
        result for result in new_results
        if result["url"] not in existing_urls
    ]

    return {
        "search_results": combined_results,
        "search_count": state["search_count"] + 1
    }


# 2. Analiz düğümü
def analyze_node(state: ResearchState):

    print("\n--- ANALYZE NODE ---")

    analysis = analyze_research(
        state["company_name"],
        state["search_results"]
    )

    print("AI analysis completed!")

    return {
        "analysis": analysis
    }


# 3. Değerlendirme ve kaynak kontrolü düğümü
def evaluate_node(state: ResearchState):

    print("\n--- EVALUATE NODE ---")

    evaluation = evaluate_research(
        state["company_name"],
        state["analysis"],
        state["search_results"]
    )

    print("Evaluation result:", evaluation)

    return {
        "evaluation": evaluation
    }


# Maksimum araştırma sayısı
MAX_SEARCHES = 3


# Değerlendirme sonucuna göre sonraki adımı belirle
def route_after_evaluate(
    state: ResearchState
) -> Literal["research", "finish"]:

    evaluation = state["evaluation"].strip().upper()

    if evaluation.startswith("SUFFICIENT"):

        print("Research and source validation completed.")
        return "finish"

    if evaluation.startswith("INSUFFICIENT"):

        if state["search_count"] >= MAX_SEARCHES:

            print("Maximum research attempts reached.")
            return "finish"

        print("Research is insufficient. Searching again...")
        return "research"

    return "finish"


# Agent iş akışını oluştur
builder = StateGraph(ResearchState)

builder.add_node("research", research_node)
builder.add_node("analyze", analyze_node)
builder.add_node("evaluate", evaluate_node)

builder.add_edge(START, "research")
builder.add_edge("research", "analyze")
builder.add_edge("analyze", "evaluate")

builder.add_conditional_edges(
    "evaluate",
    route_after_evaluate,
    {
        "research": "research",
        "finish": END
    }
)

research_graph = builder.compile()
