# washing_machine_agent.py
# AI Agent for Hostel Washing Machine Availability (with fine-tuned LoRA model)

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# Load fine-tuned model (after running train_finetune.py)
MODEL_PATH = "./washing_machine_lora"
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForCausalLM.from_pretrained(MODEL_PATH)
model.eval()

# Simple washing machine database (simulate live status)
machine_db = {
    1: {"status": "busy", "free_in": 15},
    2: {"status": "free", "free_in": 0},
    3: {"status": "busy", "free_in": 40},
    4: {"status": "free", "free_in": 0},
}

# Function to query the model
def query_model(user_input: str):
    prompt = f"USER: {user_input}\nASSISTANT:"
    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=50,
            temperature=0.7,
            do_sample=True,
            top_p=0.9
        )
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    # Extract only assistant part
    if "ASSISTANT:" in response:
        response = response.split("ASSISTANT:")[-1].strip()
    return response

# Main agent loop
def run_agent():
    print("Hostel Washing Machine AI Agent (Fine-tuned Model)")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break

        # Ask fine-tuned model for response
        response = query_model(query)

        # (Optional) augment response with live DB info if needed
        for i in range(1, 5):
            if str(i) in query:
                data = machine_db[i]
                if "free" in response.lower() or "available" in response.lower():
                    if data["status"] == "free":
                        response = f"✅ Machine {i} is free right now."
                    else:
                        response = f"⏳ Machine {i} is busy. It will be free in {data['free_in']} minutes."
                elif "book" in response.lower() or "reserve" in response.lower():
                    if data["status"] == "free":
                        data["status"] = "busy"
                        data["free_in"] = 30
                        response = f"✅ Booked Machine {i}. Reserved for 30 minutes."
                    else:
                        response = f"❌ Machine {i} is currently busy. Try again later."

        print("Agent:", response)

if __name__ == "__main__":
    run_agent()
