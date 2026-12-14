from backend.agent.report_model import MarketReport
from backend.agent.insight_generator import get_confidence


def generate_market_report(llm, market_data):

    structured_llm = llm.with_structured_output(MarketReport)

    prompt = f"""
    You are a talent market research expert.

    Analyse the following job market data:

    {market_data}

    Generate a market report containing:
    1. A short summary.
    2. Market insights with confidence and job counts.
    3. Practical recommendations.
    4. Market outlook: Favourable, Competitive, or Hard to fill.
    5. A reason for the outlook.
    6. Run notes describing the job role, location, number of jobs analysed, search retries, and assumptions.

    Use only the information provided.
    Do not invent statistics.
    """

    report = structured_llm.invoke(prompt)

    corrected_insights = []

    for insight in report.insights:
        corrected_insight = insight.model_copy(
            update={
                "confidence": get_confidence(insight.job_count)
            }
        )

        corrected_insights.append(corrected_insight)

    report = report.model_copy(
        update={"insights": corrected_insights}
    )
    return report