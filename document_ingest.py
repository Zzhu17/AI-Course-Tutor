import re
from pathlib import Path


SUPPORTED_EXTENSIONS = {".md", ".txt", ".pdf"}


def detect_week_day(path):
    text = path.as_posix().lower()
    week_match = re.search(r"week[\s_-]*(\d+)", text)
    day_match = re.search(r"day[\s_-]*(\d+)", text)
    return (
        int(week_match.group(1)) if week_match else 0,
        int(day_match.group(1)) if day_match else 0,
    )


def read_text(path):
    suffix = path.suffix.lower()
    if suffix in {".md", ".txt"}:
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("PDF ingest requires pypdf. Install it with: pip install pypdf") from exc
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    raise ValueError(f"Unsupported file type: {path}")


def chunk_text(text, max_chars=1200):
    paragraphs = [part.strip() for part in re.split(r"\n\s*\n", text) if part.strip()]
    chunks = []
    current = ""
    for paragraph in paragraphs:
        if current and len(current) + len(paragraph) + 2 > max_chars:
            chunks.append(current)
            current = paragraph
        else:
            current = f"{current}\n\n{paragraph}".strip()
    if current:
        chunks.append(current)
    return chunks


def load_course_documents(source_dir, max_chars=1200):
    source_dir = Path(source_dir)
    if not source_dir.exists():
        raise FileNotFoundError(f"Course materials directory not found: {source_dir}")

    docs = []
    for path in sorted(source_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue
        week, day = detect_week_day(path)
        text = read_text(path)
        for index, chunk in enumerate(chunk_text(text, max_chars=max_chars), start=1):
            docs.append(
                {
                    "id": f"week{week}-day{day}-{path.stem.lower().replace(' ', '-')}-{index}",
                    "week": week,
                    "day": day,
                    "title": path.stem.replace("_", " "),
                    "source": str(path),
                    "chunk": index,
                    "content": chunk,
                }
            )
    return docs

