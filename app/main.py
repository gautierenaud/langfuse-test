import os

from langfuse import observe
from langfuse.openai import OpenAI

MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# Allow a custom OpenAI-compatible provider via OPENAI_BASE_URL.
# If running a local provider on the host (e.g. Ollama), use
# http://host.docker.internal:<port>/v1 so the container can reach it.
_client_kwargs = {}
_base_url = os.getenv("OPENAI_BASE_URL")
if _base_url:
    _client_kwargs["base_url"] = _base_url
_api_key = os.getenv("OPENAI_API_KEY", "no-key")
openai = OpenAI(api_key=_api_key, **_client_kwargs)


def validate_langfuse_env() -> None:
    required = [
        "LANGFUSE_PUBLIC_KEY",
        "LANGFUSE_SECRET_KEY",
        "LANGFUSE_BASE_URL",
    ]
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        joined = ", ".join(missing)
        raise SystemExit(
            f"Missing required Langfuse environment variables: {joined}. "
            "Set them in your shell or in a .env file."
        )


@observe(name="retrieve_context")
def retrieve_context(question: str) -> str:
    snippets = [
        "Langfuse tracks traces, spans, generations, and scores.",
        "The SDK can instrument LLM calls and custom Python functions.",
        "You can inspect latency, cost, and quality in the Langfuse UI.",
    ]
    return "\n".join(f"- {line}" for line in snippets if question)


@observe(name="generate_answer")
def generate_answer(question: str, context: str) -> str:
    # If no API key is present we still return a deterministic answer,
    # so the tracing flow can be demonstrated without external calls.
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("OPENAI_BASE_URL"):
        return (
            "Mock answer (no OPENAI_API_KEY set):\\n"
            f"Question: {question}\\n"
            f"Context used:\\n{context}"
        )

    response = openai.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You answer briefly and clearly.",
            },
            {
                "role": "user",
                "content": f"Question: {question}\\n\\nContext:\\n{context}",
            },
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content or ""


@observe(name="langfuse_demo_run")
def run_demo() -> str:
    validate_langfuse_env()
    question = os.getenv("DEMO_QUESTION", "What is Langfuse used for?")
    context = retrieve_context(question)
    answer = generate_answer(question, context)

    print("Question:", question)
    print("\nAnswer:\n", answer)
    return answer


if __name__ == "__main__":
    run_demo()
