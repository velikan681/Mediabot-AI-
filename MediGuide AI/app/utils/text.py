from __future__ import annotations


def split_text(text: str, limit: int = 4000) -> list[str]:
    if len(text) <= limit:
        return [text]

    chunks: list[str] = []
    current = []
    current_len = 0

    for paragraph in text.split("\n"):
        if len(paragraph) > limit:
            if current:
                chunks.append("\n".join(current).strip())
                current = []
                current_len = 0

            for start in range(0, len(paragraph), limit):
                chunks.append(paragraph[start : start + limit].strip())
            continue

        paragraph_len = len(paragraph) + 1
        if current and current_len + paragraph_len > limit:
            chunks.append("\n".join(current).strip())
            current = [paragraph]
            current_len = paragraph_len
        else:
            current.append(paragraph)
            current_len += paragraph_len

    if current:
        chunks.append("\n".join(current).strip())

    return chunks
