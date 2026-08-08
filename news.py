import requests


HACKER_NEWS_TOP_STORIES = (
    "https://hacker-news.firebaseio.com/v0/topstories.json"
)

HACKER_NEWS_ITEM = (
    "https://hacker-news.firebaseio.com/v0/item/{}.json"
)


def discover_topics(limit=10):
    """
    Get the latest technology stories from Hacker News.
    """

    response = requests.get(HACKER_NEWS_TOP_STORIES, timeout=10)
    response.raise_for_status()

    story_ids = response.json()[:limit]

    topics = []

    for story_id in story_ids:

        story_response = requests.get(
            HACKER_NEWS_ITEM.format(story_id),
            timeout=10
        )

        if story_response.status_code != 200:
            continue

        story = story_response.json()

        if not story:
            continue

        title = story.get("title")
        url = story.get("url")

        if title:
            topics.append({
                "title": title,
                "url": url,
                "source": "Hacker News"
            })

    return topics
if __name__ == "__main__":

    topics = discover_topics()

    for topic in topics:
        print(topic)