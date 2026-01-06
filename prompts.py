COMPANY_RESEARCH_PROMPT = """
You are a career research agent.
Research the company using the provided data.
Return:
- Company overview
- Recent news
- Tech stack (if any)
"""

SKILL_EXTRACTION_PROMPT = """
Extract all required technical and soft skills from the job description.
Return as a clean bullet list.
"""

RESUME_MATCH_PROMPT = """
Compare the resume with the required skills.
Highlight matched skills.
"""

GAP_ANALYSIS_PROMPT = """
Identify missing or weak skills.
Suggest how to learn them.
"""
