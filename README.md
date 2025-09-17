This repository contains the source code and documentation for my AI Agent Prototype, created as part of the intern application process.

Name: Ayushi Agrawal

University: IIT DElHI

Department: CIVIL ENGINEERING3

Project Overview
This project's goal was to build an AI agent that can reason, plan, and execute a task to automate a manual process. The chosen task was to solve a common problem for hostel residents: wasting time checking if washing machines are free. My AI agent automates this by providing real-time status updates and allowing users to book machines.

The agent is built with the following core features:

Problem-Solving: It helps hostel residents by telling them whether a washing machine is free, when it will be available, and allowing them to book a machine for a specific time.

Fine-tuned Model: The agent uses a fine-tuned model specialized for hostel washing machine queries. I chose to fine-tune using LoRA (parameter-efficient) on an open-source model like LLaMA 2–7B or Mistral to improve its accuracy and reliability for this specific task.

Backend Components: The agent's backend includes a simulated database (CSV/JSON) to store washing machine status and an LLM-based AI agent to interpret user queries and map them to database lookups.

User Interface: The agent interacts with users through a simple Command Line Interface (CLI) or a chat UI.

Deliverables
This repository includes the following deliverables as required by the assignment:

Source Code: The complete source code for the prototype.

AI Agent Architecture Document: A document detailing the agent's design, including its components, the interaction flow, and the models used.

Data Science Report: This report covers the fine-tuning setup (data, method, and results), the evaluation methodology and outcomes, and the interaction logs with the AI agent.

Setup and Usage
Prerequisites:

Python [version]

Required libraries: huggingface-hub, peft, transformers, datasets, pandas (for CSV/JSON handling), and torch (or another deep learning framework).

Installation:

Clone this repository: git clone [Your Repository URL]

Navigate to the project directory: cd [Project Directory Name]

Install the required packages: pip install -r requirements.txt

How to Run the Agent:

Ensure your simulated database file (e.g., machines.json or machines.csv) is correctly configured.

Run the main script: python main.py

Follow the on-screen prompts to interact with the agent.

Contact
For any questions or further information, you can reach me at:
ce1230297@iitd.ac.in