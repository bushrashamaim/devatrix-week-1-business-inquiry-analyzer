import os
import json
import time
import argparse
import pandas as pd

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from typing import Optional

from src.prompts import simple_prompt, schema_guided_prompt


# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)


# Expected output structure
class BusinessInquiry(BaseModel):

    service: Optional[str] = None
    project_type: Optional[str] = None
    budget: Optional[float] = None
    currency: Optional[str] = None
    deadline: Optional[str] = None
    summary: str


# Parse and validate AI response
def parse_ai_response(response_text):

    if not response_text:
        raise ValueError("Empty response received from AI")

    cleaned_response = response_text.strip()

    # Remove Markdown code fences
    if cleaned_response.startswith("```"):
        cleaned_response = cleaned_response.replace("```json", "")
        cleaned_response = cleaned_response.replace("```", "")
        cleaned_response = cleaned_response.strip()

    # Convert JSON into Python dictionary
    result = json.loads(cleaned_response)

    # Validate using Pydantic
    validated = BusinessInquiry(**result)

    return validated.model_dump()


# Analyze one inquiry
def analyze_inquiry(inquiry_text, approach):

    if approach == "simple":
        prompt = simple_prompt(inquiry_text)

    elif approach == "schema":
        prompt = schema_guided_prompt(inquiry_text)

    else:
        raise ValueError("Unknown approach")

    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    return parse_ai_response(response.text)


# Find missing information
def get_missing_information(result):

    fields = [
        "service",
        "project_type",
        "budget",
        "currency",
        "deadline"
    ]

    missing = []

    for field in fields:

        if result.get(field) is None:
            missing.append(field)

    return missing


# Compare AI output with expected answer
def calculate_correctness(actual, expected):

    fields = [
        "service",
        "project_type",
        "budget",
        "currency",
        "deadline"
    ]

    correct = 0

    for field in fields:

        actual_value = actual.get(field)
        expected_value = expected.get(field)

        if pd.isna(expected_value):
            expected_value = None

        if pd.isna(actual_value):
            actual_value = None

        if isinstance(actual_value, (int, float)):
            if isinstance(expected_value, (int, float)):
                if actual_value == expected_value:
                    correct += 1

        elif actual_value == expected_value:
            correct += 1

    return round((correct / len(fields)) * 100, 2)


# Save evaluation results
def save_evaluation(record):

    os.makedirs("outputs", exist_ok=True)

    output_file = "outputs/evaluation_results.csv"

    columns = [
        "inquiry_id",
        "approach",
        "split",
        "valid_json",
        "field_correctness",
        "latency_seconds",
        "failure_reason"
    ]

    new_data = pd.DataFrame([record])

    if os.path.exists(output_file):

        old_data = pd.read_csv(output_file)

        # Support older evaluation CSV files
        for column in columns:

            if column not in old_data.columns:
                old_data[column] = None

        old_data = old_data[columns]

        # Avoid duplicate records
        old_data = old_data[
            ~(
                (old_data["inquiry_id"] == record["inquiry_id"]) &
                (old_data["approach"] == record["approach"])
            )
        ]

        new_data = pd.concat(
            [old_data, new_data],
            ignore_index=True
        )

    new_data.to_csv(output_file, index=False)


# Save successful AI results
def save_results(results, approach):

    os.makedirs("outputs", exist_ok=True)

    if not results:
        print("No successful results to save.")
        return

    filename = f"outputs/{approach}_results"

    pd.DataFrame(results).to_csv(
        filename + ".csv",
        index=False
    )

    with open(filename + ".json", "w", encoding="utf-8") as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Results saved successfully!")


# Generate automatic comparison report
def generate_comparison_report():

    file_path = "outputs/evaluation_results.csv"

    if not os.path.exists(file_path):
        print("Evaluation results not found.")
        return

    df = pd.read_csv(file_path)

    if "split" not in df.columns:
        print("Split information is missing.")
        return

    # Use only evaluation records
    df = df[df["split"] == "evaluation"]

    if df.empty:
        print("No evaluation results available.")
        return

    report = []

    for approach in ["simple", "schema"]:

        data = df[df["approach"] == approach]

        if data.empty:
            continue

        total = len(data)

        successful = data["valid_json"].astype(str).str.lower().eq("true").sum()

        valid_rate = (successful / total) * 100

        accuracy = data["field_correctness"].mean()

        latency = data["latency_seconds"].mean()

        report.append({

            "Approach": approach,

            "Total Records": total,

            "Successful Outputs": int(successful),

            "Valid Output Rate (%)": round(valid_rate, 2),

            "Average Field Correctness (%)": round(accuracy, 2),

            "Average Latency (seconds)": round(latency, 2)

        })

    if len(report) < 2:

        print("Both approaches are required for comparison.")

        return

    report_df = pd.DataFrame(report)

    report_df.to_csv(
        "outputs/comparison_results.csv",
        index=False
    )

    print("\n========== COMPARISON RESULTS ==========")

    print(report_df.to_string(index=False))

    print("\nComparison saved successfully!")


# Main program
def main():

    parser = argparse.ArgumentParser(
        description="Business Inquiry Analyzer"
    )

    parser.add_argument(
        "--approach",
        choices=["simple", "schema"],
        required=True
    )

    parser.add_argument(
        "--split",
        choices=["development", "evaluation", "all"],
        default="development"
    )

    parser.add_argument(
        "--ids",
        nargs="+",
        type=int,
        help="Run only selected inquiry IDs"
    )

    args = parser.parse_args()

    # Read inquiry dataset
    df = pd.read_csv("data/inquiries.csv")

    if df.empty:

        print("Input dataset is empty.")

        return

    # Read expected answers
    expected_df = pd.read_csv("data/expected_results.csv")

    if args.split != "all":

        df = df[df["split"] == args.split]

    # Run only selected inquiry IDs when --ids is provided
    if args.ids:
        df = df[df["inquiry_id"].isin(args.ids)]

    if df.empty:

        print("No inquiries found for selected split.")

        return

    results = []

    for _, row in df.iterrows():

        inquiry_id = int(row["inquiry_id"])

        print(f"\nAnalyzing Inquiry {inquiry_id}...")

        start_time = time.time()

        try:

            result = analyze_inquiry(
                row["inquiry_text"],
                args.approach
            )

            latency = round(time.time() - start_time, 2)

            # Find expected answer
            expected_row = expected_df[
                expected_df["inquiry_id"] == inquiry_id
            ]

            correctness = None

            if not expected_row.empty:

                expected = expected_row.iloc[0].to_dict()

                correctness = calculate_correctness(
                    result,
                    expected
                )

            # Find missing information
            missing_information = get_missing_information(result)

            # Add metadata
            result["inquiry_id"] = inquiry_id

            result["split"] = row["split"]

            result["approach"] = args.approach

            result["missing_information"] = missing_information

            results.append(result)

            # Save successful evaluation
            save_evaluation({

                "inquiry_id": inquiry_id,

                "approach": args.approach,

                "split": row["split"],

                "valid_json": True,

                "field_correctness": correctness,

                "latency_seconds": latency,

                "failure_reason": None

            })

            print("Success!")

            print("Correctness:", correctness, "%")

            print("Missing information:", missing_information)

            print("Latency:", latency, "seconds")

        except Exception as error:

            latency = round(time.time() - start_time, 2)

            # Save failure details
            save_evaluation({

                "inquiry_id": inquiry_id,

                "approach": args.approach,

                "split": row["split"],

                "valid_json": False,

                "field_correctness": 0 if row["split"] == "evaluation" else None,

                "latency_seconds": latency,

                "failure_reason": str(error)

            })

            print("Failed:", error)

            if "429" in str(error):

                print("API quota exceeded. Stopping.")

                break

        # Wait between API requests
        time.sleep(13)

    # Save extracted results
    save_results(results, args.approach)

    print("\nAnalysis finished.")

    print("Successful inquiries:", len(results))

    # Generate comparison after evaluation runs
    if args.split == "evaluation":

        generate_comparison_report()


if __name__ == "__main__":

    main()