
import ollama


def analyze_research(company_name, search_results):

    # İnternetten gelen araştırma sonuçlarını metne dönüştür
    research_text = ""

    for index, result in enumerate(search_results, start=1):

        research_text += f"""
SOURCE [{index}]
Title: {result['title']}
URL: {result['url']}
Content: {result['content']}
"""


    # Yapay zekâya verilecek talimat
    prompt = f"""
You are a professional market research analyst.

Analyze the following research about {company_name}.

RESEARCH RESULTS:
{research_text}

Prepare a structured market research report with these sections:

1. Company Overview
2. Main Products and Services
3. Main Competitors
4. Competitor Comparison
5. Competitive Advantages
6. Weaknesses
7. Market Opportunities
8. Potential Threats
9. Overall Evaluation

Competitor Comparison requirements:
- Compare {company_name} with 2 or 3 relevant competitors.
- Identify competitors only when supported by the research sources.
- Create a Markdown comparison table.
- Include these columns:
  Company, Main Products, Competitive Advantages,
  Weaknesses or Limitations, Market Position.
- Use factual information supported by the provided sources.
- If information about a competitor is missing, write
  "Information not available in the sources".
- Do not invent rankings, market shares, statistics or facts.

Important rules:
- Use the provided research results as your primary evidence.
- Do not invent facts or statistics.
- If information is missing, clearly say so.
- Every factual paragraph, bullet point and comparison
  table entry must include relevant source citations.
- Place citations immediately after the claims they support.
- Never cite a source unless its content supports the claim.
- Use multiple citations when appropriate.
- Only cite source numbers that exist in the research results.
- Include a Sources section at the end.
- List each source number with its title and URL.
- Write the report in clear and professional English.
- Keep the report informative but concise.
"""

    # Qwen modeline araştırmayı gönder
    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content


def evaluate_research(company_name, analysis, search_results):

    prompt = f"""
You are a research quality evaluator.

Evaluate the following market research report about {company_name}.

REPORT:
{analysis}

Check whether the report contains enough information about:

- Company overview
- Products and services
- Main competitors
- Competitor comparison table
- Competitive advantages
- Weaknesses
- Market opportunities
- Potential threats
- Source citations and references

If the report is sufficient, respond with exactly:
SUFFICIENT

If important information is missing, respond with:
INSUFFICIENT: followed by a short description of what is missing.

Do not require information that is not available in the research sources.
"""

    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content.strip()
