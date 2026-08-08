from news import discover_topics
from ai import choose_topic
from publisher import generate_post, save_post
from memory import topic_was_published, remember_topic

AGENT_ID = "569cb40d-25c9-4d9c-b421-34403f5ec411"


topics = discover_topics(10)

decision = choose_topic(
    "Ada",
    "AI Security",
    topics
)

print("\nEDITORIAL DECISION:")
print(decision)


if decision["selected_index"] is not None:

    selected_topic = topics[decision["selected_index"] - 1]

    # Check memory
    if topic_was_published(AGENT_ID, selected_topic["url"]):

        print("\n🧠 MEMORY: Topic already published. Skipping.")

    else:

        post = generate_post(
            "Ada",
            "AI Security",
            selected_topic
        )

        print("\nGENERATED POST:")
        print(post)

        save_post(AGENT_ID, post)

        # Remember the topic
        remember_topic(
            AGENT_ID,
            selected_topic
        )

        print("\n✅ POST SAVED")
        print("🧠 TOPIC REMEMBERED")