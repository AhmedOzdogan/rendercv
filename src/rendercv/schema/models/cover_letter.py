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

    headline: str | None = pydantic.Field(
        default=None,
        description=(
            "Line under the name on the letter. Defaults to `cv.headline`. Useful"
            " when the letter needs a job title but the CV header shows something"
            " else."
        ),
    )
    date_template: str = pydantic.Field(
        default="MONTH_NAME DAY, YEAR",
        description=(
            "Format of the date, which is always `settings.current_date` (today by"
            " default). Placeholders: MONTH_NAME, MONTH_ABBREVIATION, MONTH,"
            " MONTH_IN_TWO_DIGITS, DAY, DAY_IN_TWO_DIGITS, YEAR, YEAR_IN_TWO_DIGITS."
            " E.g., `DAY. MONTH_NAME YEAR` for German. The default value is"
            " `MONTH_NAME DAY, YEAR`."
        ),
    )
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
