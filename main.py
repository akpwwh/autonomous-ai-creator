from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4

from database import SessionLocal, Agent, Post
from scheduler import start_agent


app = FastAPI(
    title="Autonomous AI Creator",
    description="An autonomous AI and technology content creator",
    version="1.0.0"
)


# -----------------------------
# CORS
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://autonomous-ai-creator-frontend.onrender.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Restart existing agents
# when the server starts
# -----------------------------

@app.on_event("startup")
def restart_agents():

    db = SessionLocal()

    try:
        agents = db.query(Agent).all()

        print(f"🔄 Found {len(agents)} existing agents")

        for agent in agents:
            print(f"⏰ Restoring scheduler for agent: {agent.id}")

            start_agent(
                agent.id,
                run_immediately=False
            )

            print(f"✅ Scheduler restored for agent: {agent.id}")

    except Exception as e:
        print("❌ Failed to restore agents:")
        print(e)

    finally:
        db.close()


# -----------------------------
# Request Models
# -----------------------------

class Persona(BaseModel):
    name: str
    domain: str


class InitRequest(BaseModel):
    persona: Persona


# -----------------------------
# Initialize Agent
# -----------------------------

@app.post("/api/agent/init")
def initialize_agent(request: InitRequest):

    agent_id = str(uuid4())

    db = SessionLocal()

    agent = Agent(
        id=agent_id,
        name=request.persona.name,
        domain=request.persona.domain
    )

    db.add(agent)
    db.commit()
    db.close()

    # Start autonomous agent
    start_agent(agent_id)

    return {
        "agentId": agent_id
    }


# -----------------------------
# Agent Feed
# -----------------------------

@app.get("/api/agent/feed")
def get_feed(agentId: str):

    db = SessionLocal()

    posts = (
        db.query(Post)
        .filter(Post.agent_id == agentId)
        .order_by(Post.created_at.desc())
        .all()
    )

    db.close()

    return {
        "posts": [
            {
                "id": post.id,
                "createdAt": post.created_at.isoformat().replace("+00:00", "Z"),
                "text": post.text,
                "rationale": post.rationale,
                "sources": post.sources.split("|")
            }
            for post in posts
        ]
    }


# -----------------------------
# Health Check
# -----------------------------

@app.get("/")
def home():
    return {
        "message": "Autonomous AI Creator is running!"
    }