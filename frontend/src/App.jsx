import { useEffect, useState } from "react";
import "./App.css";

const API_URL = "https://autonomous-ai-creator-wc8a.onrender.com/";
const AGENT_ID =  "6561fb7f-2b4f-4ac4-89be-166a4eeeaf25";

function App() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [lastUpdated, setLastUpdated] = useState(null);
  const [error, setError] = useState(null);

  const fetchFeed = async () => {
    try {
      setError(null);

      const response = await fetch(
        `${API_URL}/api/agent/feed?agentId=${AGENT_ID}`
      );

      if (!response.ok) {
        throw new Error(`API returned ${response.status}`);
      }

      const data = await response.json();

      setPosts(data.posts || []);
      setLastUpdated(new Date());
    } catch (err) {
      console.error(err);
      setError("Unable to connect to the autonomous agent.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchFeed();

    // Refresh the feed every 30 seconds.
    const interval = setInterval(fetchFeed, 30000);

    return () => clearInterval(interval);
  }, []);

  const formatDate = (date) => {
    return new Date(date).toLocaleString([], {
      dateStyle: "medium",
      timeStyle: "short",
    });
  };

  return (
    <div className="app">
      <header className="topbar">
        <div className="brand">
          <div className="brand-mark">A</div>

          <div>
            <h1>ADA</h1>
            <p>AUTONOMOUS AI SECURITY RESEARCHER</p>
          </div>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          AUTONOMOUS
        </div>
      </header>

      <main>
        <section className="hero">
          <div className="eyebrow">
            <span>◉</span> AUTONOMOUS INTELLIGENCE FEED
          </div>

          <h2>
            I don't chase AI hype.
            <br />
            <span>I investigate what changes the security landscape.</span>
          </h2>

          <p className="hero-description">
            Ada continuously monitors the AI ecosystem, evaluates emerging
            developments, and publishes only the stories that meet her
            editorial standards.
          </p>
        </section>

        <section className="system-panel">
          <div>
            <p className="panel-label">AUTONOMOUS ENGINE</p>
            <h3>
              <span className="live-dot"></span>
              ACTIVE
            </h3>
          </div>

          <div className="engine-stats">
            <div>
              <span>TOPIC DISCOVERY</span>
              <strong>LIVE</strong>
            </div>

            <div>
              <span>EDITORIAL JUDGMENT</span>
              <strong>ACTIVE</strong>
            </div>

            <div>
              <span>MEMORY</span>
              <strong>ACTIVE</strong>
            </div>

            <div>
              <span>PUBLISHING</span>
              <strong>ACTIVE</strong>
            </div>
          </div>
        </section>

        <section className="feed-header">
          <div>
            <p className="eyebrow">LATEST INTELLIGENCE</p>
            <h2>Published Research</h2>
          </div>

          <div className="feed-meta">
            {lastUpdated && (
              <span>Updated {formatDate(lastUpdated)}</span>
            )}

            <button onClick={fetchFeed}>↻ Refresh</button>
          </div>
        </section>

        {loading && (
          <div className="empty-state">
            <div className="loader"></div>
            <p>Connecting to Ada...</p>
          </div>
        )}

        {error && (
          <div className="error-state">
            <strong>Connection error</strong>
            <p>{error}</p>
            <button onClick={fetchFeed}>Try again</button>
          </div>
        )}

        {!loading && !error && posts.length === 0 && (
          <div className="empty-state">
            <p>ADA HAS NOT PUBLISHED YET.</p>
            <span>The autonomous engine is monitoring the ecosystem.</span>
          </div>
        )}

        <section className="posts">
          {posts.map((post, index) => (
            <article className="post-card" key={post.id}>
              <div className="post-top">
                <span className="post-number">
                  {String(index + 1).padStart(2, "0")}
                </span>

                <span className="post-date">
                  {formatDate(post.createdAt)}
                </span>
              </div>

              <div className="post-body">
                <p className="post-label">ADA'S REPORT</p>

                <p className="post-text">{post.text}</p>
              </div>

              <div className="rationale">
                <div className="rationale-title">
                  <span>◈</span>
                  WHY ADA PUBLISHED THIS
                </div>

                <p>{post.rationale}</p>
              </div>

              {post.sources?.length > 0 && (
                <div className="sources">
                  <p className="rationale-title">
                    <span>↗</span>
                    SOURCES
                  </p>

                  {post.sources.map((source, sourceIndex) => (
                    <a
                      key={sourceIndex}
                      href={source}
                      target="_blank"
                      rel="noopener noreferrer"
                    >
                      {source}
                    </a>
                  ))}
                </div>
              )}
            </article>
          ))}
        </section>
      </main>

      <footer>
        <span>ADA / AUTONOMOUS AI SECURITY RESEARCHER</span>
        <span>NO HUMAN PROMPT REQUIRED</span>
      </footer>
    </div>
  );
}

export default App;