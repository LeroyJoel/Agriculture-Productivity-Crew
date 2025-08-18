# 🌱 Agriculture Productivity Crew (Hackathon Project)

## Overview
The **Agriculture Productivity Crew** is a multi-agent AI system built with [CrewAI](https://github.com/joaomdmoura/crewAI) and powered by the **Gemini model**.  
It helps smallholder farmers and agricultural stakeholders in Africa make smarter decisions across the entire farming cycle.

## 🎯 Problem Statement
African farmers face challenges such as:
- Poor crop selection for soil & climate
- Limited irrigation and soil planning
- High pest & disease losses
- Lack of reliable market price info
- Difficulty accessing loans and subsidies  

This solution brings together **multiple AI agents** to deliver a **step-by-step farming plan** that is practical, low-cost, and localized.

## 🤖 Agents in this Crew
1. **Agri Crop Advisor** – recommends crops suited to local soil & climate  
2. **Soil & Irrigation Planner** – suggests irrigation & soil management strategies  
3. **Pest & Disease Triage** – identifies risks and affordable solutions  
4. **Market Price Scout** – fetches current market price insights  
5. **Agri-Finance Coach** – highlights loans and subsidy opportunities  
6. **Agriculture Report Aggregator** – merges all outputs into a structured report  

## 📂 Project Structure
agriculture-productivity-crew/
│
├── agents/ # Individual agent definitions
├── config/ # CrewAI YAML/JSON configs
├── outputs/ # Generated reports (Markdown/JSON)
├── README.md # Project documentation
└── main.py # Entry point to run the crew


## ⚡ Expected Output
Each run generates a structured farming plan, for example:

```markdown
🌱 Agriculture Productivity Plan (Farmer: Kaduna, Nigeria)

1. Crop Recommendation:
   - Best crops: Maize, Groundnut
   - Reason: Suitable for sandy-loam soil & rainfall

2. Soil & Irrigation Plan:
   - Irrigation: Drip irrigation, 2x per week
   - Fertilizer: Compost + NPK 15:15:15

3. Pest & Disease Management:
   - Risks: Fall Armyworm (maize)
   - Solution: Neem extract spray every 2 weeks

4. Market Outlook:
   - Maize: ₦150/kg (Kano market)
   - Groundnut: ₦200/kg (Kaduna market)

5. Finance Access:
   - Loans: BOA smallholder credit
   - Subsidy: Federal fertilizer program

🚀 Running Locally

Clone the repo

git clone https://github.com/LeroyJoel/Agriculture-Productivity-Crew
cd agriculture-productivity-crew


Install dependencies (with CrewAI)

pip install -r requirements.txt


Run the crew

python main.py


Check the output in the outputs/ folder.
