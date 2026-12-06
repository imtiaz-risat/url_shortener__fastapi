import random
import uuid

from locust import HttpUser, constant, tag, task


class ShortenerUser(HttpUser):

    wait_time = constant(0)

    def on_start(self):

        self.created = []
        
        for _ in range(3):
            self._shorten(f"https://example.com/warmup/{uuid.uuid4()}")

    def _ensure_created(self) -> bool:
        
        if not self.created:
            self._shorten(f"https://example.com/warmup/{uuid.uuid4()}")
        return bool(self.created)

    def _shorten(self, long_url: str):

        with self.client.post(
            "/shorten/",
            params={"long_url": long_url},
            name="POST /shorten/",
            catch_response=True,
        ) as resp:
            if resp.status_code != 200:
                resp.failure(f"unexpected status {resp.status_code}")
                return
            short_url = resp.json().get("short_url")
            if not short_url:
                resp.failure("response had no short_url")
                return
            resp.success()
            self.created.append((long_url, short_url))

    @tag("redirect")
    @task(8)
    def redirect(self):
        if not self._ensure_created():
            return
        _, short_url = random.choice(self.created)
        with self.client.get(
            "/redirect/",
            params={"short_url": short_url},
            name="GET /redirect/",
            catch_response=True,
        ) as resp:
            if resp.status_code != 200:
                resp.failure(f"unexpected status {resp.status_code}")
            elif not resp.json().get("url"):
                resp.failure("short url not found")

    @tag("shorten")
    @task(1)
    def shorten_new(self):
        self._shorten(f"https://example.com/page/{uuid.uuid4()}")

    @tag("shorten")
    @task(1)
    def shorten_existing(self):
        """A URL that already exists: just the SELECT hit."""
        if not self._ensure_created():
            return
        long_url, _ = random.choice(self.created)
        self._shorten(long_url)
