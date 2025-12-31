from crewai import Agent, Crew, Task
from samsung_competitor.config.llms import groq_llm


# =================================================
# CREW 1: SIGNAL COLLECTION (FACTUAL, CHEAP)
# =================================================

coordinator = Agent(
    role="Coordinator",
    goal="Route competitor analysis tasks efficiently",
    backstory="You are a system controller that minimizes cost and avoids redundant analysis.",
    llm=groq_llm,
    verbose=False
)

relevance_filter = Agent(
    role="Relevance Filter",
    goal="Select only high-impact competitor dimensions for Samsung",
    backstory="You specialize in eliminating low-value analysis to save tokens.",
    llm=groq_llm,
    verbose=False
)

product_agent = Agent(
    role="Product Analyst",
    goal="Extract competitor product strengths and gaps vs Samsung",
    backstory="You analyze consumer electronics products with a focus on differentiation.",
    llm=groq_llm,
    verbose=False
)

market_agent = Agent(
    role="Market Analyst",
    goal="Summarize market positioning vs competitors",
    backstory="You study global electronics markets and competitive positioning.",
    llm=groq_llm,
    verbose=False
)

tech_agent = Agent(
    role="Tech Analyst",
    goal="Infer semiconductor and manufacturing advantages",
    backstory="You understand chip fabrication and hardware supply chains.",
    llm=groq_llm,
    verbose=False
)


signal_task = Task(
    description="""
    Using scraped data, extract ONLY factual competitor signals for Samsung.
    Output must be structured.
    No explanations.
    """,
    expected_output="""
    JSON with keys:
    - strengths
    - weaknesses
    - product_gaps
    - market_position
    """,
    agent=product_agent
)


signal_crew = Crew(
    agents=[
        coordinator,
        relevance_filter,
        product_agent,
        market_agent,
        tech_agent
    ],
    tasks=[signal_task],
    verbose=False
)

# =================================================
# CREW 2: STRATEGIC INTELLIGENCE (SMALL & FOCUSED)
# =================================================

strategy_agent = Agent(
    role="Strategy Analyst",
    goal="Identify threat, opportunity, and blind spot for Samsung",
    backstory="You are a competitive strategist providing executive-level insights.",
    llm=groq_llm,
    verbose=False
)

compression_agent = Agent(
    role="Compression Agent",
    goal="Compress insights into a concise executive summary",
    backstory="You specialize in summarizing intelligence into short, actionable outputs.",
    llm=groq_llm,
    verbose=False
)


strategy_task = Task(
    description="""
    From the given competitor facts, identify the most important insights.
    """,
    expected_output="""
    Exactly three lines:
    Threat:
    Opportunity:
    Blind Spot:
    """,
    agent=strategy_agent
)


intelligence_crew = Crew(
    agents=[strategy_agent, compression_agent],
    tasks=[strategy_task],
    verbose=False
)
