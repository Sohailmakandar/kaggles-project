🏥 Symptom & Resource Navigation Agent (SRNA)

Capstone Project for the 5-Day AI Agents Intensive Course (Agents for Good Track)

🎯 Project Overview

The Symptom & Resource Navigation Agent (SRNA) is a Multi-Agent System (MAS) designed to improve healthcare access and efficiency, particularly in underserved communities. It provides conversational, risk-stratified triage guidance and connects users to the most appropriate, localized resources (e.g., telehealth, clinics, or emergency services).

💡 Problem, Solution, and Value Pitch

Problem

The complexity of the healthcare system leads to two major issues:

Inappropriate Care: Users often resort to costly, low-acuity Emergency Room visits due to fear or lack of immediate guidance.

Delayed Care: Individuals struggle to quickly determine the urgency of their symptoms or find accessible, local, and appropriate care options (like free clinics).

Solution

The SRNA acts as an intelligent, 24/7 digital concierge. It uses a sequence of specialized agents to move from unstructured user input to a structured, actionable recommendation. The core safety mechanism is a dedicated, non-LLM Custom Tool used for risk calculation, ensuring reliable triage before resource search.

Value

This system is projected to reduce the strain on emergency facilities by diverting a significant percentage of low-acuity cases. It provides reliable initial guidance, democratizing access to preliminary health information and resource connection for all users, regardless of insurance status or time of day.

⚙️ Agent Architecture (Multi-Agent System)

The SRNA is built on a sequential multi-agent architecture to ensure safety, accuracy, and efficient resource utilization.

Agent

Core Technology & Role

Function

1. Triage Agent

Gemini (LLM) & Context Compaction

Acts as the conversational interface. It uses the LLM's superior reasoning to extract critical, structured data (symptoms, severity, age, city) from the user's free-text input and stores it in the Session Memory.

2. Risk Assessment Agent

Custom Tool (Rule-Based)

Executes the custom Python function calculate_risk_score(). This agent takes the structured data from memory and applies predefined, deterministic medical logic to assign a HIGH, MEDIUM, or LOW risk level. This ensures safety is not solely reliant on LLM generation.

3. Resource Agent

Built-in Tool (Google Search)

Receives the calculated risk level. It uses the Google Search tool to construct a precise, contextualized query (e.g., "Nearest Hospital ER in Austin, TX" for HIGH risk) and finds up-to-date, localized contact information.

4. Orchestrator

ADK Runtime & Session Management

Manages the sequential flow between agents and maintains the Session Memory, allowing for long-running operations and context continuity across user interactions.

✨ Features Implemented (Minimum of 3)

This project demonstrates four core concepts from the course:

Multi-Agent System: A clear, three-stage sequential flow.

Custom Tools: Implementation of calculate_risk_score for deterministic, safety-critical logic.

Built-in Tools: Use of simulated Google Search for resource grounding.

Sessions & Memory: Use of self.session_memory to pass and update state data (symptoms, risk score) between agents, enabling contextual follow-up.

🛠️ Setup and Running the Code

The main logic resides in health_agent_system.py.

Prerequisites

Python 3.8+

The asyncio library (standard with Python)

Local Execution

Clone this repository (or save the code above):

# If using Git
git clone [YOUR_GITHUB_REPO_URL]
cd capstone-health-agent


Run the main Python file:

python health_agent_system.py


Expected Output

The console output will trace the flow of information through the three agents and will culminate in the final recommendation:

************************************************************
          Symptom & Resource Navigation Agent Started
************************************************************
Session initialized with query: 'I've had a really bad headache and a high fever for two days now, and I live in Austin, TX. I'm 35.'

--- Triage Agent: Gathering Initial Data (Powered by Gemini) ---
Triage Complete. Extracted: {'symptoms': 'severe headache and high fever', 'severity_level': 8, 'age': 35, 'city': 'Austin, TX'}

--- Risk Assessment Agent: Executing Custom Tool ---
Risk Assessment Complete. Result: {'risk_score': 2, 'risk_level': 'MEDIUM', 'initial_recommendation': 'Urgent attention recommended. Visit an Urgent Care clinic within 4 hours.'}

--- Resource Agent: Finding Local Resources ---

--- Resource Agent Calling Google Search Tool ---
Search Query: 'Urgent Care Clinics in Austin, TX accepting new patients'

============================================================
                      FINAL RECOMMENDATION
============================================================
Based on your symptoms and the determined **MEDIUM Risk Level**:
Urgent attention recommended. Visit an Urgent Care clinic within 4 hours.

Here are the top resources found for Austin, TX:
1. **St. Jude's 24/7 ER**: High-priority care, 5 miles away. (Link: [https://hospital.org](https://hospital.org))
2. **City Urgent Care (Open until 10 PM)**: Low wait times for minor injuries and illnesses. (Link: [https://urgentcare.com](https://urgentcare.com))
3. **Community Telehealth Hotline (Free)**: Available 24/7 for consultation. (Link: tel:1-800-HELPNOW)
============================================================


This document is ready to be used as the primary documentation for your capstone project submission.