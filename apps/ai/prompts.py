from apps.research.models import ResearchProject


def competitor_prompt(project: ResearchProject) -> str:
    return (
        "Return JSON with keys direct_competitors and indirect_competitors. "
        "Each item must include name, website, description, pricing_model, target_audience. "
        f"Startup name: {project.name}. Website: {project.website}. Idea: {project.idea_description}."
    )


def trend_prompt(project: ResearchProject) -> str:
    return (
        "Return JSON with key trends containing a list of trend objects. "
        "Each item must include title, summary, opportunity, risk, and category. "
        f"Startup name: {project.name}. Industry: {project.industry}. Idea: {project.idea_description}."
    )


def swot_prompt(project: ResearchProject) -> str:
    return (
        "Return JSON with keys strengths, weaknesses, opportunities, and threats, each as a list of concise strings. "
        f"Startup name: {project.name}. Idea: {project.idea_description}. Industry: {project.industry}."
    )


def report_prompt(project: ResearchProject) -> str:
    return (
        "Return JSON with keys market_overview, competitor_analysis, swot_summary, recommendations, and risk_assessment. "
        f"Startup name: {project.name}. Idea: {project.idea_description}."
    )
