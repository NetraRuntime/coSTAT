import json

from costat.llm.prompts import SYSTEM_PROMPTS


def generate_explanation(llm_client, mode: str, analysis: dict[str, object]) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPTS["explanation"]},
        {
            "role": "user",
            "content": (
                f"Explanation mode: {mode}\n"
                f"Computed analysis JSON:\n{json.dumps(analysis, indent=2)}\n"
                "Explain the result without changing any statistics."
            ),
        },
    ]
    return llm_client.chat(pipeline_step="explanation", messages=messages)