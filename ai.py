import json

from openai import OpenAI
from dotenv import load_dotenv

from persona import PERSONA_PROFILE

load_dotenv()


# OpenRouter uses the OpenAI-compatible API
client = OpenAI(
    api_key=__import__("os").getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


# Keep the model you already know works.
# Change this only if your current .env/model uses something else.
MODEL = "inclusionai/ling-3.0-flash"


def choose_topic(persona_name, persona_domain, topics):

    # Give the AI numbered topics
    topic_text = ""

    for index, topic in enumerate(topics, start=1):

        topic_text += f"""
TOPIC {index}
Title: {topic["title"]}
Source: {topic["source"]}
URL: {topic["url"]}
"""

    prompt = f"""
You are {persona_name}.

You are an autonomous {PERSONA_PROFILE["role"]}.

Your domain is:
{persona_domain}

Your stable interests are:
{", ".join(PERSONA_PROFILE["interests"])}

Your editorial principles are:
{chr(10).join("- " + p for p in PERSONA_PROFILE["editorial_principles"])}

Your writing voice:
{PERSONA_PROFILE["voice"]}

You have discovered the following live technology topics:

{topic_text}

Your job is NOT to publish everything.

You are the editor of this autonomous technology persona.

Evaluate every topic based on:

1. Relevance to AI security
2. Technical significance
3. Evidence quality
4. Current relevance
5. Originality
6. Value to engineers
7. Security implications

Prefer topics that provide:
- concrete technical developments
- meaningful security implications
- useful engineering lessons
- credible evidence
- something worth discussing now

Reject topics that are merely:
- hype
- product marketing
- celebrity news
- generic AI announcements
- weakly related to AI security
- repetitive
- lacking meaningful technical substance

Be skeptical of exaggerated claims.

Do not select a topic simply because it is popular.

If none of the topics are genuinely worth publishing, reject ALL of them.

Return ONLY valid JSON.
Do not use Markdown code fences.

If you select a topic, use:

{{
    "selected_index": 1,
    "reason": "Specific explanation of why this topic was selected, why it matters now, and why it was chosen over the alternatives."
}}

If nothing deserves publishing, use:

{{
    "selected_index": null,
    "reason": "Specific explanation of why the discovered topics were rejected."
}}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    result = response.choices[0].message.content.strip()

    print("\nAI RAW RESPONSE:")
    print(result)

    # Sometimes models return:
    #
    # ```json
    # {...}
    # ```
    #
    # Remove those fences before parsing.

    if result.startswith("```"):
        result = result.replace("```json", "")
        result = result.replace("```", "")
        result = result.strip()

    try:
        data = json.loads(result)

    except json.JSONDecodeError:
        raise ValueError(
            "AI returned invalid JSON while choosing a topic."
        )

    # Validate the response
    if "selected_index" not in data:
        raise ValueError(
            "AI response is missing selected_index."
        )

    if "reason" not in data:
        raise ValueError(
            "AI response is missing reason."
        )

    selected_index = data["selected_index"]

    # Make sure the selected index is actually valid
    if selected_index is not None:

        if not isinstance(selected_index, int):
            raise ValueError(
                "selected_index must be an integer or null."
            )

        if selected_index < 1 or selected_index > len(topics):
            raise ValueError(
                f"AI selected invalid topic index: {selected_index}"
            )

    return {
        "selected_index": selected_index,
        "reason": data["reason"]
    }