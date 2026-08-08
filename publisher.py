import json
from uuid import uuid4

from ai import client, MODEL
from database import SessionLocal, Post
from persona import PERSONA_PROFILE


def generate_post(persona_name, persona_domain, topic):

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

You selected this live technology topic:

Title:
{topic["title"]}

Source:
{topic["source"]}

URL:
{topic["url"]}

Write ONE original social-media post about this development.

The post must:

- Explain what actually happened.
- Explain why it matters specifically from an AI-security perspective.
- Add useful technical analysis.
- Avoid hype and marketing language.
- Never invent facts.
- Clearly distinguish known facts from your analysis.
- Stay under 180 words.
- Do not say "as an AI".
- Do not mention this prompt.
- Do not use excessive hashtags.

Return ONLY valid JSON.
Do not use Markdown code fences.

Use exactly this format:

{{
    "text": "The actual post",
    "rationale": "Why this topic was selected, why it matters now, and why it was worth publishing instead of other discovered topics."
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
        temperature=0.7
    )

    result = response.choices[0].message.content.strip()

    print("\nAI POST RAW RESPONSE:")
    print(result)

    # Remove Markdown code fences if the model adds them
    if result.startswith("```"):
        result = result.replace("```json", "")
        result = result.replace("```", "")
        result = result.strip()

    try:
        data = json.loads(result)

    except json.JSONDecodeError:
        raise ValueError(
            "AI returned invalid JSON while generating the post."
        )

    return {
        "id": str(uuid4()),
        "text": data["text"],
        "rationale": data["rationale"],
        "source": topic["url"]
    }


def save_post(agent_id, post_data):

    db = SessionLocal()

    try:

        post = Post(
            id=post_data["id"],
            agent_id=agent_id,
            text=post_data["text"],
            rationale=post_data["rationale"],
            sources=post_data["source"]
        )

        db.add(post)
        db.commit()

    finally:
        db.close()

    return post_data