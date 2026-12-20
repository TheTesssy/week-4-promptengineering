from prompts import get_prompt_version
from dotenv import load_dotenv
from google import genai

from prompts import (
    classify_sentiment,
    classify_category,
    extract_entities,
    extract_dates,
    generate_email,
    summarize_text,
    step_by_step_analysis,
    pros_and_cons,
    write_python_function,
    explain_code
)

# Load API key
load_dotenv()

# Connect to Gemini
client = genai.Client()

# Generate prompts using our 10 templates
prompts = [
    ("Sentiment Classification",
     classify_sentiment("I absolutely love this product!")),

    ("Category Classification",
     classify_category("My laptop is not working", ["Technology", "Health", "Finance"])),

    ("Entity Extraction",
     extract_entities("John lives in Lagos and works at Microsoft.", ["Person", "Location", "Company"])),

    ("Date Extraction",
     extract_dates("Our project meeting is scheduled for 20 December 2026.")),

    ("Email Generation",
     generate_email("Request a meeting", "My supervisor", "Professional")),

    ("Text Summarisation",
     summarize_text("Artificial intelligence enables computers to perform tasks that usually require human intelligence, such as learning, problem-solving and understanding language.")),

    ("Step-by-Step Analysis",
     step_by_step_analysis("What is 25 multiplied by 4?")),

    ("Pros and Cons",
     pros_and_cons("Working remotely")),

    ("Python Function Generation",
     write_python_function("Add two numbers and return the result", "add_numbers")),

    ("Code Explanation",
     explain_code("numbers = [2, 4, 6]\nprint(sum(numbers))"))
]

# Send each prompt to Gemini and print its response
for number, (name, prompt) in enumerate(prompts, start=1):

    print(f"\n{'=' * 50}")
    print(f"TEST {number}: {name}")
    print("=" * 50)

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        print(response.text)

    except Exception as error:
        print(f"Error: {error}")

print("\nAll 10 prompt tests have been processed!")


# Test prompt versioning

original_prompt = get_prompt_version(
    classify_sentiment,
    "v1",
    "I absolutely love this product!"
)

improved_prompt = get_prompt_version(
    classify_sentiment,
    "v2",
    "I absolutely love this product!"
)

print("\nVERSION 1:")
print(original_prompt)

print("\nVERSION 2:")
print(improved_prompt)
