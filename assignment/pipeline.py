import os
from pydantic import BaseModel

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPEN_BASE_URL = os.getenv("OPEN_BASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(base_url=OPEN_BASE_URL, api_key=OPENAI_API_KEY)


class ExtractedData(BaseModel):
    main_topic: str
    key_points: list[str]
    sentiment: str
    target_audience: str


def generate_topic(prompt: str) -> str:
    """Generate a topic or text based on user prompt."""
    print("Generating topic...")
    completion = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a creative writer. Generate a short article or text based on the user's prompt. Keep it around 2-3 paragraphs.",
            },
            {"role": "user", "content": prompt},
        ],
    )
    return completion.choices[0].message.content or ""


def summarize_text(text: str) -> str:
    """Summarize the given text."""
    print("\nSummarizing text...")
    completion = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant. Summarize the provided text in 2-3 sentences.",
            },
            {"role": "user", "content": text},
        ],
    )
    return completion.choices[0].message.content or ""


def extract_data(text: str) -> ExtractedData:
    """Extract structured data from the text."""
    print("\nExtracting structured data...")
    completion = client.chat.completions.parse(
        model="gpt-5.4-mini",
        messages=[
            {
                "role": "system",
                "content": "Extract structured information from the provided text.",
            },
            {"role": "user", "content": text},
        ],
        response_format=ExtractedData,
    )
    return completion.choices[0].message.parsed


if __name__ == "__main__":
    prompt = "Tuliskan artikel singkat tentang penggunaan RAG dalam aplikasi chatbot dilingkungan bisnis."
    generated_text = generate_topic(prompt)
    print("\n--- GENERATED TEXT ---")
    print(generated_text)

    summary = summarize_text(generated_text)
    print("\n--- SUMMARY ---")
    print(summary)

    extracted_data = extract_data(summary)
    print("\n--- EXTRACTED DATA ---")
    print(f"Main Topic: {extracted_data.main_topic}")
    print(f"Key Points: {extracted_data.key_points}")
    print(f"Sentiment: {extracted_data.sentiment}")
    print(f"Target Audience: {extracted_data.target_audience}")