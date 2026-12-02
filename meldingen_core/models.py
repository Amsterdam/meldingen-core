from collections.abc import MutableSequence, Sequence
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

type AssetTypeArguments = dict[str, Any]


@dataclass
class AssetType:
    id: int
    name: str
    class_name: str
    arguments: AssetTypeArguments
    max_assets: int


@dataclass
class Classification:
    name: str
    service_level_objective_text: str
    service_level_objective_days: int
    service_level_objective_day_type: str
    asset_type: AssetType | None = None


@dataclass
class Label:
    name: str


@dataclass
class Source:
    name: str


@dataclass
class Melding:
    text: str
    classification: Classification | None = None
    classifier_adapter_result_initial: str | None = None
    attachments: Sequence["Attachment"] = field(default_factory=list)
    token: str | None = None
    token_expires: datetime | None = None
    street: str | None = None
    house_number: int | None = None
    house_number_addition: str | None = None
    postal_code: str | None = None
    city: str | None = None
    email: str | None = None
    phone: str | None = None
    state: str | None = None
    assets: MutableSequence["Asset"] = field(default_factory=list)
    urgency: int = 0  # Expected values: -1 (less urgent), 0 (default), 1 (more urgent)
    labels: Sequence[Label] = field(default_factory=list)
    source: Source | None = None


@dataclass
class Asset:
    id: int
    external_id: str
    type: AssetType
    melding: Melding
    label: str
    subtype: str


@dataclass
class User:
    """This is the base model for a 'user'."""

    id: int
    username: str
    email: str


@dataclass
class Form:
    title: str
    questions: Sequence["Question"]
    classification: Classification | None = None


@dataclass
class Question:
    text: str
    form: Form | None = None


@dataclass
class Answer:
    question: Question
    melding: Melding


@dataclass
class Attachment:
    id: int
    file_path: str = field(init=False)
    original_filename: str
    original_media_type: str
    melding: Melding
    optimized_path: str | None = None
    optimized_media_type: str | None = None
    thumbnail_path: str | None = None
    thumbnail_media_type: str | None = None
    user: User | None = None


@dataclass
class Note:
    id: int
    text: str
    melding: Melding
    user: User
    # Set on the note that records why a melding was reclassified, pointing at the classification
    # the melding was moved to. None for a note that was written by hand.
    classification: Classification | None = None
    parent_note: "Note | None" = None
    # The text of the parent note is stored separately to keep a snapshot of its content.
    parent_note_text_snapshot: str | None = None
    parent_updated_at_snapshot: datetime | None = None
    updated_at: datetime | None = None
