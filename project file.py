import asyncio
import json

# --- 1. Custom Tool Implementation (Required Feature) ---
# This simulates a non-LLM, rule-based function used by the Risk Assessment Agent.
def calculate_risk_score(symptoms: str, severity_level: int, age: int) -> dict:
    """
    Analyzes symptoms and demographics to assign a risk score.
    This simulates a dedicated, reliable, non-LLM tool for medical triage safety.
    """
    score = 0
    symptoms = symptoms.lower()

    # Rule 1: High-risk symptoms
    if "chest pain" in symptoms or "shortness of breath" in symptoms or "sudden vision loss" in symptoms:
        score += 4
    # Rule 2: Moderate-risk symptoms with high severity
    if "fever" in symptoms and severity_level >= 7:
        score += 2
    # Rule 3: Age-related vulnerability
    if age >= 65 and score > 0:
        score += 1
    # Rule 4: Simple, low-acuity complaint
    if score == 0 and severity_level < 4:
        score = 1

    # Map score to risk level and initial recommendation
    if score >= 4:
        risk_level = "HIGH"
        recommendation = "Immediate call to emergency services. Do not delay."
    elif 2 <= score < 4:
        risk_level = "MEDIUM"
        recommendation = "Urgent attention recommended. Visit an Urgent Care clinic within 4 hours."
    else:
        risk_level = "LOW"
        recommendation = "Symptoms manageable at home. Contact primary care physician for follow-up."

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "initial_recommendation": recommendation
    }

# --- 2. Built-in Tool Simulation (Google Search) ---
# This function simulates the Resource Agent's use of the google:search tool.
async def search_local_resources(risk_level: str, city: str):
    """
    Simulates using the Google Search tool to find relevant, localized resources.
    The query is tailored based on the determined risk level.
    """
    print(f"\n--- Resource Agent Calling Google Search Tool ---")

    if risk_level == "HIGH":
        query = f"Nearest Hospital Emergency Room in {city} open now"
    elif risk_level == "MEDIUM":
        query = f"Urgent Care Clinics in {city} accepting new patients"
    else: # LOW
        query = f"Free or Low-Cost Community Health Clinics in {city}"

    # In a real ADK environment, the following lines would execute the search API:
    # search_results = await google:search(queries=[query])

    # Placeholder for demonstrating expected structured output:
    print(f"Search Query: '{query}'")
    await asyncio.sleep(0.5) # Simulate network delay

    # Sample resource data for demonstration purposes
    return [
        {"title": "St. Jude's 24/7 ER", "link": "https://hospital.org", "snippet": "High-priority care, 5 miles away."},
        {"title": "City Urgent Care (Open until 10 PM)", "link": "https://urgentcare.com", "snippet": "Low wait times for minor injuries and illnesses."},
        {"title": "Community Telehealth Hotline (Free)", "link": "tel:1-800-HELPNOW", "snippet": "Available 24/7 for consultation."}
    ]

# --- 3. Multi-Agent System Definition ---

class TriageAgent:
    """Agent 1: Gathers initial symptom data from the user using an LLM (Gemini)."""
    def __init__(self, gemini_model):
        self.model = gemini_model

    async def gather_info(self, session_data: dict) -> dict:
        # Simulate an LLM interaction to extract structured data
        print("\n--- Triage Agent: Gathering Initial Data (Powered by Gemini) ---")
        await asyncio.sleep(0.5)

        # Assuming user input is already processed into a structured format by the LLM
        # This interaction represents the Orchestrator/Triage Agent flow.
        user_input = session_data["initial_query"]
        
        # Simulate LLM extracting required parameters from the user's free-text input
        # Note: The actual prompt would instruct Gemini to extract these fields.
        extracted_data = {
            "symptoms": "severe headache and high fever",
            "severity_level": 8, # 1-10
            "age": 35,
            "city": "Austin, TX"
        }
        
        # Update session memory
        session_data.update(extracted_data)
        print(f"Triage Complete. Extracted: {extracted_data}")
        return session_data

class RiskAssessmentAgent:
    """Agent 2: Executes the custom tool to assign a risk score."""
    def __init__(self):
        self.custom_tool = calculate_risk_score

    async def assess_risk(self, session_data: dict) -> dict:
        print("\n--- Risk Assessment Agent: Executing Custom Tool ---")
        await asyncio.sleep(0.3)

        # Calls the custom, non-LLM, rule-based function
        risk_output = self.custom_tool(
            session_data["symptoms"],
            session_data["severity_level"],
            session_data["age"]
        )
        
        # Update session memory
        session_data.update(risk_output)
        print(f"Risk Assessment Complete. Result: {risk_output}")
        return session_data

class ResourceAgent:
    """Agent 3: Uses the risk score and location to find relevant resources using Google Search."""
    async def find_resources(self, session_data: dict) -> str:
        risk_level = session_data["risk_level"]
        city = session_data["city"]

        print("\n--- Resource Agent: Finding Local Resources ---")

        # Calls the simulated built-in Google Search Tool
        resources = await search_local_resources(risk_level, city)
        
        # Final response generation
        final_message = f"Based on your symptoms and the determined **{risk_level} Risk Level**:\n"
        final_message += f"{session_data['initial_recommendation']}\n\n"
        final_message += f"Here are the top resources found for {city}:\n"
        
        for i, res in enumerate(resources):
            final_message += f"{i+1}. **{res['title']}**: {res['snippet']} (Link: {res['link']})\n"
        
        return final_message

# --- 4. Main Orchestration and Session Memory (Multi-Step Flow) ---

class NavigationSystem:
    """Simulates the main ADK runtime, managing session state and orchestration."""
    def __init__(self):
        # Initializing Agents
        self.triage_agent = TriageAgent(gemini_model="gemini-2.5-flash-preview-09-2025")
        self.risk_agent = RiskAssessmentAgent()
        self.resource_agent = ResourceAgent()
        
        # Session & Memory Simulation (Required Feature)
        self.session_memory = {}
        
    async def run_flow(self, user_query: str):
        print("************************************************************")
        print("          Symptom & Resource Navigation Agent Started")
        print("************************************************************")

        # Initialize/Update Session Memory
        session_id = "user_session_123" # Use a UUID in a real app
        self.session_memory[session_id] = {"initial_query": user_query}
        print(f"Session initialized with query: '{user_query}'")
        
        current_data = self.session_memory[session_id]

        # STEP 1: Triage Agent runs
        current_data = await self.triage_agent.gather_info(current_data)
        
        # STEP 2: Risk Assessment Agent runs
        current_data = await self.risk_agent.assess_risk(current_data)

        # STEP 3: Resource Agent runs
        final_response = await self.resource_agent.find_resources(current_data)
        
        # Store final state in memory (optional for long-term review)
        self.session_memory[session_id].update({"final_response": final_response})
        
        print("\n============================================================")
        print("                      FINAL RECOMMENDATION")
        print("============================================================")
        print(final_response)
        print("============================================================")
        
        # Example of Long Term Memory/Session tracking
        # print("\nFinal Session State (Memory Dump):\n", json.dumps(self.session_memory[session_id], indent=2))


async def main():
    # Example user query
    user_query = "I've had a really bad headache and a high fever for two days now, and I live in Austin, TX. I'm 35."
    
    system = NavigationSystem()
    await system.run_flow(user_query)

if __name__ == "__main__":
    # Ensure all agents run asynchronously within the simulation
    asyncio.run(main())