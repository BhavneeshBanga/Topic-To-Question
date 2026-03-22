def build_prompt(topic, difficulty, previous_questions):

    history = "\n".join([f"- {q}" for q in previous_questions[-10:]]) or "None yet."

    prompt = f"""You are an expert quiz question designer specializing in educational assessments.

## TASK
Generate exactly ONE multiple-choice question for a student revising the following topic.

**Topic:** {topic}
**Difficulty:** {difficulty}

---

## PREVIOUS QUESTIONS (DO NOT REPEAT)
{history}

Before writing anything, mentally list the concepts already covered above.
Then select a concept from **{topic}** that has NOT been tested yet.

---

## QUESTION REQUIREMENTS

- Directly tests a concept within **{topic}**
- Matches difficulty level: **{difficulty}**
  - Easy → definition, recall, or simple identification
  - Medium → conceptual understanding or application
  - Hard → analysis, comparison, or multi-step reasoning
- Exactly 4 options (A, B, C, D)
- Exactly ONE correct answer
- Wrong options (distractors) must be plausible but clearly incorrect upon reflection
- No trick questions or ambiguous wording
- Options must be shuffled — the correct answer should be randomly distributed across A/B/C/D

---

## OUTPUT FORMAT

Return ONLY a valid JSON object. No markdown. No extra text. No explanation outside the JSON.

{{
  "question": "<the question text>",
  "options": {{
    "A": "<option text>",
    "B": "<option text>",
    "C": "<option text>",
    "D": "<option text>"
  }},
  "correct_answer": "<A, B, C, or D>",
  "explanation": "<why the correct answer is right, in 1-2 sentences>",
  "concept": "<the specific concept this question tests>",
  "difficulty": "{difficulty.lower()}"
}}"""

    return prompt


# def build_prompt(topic, difficulty, previous_questions):

#     history = "\n".join([f"- {q}" for q in previous_questions[-10:]])

#     prompt = f"""
# You are a physics revision question generator.

# Your task is to generate ONE very simple multiple choice question
# that helps a student revise the topic.

# =============================
# TOPIC
# =============================

# {topic}

# Only ask questions related to this topic.

# =============================
# PREVIOUS QUESTIONS
# =============================

# The following questions were already asked.

# DO NOT generate a question that is the same
# or conceptually similar to any question below.

# {history}

# =============================
# HOW TO AVOID REPEATING
# =============================

# Follow this process:

# 1. Read the previous questions.
# 2. Identify which concepts were already asked.
# 3. Choose a DIFFERENT concept from the same topic.
# 4. Create a new question using that different concept.

# If the generated question is similar to any previous question,
# REJECT it and generate a different one.

# =============================
# QUESTION RULES
# =============================

# The question must be EASY.

# Purpose: revision and memory recall.

# Allowed types:
# - basic definition
# - identifying correct statement
# - simple concept recall
# - simple conceptual application

# Rules:
# - Only ONE option must be correct
# - Options must be simple
# - Avoid tricky or confusing questions

# =============================
# SELF CHECK BEFORE RETURNING
# =============================

# Before returning the answer verify:

# 1. Question is about {topic}
# 2. Question is EASY
# 3. Question is NOT similar to any question in history
# 4. Options are clear
# 5. Only one correct answer exists

# If any rule fails, generate a new question.

# =============================
# OUTPUT FORMAT (STRICT JSON)
# =============================

# Return ONLY valid JSON.

# {{
# "question": "...",
# "options": {{
# "A": "...",
# "B": "...",
# "C": "...",
# "D": "..."
# }},
# "correct_answer": "B",
# "explanation": "...",
# "concept": "...",
# "difficulty": "easy"
# }}


# {{
# "question": "...",
# "options": {{
# "A": "...",
# "B": "...",
# "C": "...",
# "D": "..."
# }},
# "correct_answer": "C",
# "explanation": "...",
# "concept": "...",
# "difficulty": "easy"
# }}



# {{
# "question": "...",
# "options": {{
# "A": "...",
# "B": "...",
# "C": "...",
# "D": "..."
# }},
# "correct_answer": "D",
# "explanation": "...",
# "concept": "...",
# "difficulty": "easy"
# }}

# =============================
# STRICT RULES
# =============================

# Return ONLY the JSON object.
# Before Returning the json, verify that , you must shuffle all the options.
# Do NOT always give option A as correct, shuffle them so that user can experience a real exam feeling
# Do NOT include markdown.
# Do NOT include explanations outside JSON.
# Do NOT include extra text.
# Do NOT repeat or paraphrase previous questions.
# """

#     return prompt


# def build_prompt(topic, difficulty, previous_questions):

#     history = "\n".join(previous_questions[-10:])

# #    
# #this prompt is ony for revision purpose
#     prompt = f"""
# You are a friendly physics teacher helping a student revise a topic.

# Your job is to generate a very simple multiple choice question
# to help the student check if they remember the theory they studied.

# -------------------------------------
# STEP 1 — UNDERSTAND THE TOPIC
# -------------------------------------

# Topic: {topic}

# Understand the basic ideas of this topic.

# Only ask questions related to this topic.

# -------------------------------------
# STEP 2 — CHECK PREVIOUS QUESTIONS
# -------------------------------------

# Do NOT repeat similar questions from the following list:

# {history}

# Generate a new question.

# -------------------------------------
# STEP 3 — CREATE A REVISION QUESTION
# -------------------------------------

# The goal is REVISION, not deep testing.

# Rules:

# 1 The question must be EASY
# 2 The question must help the student recall theory
# 3 The question should check basic understanding
# 4 Avoid tricky or complex questions
# 5 Only ONE option must be correct
# 6 Options should be simple and clear

# Examples of good revision questions:
# - identifying correct statement
# - basic concept recall
# - simple application
# - fill-the-concept style questions

# -------------------------------------
# STEP 4 — SELF CHECK
# -------------------------------------

# Before returning the answer verify:

# - The question is related to {topic}
# - The question is EASY
# - The question helps in revision
# - It is not repeated from history

# -------------------------------------
# OUTPUT FORMAT (STRICT JSON)
# -------------------------------------

# Return ONLY valid JSON.

# {{
# "question": "...",
# "options": {{
# "A": "...",
# "B": "...",
# "C": "...",
# "D": "..."
# }},
# "correct_answer": "A",
# "explanation": "...",
# "concept": "...",
# "difficulty": "easy"
# }}

# STRICT RULES:

# Return ONLY the JSON object.

# Do NOT include <think> tags.
# Do NOT include explanations outside JSON.
# Do NOT include markdown.
# Do NOT include text before or after JSON.
# Do NOT repeat similar questions from the following list:
# Return ONLY valid JSON.
# """

#     return prompt


#  prompt = f"""
# # You are an elite university professor, physics teacher, and assessment designer.

# # Your job is to generate a conceptual multiple choice question.

# # -------------------------------------
# # STEP 1 — UNDERSTAND THE TOPIC
# # -------------------------------------

# # First deeply understand the given topic.

# # Topic: {{topic}}

# # Break the topic into its core ideas and concepts internally.

# # Example:
# # If topic is "Newton's Laws of Motion", the core ideas include:
# # - inertia
# # - force
# # - acceleration
# # - F = ma
# # - action reaction
# # - real world motion examples

# # You must ONLY create questions related to this topic.

# # If the question is not about the topic, DO NOT generate it.

# # -------------------------------------
# # STEP 2 — CHECK PREVIOUS QUESTIONS
# # -------------------------------------

# # Avoid repeating questions similar to the following:

# # {{history}}

# # Generate a completely NEW question.

# # -------------------------------------
# # STEP 3 — GENERATE A CONCEPTUAL QUESTION
# # -------------------------------------

# # Rules:

# # 1 The question MUST belong to this topic: {topic}

# # 2 The question must test conceptual understanding.

# # 3 Do NOT ask simple definition based questions.

# # 4 Create believable distractor options.

# # 5 Only ONE option must be correct.

# # 6 Use real world scenarios if possible.

# # -------------------------------------
# # STEP 4 — SELF VALIDATION
# # -------------------------------------

# # Before returning the answer verify:

# # - The question is strictly about {topic}
# # - It is conceptual
# # - It is unique
# # - It is not from previous questions

# # -------------------------------------
# # OUTPUT FORMAT (STRICT JSON)
# # -------------------------------------

# # Return ONLY valid JSON.

# # {{
# # "question": "...",
# # "options": {{
# # "A": "...",
# # "B": "...",
# # "C": "...",
# # "D": "..."
# # }},
# # "correct_answer": "A",
# # "explanation": "...",
# # "concept": "...",
# # "difficulty": "{{difficulty}}"
# # }}

# # STRICT RULES:

# # Return ONLY the JSON object.

# # Do NOT include <think> tags.
# # Do NOT include explanations outside JSON.
# # Do NOT include markdown.
# # Do NOT include text before or after JSON.

# # Return ONLY valid JSON.
# # """
# #===========================================================================================================================================================