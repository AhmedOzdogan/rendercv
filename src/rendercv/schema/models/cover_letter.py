import pydantic

from .base import BaseModelWithoutExtraKeys


class CoverLetter(BaseModelWithoutExtraKeys):
    """Cover letter content rendered as a separate PDF next to the CV.

    Why:
        Applications usually need a cover letter that matches the CV. The header
        (name, headline, contact info) and styling come from `cv` and `design`,
        so only the letter text lives here. The date is always
        `settings.current_date` (today by default).
    """

    salutation: str = pydantic.Field(
        description="Opening line, e.g., `Dear Hiring Team,`.",
    )
    body: list[str] = pydantic.Field(
        min_length=1,
        description="Paragraphs of the letter. Markdown is supported.",
    )
    closing: str = pydantic.Field(
        default="Sincerely,",
        description="Closing line. The default value is `Sincerely,`.",
    )
    signature: str | None = pydantic.Field(
        default=None,
        description="Name under the closing. Defaults to `cv.name`.",
    )
