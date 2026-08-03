import json
import re
import time
from pathlib import Path


MEMORY_PATH = Path("study_memory.json")
MEMORY_HEADERS = [
    "timestamp",
    "mode",
    "model",
    "detected_week",
    "top_similarity_score",
    "answer_chars",
    "retrieved_titles",
    "question",
    "quiz_result",
]


class MemoryAgent:
    def read(self):
        if not MEMORY_PATH.exists():
            return []
        return json.loads(MEMORY_PATH.read_text(encoding="utf-8"))

    def write(self, rows):
        MEMORY_PATH.write_text(json.dumps(rows, indent=2), encoding="utf-8")

    def remember(self, question, mode, model, reply, chunks, quiz_result=""):
        top_score = chunks[0]["score"] if chunks else 0
        detected_week = self.detect_week(question, chunks)
        item = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "question": question,
            "mode": mode,
            "model": model,
            "retrieved_chunk_ids": [chunk["id"] for chunk in chunks],
            "retrieved_titles": [chunk["title"] for chunk in chunks],
            "top_similarity_score": round(top_score, 3) if chunks else 0,
            "detected_week": detected_week,
            "answer_chars": len(reply),
            "quiz_result": quiz_result,
        }
        rows = self.read()
        rows.append(item)
        self.write(rows)
        return item

    def rows_for_ui(self, limit=20):
        rows = self.read()[-limit:]
        return [
            [
                row.get("timestamp", ""),
                row.get("mode", ""),
                row.get("model", ""),
                row.get("detected_week", ""),
                row.get("top_similarity_score", ""),
                row.get("answer_chars", ""),
                " | ".join(row.get("retrieved_titles", [])),
                row.get("question", ""),
                row.get("quiz_result", ""),
            ]
            for row in rows
        ]

    def remember_quiz_feedback(self, question, answer, result, model="self-check"):
        item = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "question": question,
            "mode": "Quiz Feedback",
            "model": model,
            "retrieved_chunk_ids": [],
            "retrieved_titles": [],
            "top_similarity_score": 0,
            "detected_week": self.detect_week(question, []),
            "answer_chars": len(answer),
            "quiz_result": result,
        }
        rows = self.read()
        rows.append(item)
        self.write(rows)
        return item

    def review(self):
        rows = self.read()
        if not rows:
            return "No study memory yet. Ask a few course questions first, then use Review Progress."

        week_counts = {}
        quiz_count = 0
        for row in rows:
            week = row.get("detected_week") or "unknown"
            week_counts[week] = week_counts.get(week, 0) + 1
            if row.get("mode") == "Quiz Me":
                quiz_count += 1
            if row.get("mode") == "Quiz Feedback":
                quiz_count += 1

        least_reviewed = sorted(week_counts.items(), key=lambda item: item[1])[0][0]
        return (
            f"You have {len(rows)} saved study interactions and {quiz_count} quiz sessions.\n\n"
            f"Most useful next step: review Week {least_reviewed}, then use Quiz Me on that topic.\n\n"
            "Keep using Answer mode for concepts you do not understand, and Quiz Me mode when you want active recall."
        )

    @staticmethod
    def detect_week(question, chunks):
        match = re.search(r"\bweek\s*([2-8])\b|\bweek([2-8])\b", question.lower())
        if match:
            return next(group for group in match.groups() if group)
        if chunks:
            return str(chunks[0].get("week", ""))
        return ""
