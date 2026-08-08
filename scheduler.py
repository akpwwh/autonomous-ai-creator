from apscheduler.schedulers.background import BackgroundScheduler

from database import SessionLocal, Agent
from news import discover_topics
from ai import choose_topic
from publisher import generate_post, save_post
from memory import topic_was_published, remember_topic


scheduler = BackgroundScheduler()


def run_agent(agent_id):

    print(f"\n🤖 Autonomous agent running: {agent_id}")

    db = SessionLocal()

    agent = db.query(Agent).filter(Agent.id == agent_id).first()

    db.close()

    if not agent:
        print("❌ Agent not found")
        return

    print(f"Persona: {agent.name}")
    print(f"Domain: {agent.domain}")

    try:

        # 1. Discover live topics
        topics = discover_topics(10)

        print(f"🔎 Discovered {len(topics)} topics")

        # 2. Remove topics already published
        fresh_topics = []

        for topic in topics:

            if not topic_was_published(
                agent_id,
                topic["url"]
            ):
                fresh_topics.append(topic)

        print(f"🧠 {len(fresh_topics)} new topics remain")

        if not fresh_topics:
            print("Nothing new to publish.")
            return

        # 3. Editorial judgment
        decision = choose_topic(
            agent.name,
            agent.domain,
            fresh_topics
        )

        print("🧠 Editorial decision:")
        print(decision)

        if decision["selected_index"] is None:

            print("❌ Agent rejected all topics.")
            return

        # 4. Select topic
        selected_topic = fresh_topics[
            decision["selected_index"] - 1
        ]

        print(
            f"✅ Selected: {selected_topic['title']}"
        )

        # 5. Generate post
        post = generate_post(
            agent.name,
            agent.domain,
            selected_topic
        )

        # 6. Save post
        save_post(
            agent_id,
            post
        )

        # 7. Remember topic
        remember_topic(
            agent_id,
            selected_topic
        )

        print("🚀 POST PUBLISHED")
        print(post["text"])

    except Exception as e:

        print("❌ Autonomous agent error:")
        print(e)


def start_agent(agent_id):

    # Run once immediately
    run_agent(agent_id)

    # Then run every 30 minutes
    scheduler.add_job(
        run_agent,
        "interval",
        minutes=30,
        args=[agent_id],
        id=f"agent_{agent_id}",
        replace_existing=True
    )

    if not scheduler.running:
        scheduler.start()

    print(
        f"⏰ Scheduler started for agent {agent_id}"
    )