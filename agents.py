from openai import OpenAI
from config import OPENAI_API_KEY
from prompts import *
from tools import search_company

client = OpenAI(api_key=OPENAI_API_KEY)

def run_agent(prompt, content):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": content}
        ]
    )
    return response.choices[0].message.content

def company_research_agent(company_name):
    web_data = search_company(company_name)
    return run_agent(COMPANY_RESEARCH_PROMPT, web_data)

def skill_extraction_agent(job_description):
    return run_agent(SKILL_EXTRACTION_PROMPT, job_description)

def resume_match_agent(resume, skills):
    content = f"Resume:\n{resume}\n\nSkills:\n{skills}"
    return run_agent(RESUME_MATCH_PROMPT, content)

def gap_analysis_agent(resume, skills):
    content = f"Resume:\n{resume}\n\nRequired Skills:\n{skills}"
    return run_agent(GAP_ANALYSIS_PROMPT, content)
