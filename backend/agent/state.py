
from typing import TypedDict, NotRequired, Any


class HiringState(TypedDict):
    job_role: str
    location: str
    experience: NotRequired[str]
    is_clear: bool

    # Market research results
    market_report: NotRequired[dict[str, Any]]
    market_data: NotRequired[dict[str, Any]]
    saved_files: NotRequired[Any]
