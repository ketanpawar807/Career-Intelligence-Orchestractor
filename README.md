# Career Intelligence Orchestrator

A **tool-augmented, multi-agent AI system** that analyzes job descriptions and resumes, performs company research using external APIs, identifies skill gaps, and generates structured career recommendations.

This project focuses on **AI system design and orchestration**, not just prompt-based text generation.

---

## Problem Statement

Job seekers struggle to:
- Understand exact skill requirements from job descriptions
- Align their resumes with specific roles
- Identify realistic skill gaps and learning paths
- Research companies efficiently

Most existing solutions rely on **manual effort or static rules**.

---

## Solution Overview

The Career Intelligence Orchestrator solves this by using **LLMs as reasoning agents** combined with **external tools** to create a structured, repeatable workflow.

Instead of a single prompt, the system decomposes the problem into **independent AI agents**, each responsible for a specific task.

---

## System Capabilities

Given:
- Company Name  
- Job Description  
- Resume  

The system performs:

1. Company research using a web search API  
2. Skill extraction from the job description  
3. Resume-to-skill matching  
4. Skill gap analysis  
5. Actionable career recommendations  

---

## Architecture

Input Layer  
→ Agent Orchestration Layer  
→ Output Layer  

Agents include:
- Company Research Agent  
- Skill Extraction Agent  
- Resume Matching Agent  
- Skill Gap Analysis Agent  

---

## Tech Stack

- Python 3.10+
- OpenAI API
- Serper API
- python-dotenv
- Multi-agent orchestration design

---

## Project Structure

career-intelligence-orchestrator/
- main.py
- agents.py
- tools.py
- prompts.py
- config.py
- requirements.txt
- .env
- README.md

---

## Setup & Run

1. Clone the repository
2. Create a virtual environment
3. Install dependencies
4. Add API keys in `.env`
5. Run:

python main.py

---

## Example Output

- Extracted skills
- Matched skills
- Missing skills
- Learning recommendations

---

## Future Enhancements

- FastAPI backend
- Web UI
- Resume PDF parsing
- ATS resume optimization
- Cloud deployment

---

## Author

Ketan Pawar
