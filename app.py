from dotenv import load_dotenv
import os
import pandas as pd
from openai import OpenAI

load_dotenv()

DATA_PATH = "sample_data.csv"


def load_data(path: str = DATA_PATH) -> pd.DataFrame:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found at {path}")
    return pd.read_csv(path)


def answer_query(df: pd.DataFrame, question: str) -> str:
    question_lower = question.lower()

    if "top" in question_lower and "revenue" in question_lower and (
        "category" in question_lower or "categories" in question_lower
    ):
        result = (
            df.groupby("category", as_index=False)["revenue"]
            .sum()
            .sort_values("revenue", ascending=False)
            .head(5)
        )
        return f"Top 5 categories by revenue:\n{result.to_string(index=False)}"

    if "region" in question_lower and (
        "average order value" in question_lower or "aov" in question_lower
    ):
        grouped = df.groupby("region", as_index=False)[["revenue", "orders"]].sum()
        grouped["average_order_value"] = grouped["revenue"] / grouped["orders"]
        result = grouped.sort_values("average_order_value", ascending=False)
        return (
            "Average order value by region:\n"
            f"{result[['region', 'average_order_value']].to_string(index=False)}"
        )

    if "summary" in question_lower or "summarize" in question_lower:
        summary = {
            "total_rows": len(df),
            "total_revenue": float(df["revenue"].sum()),
            "total_orders": int(df["orders"].sum()),
            "top_category": df.groupby("category")["revenue"].sum().idxmax(),
            "top_region": df.groupby("region")["revenue"].sum().idxmax(),
        }
        return (
            "Dataset summary:\n"
            f"- Total rows: {summary['total_rows']}\n"
            f"- Total revenue: {summary['total_revenue']:.2f}\n"
            f"- Total orders: {summary['total_orders']}\n"
            f"- Top category by revenue: {summary['top_category']}\n"
            f"- Top region by revenue: {summary['top_region']}"
        )

    return (
        "I could not match that question to a supported analysis pattern yet. "
        "Try asking about top categories by revenue, average order value by region, or ask for a summary."
    )


def summarize_with_llm(raw_answer: str, user_question: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")

    # Fallback if no API key
    if not api_key or api_key == "your_api_key_here":
        return raw_answer

    try:
        client = OpenAI(api_key=api_key)

        prompt = f"""
You are a data assistant.

User question:
{user_question}

Structured analysis result:
{raw_answer}

Write a concise business-friendly answer in 4 to 6 lines.
Do not invent facts beyond the provided result.
"""

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "You explain analytical results clearly and accurately."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )

        return response.choices[0].message.content.strip()

    except Exception:
        # Fallback if API fails (quota, network, etc.)
        return raw_answer


def main() -> None:
    print("AI Data Assistant")
    print("Ask something like:")
    print("- What are the top 5 categories by revenue?")
    print("- Which region has the highest average order value?")
    print("- Summarize this dataset")
    print()

    df = load_data()
    question = input("Enter your question: ").strip()

    if not question:
        print("Please enter a valid question.")
        return

    raw_answer = answer_query(df, question)
    final_answer = raw_answer

    #final_answer = summarize_with_llm(raw_answer, question)

    print("\nAnswer:\n")
    print(final_answer)


if __name__ == "__main__":
    main()