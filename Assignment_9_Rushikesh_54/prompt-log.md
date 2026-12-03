# AI-assisted CSV analysis
Assistant: Codex. The practical questions supplied the prompts. The response notes below summarize the generated code and the diagnosis. The three Python files preserve each stage.

1. Generate a Python function that reads a CSV and returns the mean and median of a named column.
   Response: initial.py uses csv.DictReader to select the field, converts each value with float(), and returns statistics.mean and statistics.median. For the sample scores 10, 12, 18 and 40, the results are 20 and 15.
2. Introduce a wrong data type, debug the generated function, and explain the fix.
   Response: broken.py removes float() from the comprehension. CSV fields arrive as strings, so statistics.mean cannot add them as numbers. Convert at ingestion. Keep the row number when conversion fails so the input can be corrected. The evidence appendix records the exception from this deliberately broken version.
3. Refactor the code into a well-documented, modular function with type hints.
   Response: csv_stats.py separates typed file parsing, the statistics function, and command-line handling. read_values rejects unknown fields, empty data, malformed cells and non-finite values. summarize returns a pair of floats, and main handles file and input errors.
