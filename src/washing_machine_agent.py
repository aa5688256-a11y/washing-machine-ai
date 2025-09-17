# washing_machine_agent.py
# Prototype AI Agent for Hostel Washing Machine Availability

import json
import random
from datetime import datetime, timedelta

# Dummy washing machine DB (in practice, this would be live sensor data)
machine_db = {
    1: {"status": "busy", "free_in": 15},
    2: {"status": "free", "free_in": 0},
    3: {"status": "busy", "free_in": 40},
    4: {"status": "free", "free_in": 0},
}

# Simple intent classifier (replace with fine-tuned model for real use)
def classify_intent(query: str):
    query = query.lower()
    if "book" in query:
        return "book_machine"
    elif "free" in query or "status" in query or "available" in query:
        return "check_status"
    else:
        return "unknown"

# Check washing machine status
def check_status(machine_id: int):
    if machine_id not in machine_db:
        return f"Machine {machine_id} does not exist."
    data = machine_db[machine_id]
    if data["status"] == "free":
        return f"✅ Machine {machine_id} is free right now."
    else:
        return f"⏳ Machine {machine_id} is busy. It will be free in {data['free_in']} minutes."

# Book a washing machine
def book_machine(machine_id: int, user: str):
    if machine_id not in machine_db:
        return f"Machine {machine_id} does not exist."
    data = machine_db[machine_id]
    if data["status"] == "free":
        # Assume booking for 30 minutes
        data["status"] = "busy"
        data["free_in"] = 30
        return f"✅ Booked Machine {machine_id} for {user}. It will be reserved for 30 minutes."
    else:
        return f"❌ Machine {machine_id} is currently busy. Try again later."

# Main agent loop
def run_agent():
    print("Hostel Washing Machine AI Agent (Prototype)")
    print("Type 'exit' to quit.\n")

    user = "user123"
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break

        intent = classify_intent(query)
        if intent == "check_status":
            # Extract machine id (naive)
            machine_id = None
            for i in range(1, 5):
                if str(i) in query:
                    machine_id = i
            if machine_id:
                response = check_status(machine_id)
            else:
                response = "Please specify which machine (1-4)."
        elif intent == "book_machine":
            machine_id = None
            for i in range(1, 5):
                if str(i) in query:
                    machine_id = i
            if machine_id:
                response = book_machine(machine_id, user)
            else:
                response = "Please specify which machine (1-4) to book."
        else:
            response = "Sorry, I didn’t understand. You can ask about machine status or booking."

        print("Agent:", response)

if __name__ == "__main__":
    run_agent()
