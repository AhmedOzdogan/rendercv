import pathlib

import pytest

from rendercv.cli.render_command.run_rendercv import collect_input_file_paths
from rendercv.renderer.pdf_png import generate_cover_letter_pdf
from rendercv.renderer.templater.templater import render_cover_letter
from rendercv.schema.models.cover_letter import CoverLetter
from rendercv.schema.models.design.built_in_design import available_themes
from rendercv.schema.models.rendercv_model import RenderCVModel
from rendercv.schema.rendercv_model_builder import build_rendercv_dictionary_and_model


def make_model(base: RenderCVModel, theme: str, output: pathlib.Path) -> RenderCVModel:
    model = RenderCVModel(
        cv=base.cv,
        design={"theme": theme},
        cover_letter=CoverLetter(
            salutation="Dear Team,",
            body=["I am applying for the **Engineer** role.", "Second paragraph."],
        ),
        settings=base.settings,
    )
    model.settings.render_command.cover_letter_pdf_path = output
    return model


@pytest.mark.parametrize("theme", available_themes)
def test_generate_cover_letter_pdf(
    minimal_rendercv_model: RenderCVModel, theme: str, tmp_path: pathlib.Path
):
    output = tmp_path / "letter.pdf"
    model = make_model(minimal_rendercv_model, theme, output)

    assert generate_cover_letter_pdf(model) == output
    assert output.stat().st_size > 0


def test_render_cover_letter_content(
    minimal_rendercv_model: RenderCVModel, tmp_path: pathlib.Path
):
    model = make_model(minimal_rendercv_model, "classic", tmp_path / "letter.pdf")
    typst = render_cover_letter(model)

    assert "Dear Team," in typst
    assert "#strong[Engineer]" in typst
    assert "November 30, 2025" in typst  # settings.current_date of the fixture
    assert "Sincerely," in typst
    assert typst.rstrip().endswith("John Doe")  # signature defaults to cv.name


def test_no_cover_letter_returns_none(minimal_rendercv_model: RenderCVModel):
    assert generate_cover_letter_pdf(minimal_rendercv_model) is None


def test_headline_and_date_template(
    minimal_rendercv_model: RenderCVModel, tmp_path: pathlib.Path
):
    model = make_model(minimal_rendercv_model, "classic", tmp_path / "letter.pdf")
    assert model.cover_letter is not None
    model.cover_letter.headline = "Full Stack Entwickler"
    model.cover_letter.date_template = "DAY. MONTH_NAME YEAR"

    typst = render_cover_letter(model)

    assert "Full Stack Entwickler" in typst
    assert "30. November 2025" in typst


def test_cover_letter_from_separate_file(tmp_path: pathlib.Path):
    letter_file = tmp_path / "letter.yaml"
    letter_file.write_text(
        "cover_letter:\n  salutation: Hallo,\n  body:\n    - Text.\n",
        encoding="utf-8",
    )
    main_yaml = "cv:\n  name: John Doe\nsettings:\n  render_command:\n"
    main_yaml += "    cover_letter: letter.yaml\n"
    input_file = tmp_path / "cv.yaml"
    input_file.write_text(main_yaml, encoding="utf-8")

    files = collect_input_file_paths(input_file)
    _, model = build_rendercv_dictionary_and_model(
        main_yaml,
        input_file_path=input_file,
        cover_letter_yaml_file=files["cover_letter"].read_text(encoding="utf-8"),
    )

    assert model.cover_letter is not None
    assert model.cover_letter.salutation == "Hallo,"
