from news import discover_topics
from ai import choose_topic


topics = discover_topics(10)

result = choose_topic(
    "Ada",
    "AI Security",
    topics
)

print(result)