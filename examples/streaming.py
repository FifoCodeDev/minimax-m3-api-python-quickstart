import os

from openai import OpenAI


def main() -> None:
    client = OpenAI(
        api_key=os.environ["COMETAPI_KEY"],
        base_url="https://api.cometapi.com/v1",
    )

    stream = client.chat.completions.create(
        model="minimax-m3",
        messages=[
            {
                "role": "user",
                "content": "Create a phased plan for migrating a monolith to services.",
            }
        ],
        stream=True,
        max_completion_tokens=3000,
    )

    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta.content:
            print(delta.content, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
