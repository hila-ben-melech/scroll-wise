from dataclasses import dataclass
from datetime import datetime

KINDS = {"fact", "article", "video"}


@dataclass
class Card:
    kind: str
    title: str
    url: str
    source: str
    summary: str | None = None
    image_url: str | None = None
    video_id: str | None = None
    topic: str | None = None
    published_at: datetime | None = None

    def __post_init__(self):
        if self.kind not in KINDS:
            raise ValueError(f"Unknown card kind: {self.kind}")
