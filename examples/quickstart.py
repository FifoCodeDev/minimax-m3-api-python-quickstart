import os

from openai import OpenAI


def main() -> None:
    client = OpenAI(
        api_key=os.environ["COMETAPI_KEY"],
        base_url="https://api.cometapi.com/v1",
    )

    response = client.chat.completions.create(
        model="minimax-m3",
        messages=[
            {
                "role": "system",
                "content": "You are a precise software engineering assistant.",
            },
            {
                "role": "user",
                "content": "Explain sparse attention in three concise bullets.",
            },
        ],
        max_completion_tokens=800,
        extra_body={"thinking": {"type": "adaptive"}},
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
