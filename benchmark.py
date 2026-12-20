
from prompts import classify_sentiment, get_prompt_version

# Sample input
sample_text = "I absolutely love this product!"

# Number of tests
number_of_runs = 5

# Store generated prompts
results = []

print("PROMPT BENCHMARK")
print("=" * 35)

for run in range(1, number_of_runs + 1):

    prompt = get_prompt_version(
        classify_sentiment,
        "v2",
        sample_text
    )

    results.append(prompt)

    print(f"Run {run}: Completed")

# Check consistency
successful_runs = len(results)
unique_prompts = len(set(results))

print("\nBENCHMARK RESULTS")
print("=" * 35)
print(f"Total runs: {number_of_runs}")
print(f"Successful runs: {successful_runs}")
print(f"Unique prompts generated: {unique_prompts}")

if unique_prompts == 1:
    print("Result: Prompt generation is consistent.")
else:
    print("Result: Different prompts were generated.")
