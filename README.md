# Personal Prompt Template Library

## Project Overview

The Personal Prompt Template Library is a Python project developed to demonstrate practical prompt engineering techniques.

It contains 10 reusable prompt templates across five categories and integrates the Google Gemini API to generate AI responses.

## Project Objectives

- Create reusable prompt templates.
- Apply different prompt engineering techniques.
- Connect Python applications to an AI model through an API.
- Test prompt templates using real AI responses.
- Understand how structured prompts improve AI interactions.

## Prompt Categories

The project contains 10 prompt templates:

### 1. Classification
- `classify_sentiment()` – Identifies the sentiment of a text.
- `classify_category()` – Assigns text to a suitable category.

### 2. Extraction
- `extract_entities()` – Extracts specified entities from text.
- `extract_dates()` – Identifies dates in a text.

### 3. Generation
- `generate_email()` – Generates professional emails.
- `summarize_text()` – Produces a summary of provided text.

### 4. Reasoning
- `step_by_step_analysis()` – Requests a step-by-step analysis.
- `pros_and_cons()` – Generates advantages and disadvantages.

### 5. Code
- `write_python_function()` – Generates Python functions.
- `explain_code()` – Explains supplied Python code.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI Python SDK
- python-dotenv

## Project Structure

```text
week4_project/
│
├── prompts.py
├── test_prompts.py
├── test_api.py
├── .env
├── .gitignore
└── README.md
```

**Note:** The `.env` file stores the API key locally and must not be uploaded to GitHub.

## API Integration

The project uses the Google Gemini API to process the generated prompts and return AI responses.

The API connection was tested using `test_api.py`.

The `test_prompts.py` script sends all 10 prompt templates to Gemini and prints the responses.

## How to Run the Project

### 1. Install dependencies

```bash
pip install google-genai python-dotenv
```

### 2. Configure your API key

Create a `.env` file in the project folder and add:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key.

### 3. Run the prompt tests

```bash
python test_prompts.py
```

The script sends the 10 prompts to Gemini and displays the generated responses.

## Testing

The project has been tested in two stages:

1. Local testing to confirm that the prompt templates generate correctly.
2. API testing to confirm that Gemini receives the prompts and returns AI-generated responses.

All 10 prompt templates successfully generated responses through the Gemini API.

## Future Improvements

The following stretch goals are planned:

- Prompt versioning for comparing different prompt approaches.
- A command-line interface (CLI) for easier interaction.
- Benchmarking prompt consistency over five runs.

## Conclusion

This project demonstrates how reusable prompt templates can be created in Python and connected to a large language model through an API. It provides practical experience with prompt engineering, Python programming, and AI integration.