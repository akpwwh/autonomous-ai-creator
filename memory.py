from uuid import uuid4

from database import SessionLocal, TopicMemory


def topic_was_published(agent_id, topic_url):
    """
    Check whether this agent has already published this topic.
    """

    db = SessionLocal()

    memory = (
        db.query(TopicMemory)
        .filter(
            TopicMemory.agent_id == agent_id,
            TopicMemory.topic_url == topic_url
        )
        .first()
    )

    db.close()

    return memory is not None


def remember_topic(agent_id, topic):
    """
    Remember a topic after publishing it.
    """

    db = SessionLocal()

    memory = TopicMemory(
        id=str(uuid4()),
        agent_id=agent_id,
        topic_title=topic["title"],
        topic_url=topic["url"]
    )

    db.add(memory)
    db.commit()
    db.close()