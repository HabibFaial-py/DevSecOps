import json
import os
from crewai import Agent, Crew, LLM, Task


def run_agent_audit(missing_vars: list[str], secrets_found: list[dict]) -> str:
    """Takes local raw findings and runs 1 CrewAI agent to generate prioritized recommendations."""

    # Configure Gemini 1.5 Flash LLM
    gemini_llm = LLM(
        model="gemini/gemini-2.5-flash-lite", 
        api_key=os.getenv("GEMINI_API_KEY")
    )

    auditor = Agent(
        role="DevOps Health Auditor",
        goal="Synthesize raw environment variable scans into a brief, clear developer remediation summary.",
        backstory="You are an expert SRE who helps developers fix missing environment setups and security issues.",
        llm=gemini_llm,
        verbose=False,
    )

    input_data = {
        "missing_environment_variables": missing_vars,
        "hardcoded_secrets_detected": secrets_found,
    }

    audit_task = Task(
        description=(
            f"Analyze this raw scan data: {json.dumps(input_data)}. "
            "Write a concise 3-bullet-point action plan guiding the developer on what to add to .env "
            "and which security issues to fix immediately."
        ),
        expected_output="3 bullet points outlining exact fixes.",
        agent=auditor,
    )

    crew = Crew(agents=[auditor], tasks=[audit_task])
    result = crew.kickoff()
    return str(result)