# Business Inquiry Analyzer

## Prompt Comparison Report

### 1. Objective

The objective of this project is to compare Simple Prompting and Schema-Guided Prompting for extracting structured information from fictional business inquiries using the Gemini API.

The system extracts service, project type, budget, currency, deadline, and summary from natural-language business inquiries.

### 2. Prompting Approaches

#### Approach 1: Simple Prompting

- Uses basic natural-language instructions.
- Requests structured JSON output.
- Allows flexibility in the AI response.
- May produce inconsistent or incomplete results.

#### Approach 2: Schema-Guided Prompting

- Defines a specific JSON structure.
- Specifies expected fields and data types.
- Provides clear instructions for missing information.
- Prohibits inventing unavailable information.
- Aims to improve output consistency.

### 3. Dataset

The project uses 24 fictional business inquiries.

| Dataset     | Records |
| ----------- | ------: |
| Development |      12 |
| Evaluation  |      12 |
| Total       |      24 |

The evaluation dataset is separate from the development dataset.

### 4. Evaluation Metrics

The following metrics are used:

1. Successful Output Rate
2. Field Correctness
3. API Failure Rate
4. Average Response Latency

Pydantic validation is used to check the structure and data types of AI-generated responses.

### 5. Experimental Results

Both prompting approaches were tested using the reserved evaluation dataset.

| Metric                      | Simple Prompt | Schema-Guided Prompt |
| --------------------------- | ------------: | -------------------: |
| Requests Attempted          |            12 |                   12 |
| Successful Outputs          |            10 |                    7 |
| Failed Requests             |             2 |                    5 |
| Successful Output Rate      |        83.33% |               58.33% |
| Average Field Correctness\* |        46.67% |               36.67% |
| Average Latency             |      6.11 sec |            16.75 sec |

_Average field correctness includes failed API requests as zero._

For successful outputs only, average field correctness was:

- Simple Prompt: 56%
- Schema-Guided Prompt: 62.86%

### 6. API Limitations and Failures

During evaluation, the Gemini API returned:

- 503 UNAVAILABLE: Temporary model high-demand errors.
- 429 RESOURCE_EXHAUSTED: Daily free-tier API request quota exceeded.
- 404 NOT_FOUND: The previously configured model was unavailable to new users.

The model configuration was updated to `gemini-3.5-flash-lite`, and the remaining evaluation inquiries (IDs 23 and 24) were successfully processed.

Final evaluation results contain all 12 records for each prompting approach.

The Schema-Guided approach produced 7 successful outputs and 5 failed outputs. The Simple Prompt approach produced 10 successful outputs and 2 failed outputs.

All failures are documented in the evaluation results rather than counted as successful outputs.

### 7. Validation and Error Handling

The application includes:

- JSON response parsing.
- Pydantic data validation.
- Handling of missing information.
- Invalid JSON response handling.
- Empty response handling.
- API error handling.
- Empty dataset handling.
- CSV and JSON result export.
- Evaluation of selected inquiry IDs.

Missing values are represented as null rather than invented.

### 8. Conclusion

Based on the final evaluation results, Simple Prompting achieved a higher successful output rate and lower average latency than Schema-Guided Prompting.

Simple Prompting achieved an 83.33% successful output rate, while Schema-Guided Prompting achieved 58.33%.

Schema-Guided Prompting achieved slightly higher field correctness among successful outputs only (62.86% compared with 56%).

These results show that structured prompting does not automatically guarantee better extraction accuracy or API reliability. Performance also depends on model responses and API availability.

### 9. Project Files

- `data/inquiries.csv` — Business inquiry dataset.
- `data/expected_results.csv` — Expected evaluation answers.
- `src/main.py` — Main application and evaluation logic.
- `src/prompts.py` — Prompt templates.
- `outputs/evaluation_results.csv` — Actual evaluation records.
- `outputs/comparison_results.csv` — Comparison metrics.
- `requirements.txt` — Python dependencies.
- `.env.example` — Environment variable template.

### 10. Final Note

This project demonstrates the practical use of prompt engineering, structured data extraction, Pydantic validation, Gemini API integration, error handling, evaluation metrics, and comparison of prompting approaches.
