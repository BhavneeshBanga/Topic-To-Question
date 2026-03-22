from flask import Flask, render_template, request, jsonify
import json
import re
from llm_engine import call_llm
from prompt_engine import build_prompt
from memory import add_record, get_previous_questions

app = Flask(__name__)

current_question = {}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    data = request.json
    topic = data["topic"]
    difficulty = data["difficulty"]

    global current_topic
    current_topic = topic   # store user topic

    prev = get_previous_questions(topic)

    prompt = build_prompt(topic, difficulty, prev)

    result = call_llm(prompt)

    print("\nRAW LLM OUTPUT:\n", result)

    clean = result.replace("<think>", "").replace("</think>", "").strip()

    start = clean.find("{")
    end = clean.rfind("}") + 1
    json_text = clean[start:end]

    question_data = json.loads(json_text)

    global current_question
    current_question = question_data

    return jsonify(question_data)


@app.route("/check", methods=["POST"])
def check():

    data = request.json
    user_answer = data.get("answer")

    # Safety check — question exist karta hai ya nahi
    if not current_question or "correct_answer" not in current_question:
        return jsonify({
            "error": "No active question found. Please generate a question first."
        }), 400

    correct = current_question.get("correct_answer")
    print(current_question)

    record = {
        "topic": current_topic,   # user input topic
        "question": current_question.get("question"),
        "user_answer": user_answer,
        "correct_answer": correct
    }

    add_record(record)

    return jsonify({
        "correct": user_answer == correct,
        "correct_answer": correct,
        "explanation": current_question.get("explanation")
    })


if __name__ == "__main__":
    app.run(debug=True)