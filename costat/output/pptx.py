from pathlib import Path

from pptx import Presentation


def write_pptx_report(output_path: Path, title: str, bullets: list[str]) -> Path:
    presentation = Presentation()
    slide = presentation.slides.add_slide(presentation.slide_layouts[1])
    slide.shapes.title.text = title
    text_frame = slide.placeholders[1].text_frame
    text_frame.clear()
    for bullet in bullets:
        paragraph = text_frame.add_paragraph()
        paragraph.text = bullet
    presentation.save(output_path)
    return output_path