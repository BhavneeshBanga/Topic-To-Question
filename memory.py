import json
import os

MEMORY_FILE = "database/memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_record(record):
    memory = load_memory()
    memory.append(record)
    save_memory(memory)

def get_previous_questions(topic):
    memory = load_memory()
    return [m["question"] for m in memory if m["topic"] == topic]