"""Lightweight Hacker News API client — no auth required."""
import requests


class HackerNewsClient:
    BASE = "https://hacker-news.firebaseio.com/v0"
    SEARCH = "https://hn.algolia.com/api/v1"

    def _get_item(self, item_id):
        return requests.get(f"{self.BASE}/item/{item_id}.json").json()

    def top_stories(self, limit=10):
        ids = requests.get(f"{self.BASE}/topstories.json").json()[:limit]
        return [self._get_item(i) for i in ids]

    def new_stories(self, limit=10):
        ids = requests.get(f"{self.BASE}/newstories.json").json()[:limit]
        return [self._get_item(i) for i in ids]

    def best_stories(self, limit=10):
        ids = requests.get(f"{self.BASE}/beststories.json").json()[:limit]
        return [self._get_item(i) for i in ids]

    def ask_stories(self, limit=10):
        ids = requests.get(f"{self.BASE}/askstories.json").json()[:limit]
        return [self._get_item(i) for i in ids]

    def show_stories(self, limit=10):
        ids = requests.get(f"{self.BASE}/showstories.json").json()[:limit]
        return [self._get_item(i) for i in ids]

    def get_user(self, username):
        return requests.get(f"{self.BASE}/user/{username}.json").json()

    def get_comments(self, story_id, limit=10):
        story = self._get_item(story_id)
        kid_ids = story.get("kids", [])[:limit]
        return [self._get_item(i) for i in kid_ids]

    def search(self, query, limit=10):
        data = requests.get(f"{self.SEARCH}/search", params={
            "query": query, "hitsPerPage": limit
        }).json()
        return data.get("hits", [])
