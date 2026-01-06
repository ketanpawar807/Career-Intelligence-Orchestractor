from agents import *

JOB_DESCRIPTION = """
Software Engineer with experience in Python, APIs, cloud services,
and machine learning. Strong problem-solving skills required.
"""

RESUME = """
I have experience in Python, basic REST APIs, and data analysis.
"""

COMPANY_NAME = "Google"

def main():
    print("\n🔍 Researching company...")
    company_info = company_research_agent(COMPANY_NAME)
    print(company_info)

    print("\n📌 Extracting skills...")
    skills = skill_extraction_agent(JOB_DESCRIPTION)
    print(skills)

    print("\n✅ Matching resume...")
    matched = resume_match_agent(RESUME, skills)
    print(matched)

    print("\n⚠️ Skill gap analysis...")
    gaps = gap_analysis_agent(RESUME, skills)
    print(gaps)

if __name__ == "__main__":
    main()
