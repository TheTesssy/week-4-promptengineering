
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
    explain_code,
    get_prompt_version
)

load_dotenv()
client = genai.Client()

prompt_options = {
    1: ("Sentiment Classification", classify_sentiment),
    2: ("Category Classification", classify_category),
    3: ("Entity Extraction", extract_entities),
    4: ("Date Extraction", extract_dates),
    5: ("Email Generation", generate_email),
    6: ("Text Summarisation", summarize_text),
    7: ("Step-by-Step Analysis", step_by_step_analysis),
    8: ("Pros and Cons", pros_and_cons),
    9: ("Python Function Generation", write_python_function),
    10: ("Code Explanation", explain_code)
}

print("\nPERSONAL PROMPT LIBRARY")
print("=" * 35)

for number, (name, function) in prompt_options.items():
    print(f"{number}. {name}")

choice_text = input("\nChoose a prompt (1-10): ")

if not choice_text.isdigit():
    print("Please enter a number.")

else:
    choice = int(choice_text)

    if choice not in prompt_options:
        print("Invalid choice. Select a number from 1 to 10.")

    else:
        name, selected_function = prompt_options[choice]

        print(f"\nYou selected: {name}")

        version = input("Choose version (v1 or v2): ").strip().lower()

        if version not in ["v1", "v2"]:
            print("Invalid version.")

        else:
            user_input = input("\nEnter your text or request: ")

            prompt = get_prompt_version(
                selected_function,
                version,
                user_input
            )

            print("\nGENERATED PROMPT")
            print("=" * 35)
            print(prompt)

            send = input("\nSend to Gemini? (yes/no): ").strip().lower()

            if send == "yes":
                try:
                    response = client.models.generate_content(
                        model="gemini-3.8-flash",
                        contents=prompt
                    )

                    print("\nGEMINI RESPONSE")
                    print("=" * 35)
                    print(response.text)

                except Exception as error:
                    print("\nGemini request failed.")
                    print(error)

            else:
                print("\nPrompt generated successfully without an API request.")
