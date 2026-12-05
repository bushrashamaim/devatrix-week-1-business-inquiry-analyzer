# Business Inquiry Analyzer

### Devatrix Technologies — AI Engineer & Forward Deployed Engineer | Week 1 Assignment

## 1. Project Overview

Business Inquiry Analyzer is a Python-based AI application that extracts structured information from unstructured business inquiries using Google's Gemini API.

The application identifies important business details, including service, project type, budget, currency, deadline, and summary.

It converts natural-language inquiries into structured JSON and CSV records.

The project compares two prompting techniques:

- Simple Prompting
- Schema-Guided Prompting

## 2. Features

- AI-powered business inquiry analysis.
- Service and project type extraction.
- Budget and currency identification.
- Deadline extraction.
- Automatic inquiry summarization.
- Simple and Schema-Guided prompting.
- Pydantic-based data validation.
- JSON response parsing and cleaning.
- Missing information represented as null.
- Field correctness calculation.
- API response latency measurement.
- Error and failure tracking.
- CSV and JSON export.
- Automatic evaluation result recording.

## 3. Technologies Used

- Python 3.12
- Google Gemini API
- Pydantic
- Pandas
- Python-dotenv

## 4. Dataset

The project uses 24 fictional business inquiries.

| Dataset     | Records |
| ----------- | ------: |
| Development |      12 |
| Evaluation  |      12 |
| Total       |      24 |

All inquiries are synthetic and created for educational purposes.

The dataset includes different business requests, budgets, currencies, deadlines, and missing information.

## 5. Project Structure

```text
devatrix-week-1/
│
├── data/
│   ├── inquiries.csv
│   └── expected_results.csv
│
├── outputs/
│   ├── comparison_report.md
│   ├── comparison_results.csv
│   ├── evaluation_results.csv
│   └── .gitkeep
│
├── src/
│   ├── main.py
│   └── prompts.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Generated result files may also appear in the outputs folder after running the application.

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd devatrix-week-1
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

Add your Gemini API credentials:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.8-flash
```

Never upload your actual API key to GitHub.

## 7. Running the Application

The application supports two prompting approaches.

### Simple Prompting

Development dataset:

```bash
python -m src.main --approach simple --split development
```

Evaluation dataset:

```bash
python -m src.main --approach simple --split evaluation
```

### Schema-Guided Prompting

Development dataset:

```bash
python -m src.main --approach schema --split development
```

Evaluation dataset:

```bash
python -m src.main --approach schema --split evaluation
```

To process all inquiries:

```bash
python -m src.main --approach simple --split all
```

**Note:** Running the application sends requests to the Gemini API. API quota and rate limits may affect execution.

## 8. Evaluation Methodology

Both prompting approaches are evaluated using the reserved evaluation dataset.

The evaluation measures:

- **Successful Output Rate:** Percentage of attempted inquiries that produce successfully parsed and validated outputs.
- **Field Correctness:** Percentage of correctly extracted fields compared with expected answers.
- **Failure Rate:** Percentage of unsuccessful requests.
- **Average Latency:** Average processing time.

Pydantic validates the extracted data structure and expected data types.

## 9. Preliminary Evaluation Results

The following results were obtained during testing.

| Metric                      | Simple Prompt | Schema-Guided Prompt |
| --------------------------- | ------------: | -------------------: |
| Requests Attempted          |            12 |                   10 |
| Successful Outputs          |            10 |                    5 |
| Successful Output Rate      |        83.33% |               50.00% |
| Average Field Correctness\* |        46.67% |               30.00% |
| Average Latency             |      6.11 sec |            19.70 sec |

_The reported correctness averages include failed API requests as zero. Among successful outputs only, average field correctness was 56% for Simple Prompting and 60% for Schema-Guided Prompting._

### Evaluation Limitations

During testing, the Gemini API returned 503 UNAVAILABLE errors and a 429 RESOURCE_EXHAUSTED error.

The daily free-tier API quota was exceeded before all Schema-Guided evaluation requests could be completed.

Therefore, these results are preliminary and the two approaches have not been evaluated on an equal number of successful requests.

Detailed results and limitations are documented in:

`outputs/comparison_report.md`

## 10. Output Files

The application generates:

- `outputs/simple_results.csv`
- `outputs/simple_results.json`
- `outputs/schema_results.csv`
- `outputs/schema_results.json`
- `outputs/evaluation_results.csv`
- `outputs/comparison_results.csv`

These files contain extracted information and evaluation metrics when generated.

## 11. Error Handling

The application includes handling for:

- Invalid JSON responses.
- Empty AI responses.
- Pydantic validation errors.
- API request failures.
- API quota limitations.
- Empty input datasets.

Failed requests are recorded with their failure reasons.

## 12. Security

- API credentials are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- `.env.example` contains placeholder credentials only.
- Only fictional business inquiry data is used.

## 13. Author

**Bushra Shamaim**
