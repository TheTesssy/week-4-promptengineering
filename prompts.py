
def classify_sentiment(text, labels=None):
    if labels is None:
        labels = ["POSITIVE", "NEGATIVE", "NEUTRAL"]

    labels_str = ", ".join(labels)

    return f"""
    Classify the sentiment of the following text.

    Reply with ONLY one of these labels: {labels_str}
    No explanation needed.

    Text: {text}

    Classification:
    """

def classify_category(text, categories):
    categories_str = ", ".join(categories)

    return f"""
    Classify the following text into exactly
    one of these categories: {categories_str}.

    Return only the category name.

    Text: {text}

    Category:
    """

def extract_entities(text, entity_types):
    types_str = ", ".join(entity_types)

    return f"""
Extract these entity types from the text: {types_str}.

Return only valid JSON.
Use null for any entity that is not found.
Do not guess.

Text: {text}

JSON:
"""


def extract_dates(text):
    return f"""
Extract all dates and times mentioned in the text.

Return only valid JSON.
Include the original date wording and its context.
Do not invent missing information.

Text: {text}

JSON:
"""


def generate_email(purpose, recipient, tone):
    return f"""
Write an email using the following details.

Purpose: {purpose}
Recipient: {recipient}
Tone: {tone}

Include a suitable subject line.
Make the email clear, polite, and professional.
Do not add details that were not provided.

Email:
"""


def summarize_text(text, word_limit=100):
    return f"""
Summarize the following text in no more than {word_limit} words.
Keep the main ideas and important facts.
Do not add information that is not in the text.

Text: {text}

Summary:
"""


def step_by_step_analysis(problem):
    return f"""
Analyze the following problem.
Explain the solution in clear, numbered steps.
Keep the explanation simple and include the final answer.

Problem: {problem}

Analysis:
"""


def pros_and_cons(topic):
    return f"""
List the main advantages and disadvantages of the following topic.

Topic: {topic}

Use two headings: Pros and Cons.
Give clear, balanced points.
Do not invent facts.

Response:
"""


def write_python_function(task, function_name):
    return f"""
Act as an experienced Python developer.

Write a Python function for this task: {task}
Use this function name: {function_name}

Include:
- Clear and readable code
- Comments where useful
- An example input and output
- A short beginner-friendly explanation

Code:
"""


def explain_code(code):
    return f"""
Explain the following Python code to a beginner.

Explain what it does, how the important parts work,
and what output it produces.
Use simple language.

Code:
{code}

Explanation:
"""

def get_prompt_version(prompt_function, version="v1", *args, **kwargs):
    """
    Return a prompt using the selected version.
    """

    prompt = prompt_function(*args, **kwargs)

    if version == "v1":
        return prompt

    elif version == "v2":
        return (
            "Follow the instruction carefully. "
            "Be accurate, clear, and avoid making up information.\n\n"
            + prompt
        )

    else:
        raise ValueError("Version must be 'v1' or 'v2'")
