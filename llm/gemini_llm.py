import os
from typing import List
from dotenv import load_dotenv
import google.generativeai as genai
load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)


def gemini_summarize(texts: List[str], max_points: int) -> List[str]:

    print("\n[GEMINI] Generating summary...")

    if not api_key:
        raise ValueError("Valid GEMINI_API_KEY not configured")

    combined_text = "\n\n".join(texts[:10])

    prompt = f"""
                You are a professional AI research analyst preparing an executive-level report.

                Analyze the following information and extract exactly {max_points}
                clear, concise, and actionable insights.

                Each insight MUST:
                - Be a complete, self-contained sentence
                - Describe a real trend or practical use case
                - Be relevant to Agentic AI systems in 2025
                - Avoid webpage titles, navigation text, tool names, or UI elements
                - Be written in a professional, business-oriented tone

                Do NOT:
                - Copy phrases directly from the source
                - Include headings, labels, or fragmented text
                - Mention irrelevant technologies or generic AI concepts

                Information to analyze:
                {combined_text}

                Provide exactly {max_points} numbered insights suitable for an executive summary:
                """

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")

        response = model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.7,
                max_output_tokens=800,
            )
        )

        if not response.text:
            raise ValueError("Empty response from Gemini")

        lines = response.text.strip().split("\n")
        points = []

        for line in lines:
            line = line.strip()
            cleaned = line.lstrip("0123456789.-•*) ").strip()
            if cleaned and len(cleaned) > 20:
                points.append(cleaned)

        if len(points) < max_points:
            print(
                f"[GEMINI] Warning: Only extracted {len(points)}/{max_points} points")

        result = points[:max_points]
        print(f"[GEMINI]  Extracted {len(result)} summary points")

        return result if result else texts[:max_points]

    except Exception as e:
        print(f"[GEMINI] Error: {str(e)}")
        raise
