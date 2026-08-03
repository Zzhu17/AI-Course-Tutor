import csv
import time
from pathlib import Path

from config import LOW_CONFIDENCE_THRESHOLD

EVAL_LOG = Path("eval_log.csv")
EVAL_HEADERS = [
    "timestamp",
    "model",
    "mode",
    "response_time_sec",
    "answer_chars",
    "retrieved_chunk_ids",
    "retrieved_titles",
    "top_similarity_score",
    "low_confidence",
    "question",
]


class EvaluatorAgent:
    def log(self, model, mode, question, reply, elapsed, chunks):
        top_score = chunks[0]["score"] if chunks else 0
        row = {
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "model": model,
            "mode": mode,
            "response_time_sec": f"{elapsed:.2f}",
            "answer_chars": str(len(reply)),
            "retrieved_chunk_ids": "|".join(chunk["id"] for chunk in chunks),
            "retrieved_titles": "|".join(chunk["title"] for chunk in chunks),
            "top_similarity_score": f"{top_score:.3f}" if chunks else "",
            "low_confidence": str(top_score < LOW_CONFIDENCE_THRESHOLD),
            "question": question,
        }

        new_file = not EVAL_LOG.exists()
        with EVAL_LOG.open("a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=EVAL_HEADERS)
            if new_file:
                writer.writeheader()
            writer.writerow(row)
        return row

    def read_rows(self, limit=20):
        if not EVAL_LOG.exists():
            return []
        with EVAL_LOG.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        return [[row.get(header, "") for header in EVAL_HEADERS] for row in rows[-limit:]]

    def summary(self):
        if not EVAL_LOG.exists():
            return []
        with EVAL_LOG.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

        by_model = {}
        for row in rows:
            item = by_model.setdefault(row.get("model", ""), {"count": 0, "time": 0.0, "chars": 0, "score": 0.0})
            item["count"] += 1
            item["time"] += float(row.get("response_time_sec") or 0)
            item["chars"] += int(row.get("answer_chars") or 0)
            item["score"] += float(row.get("top_similarity_score") or 0)

        return [
            [
                model,
                data["count"],
                f"{data['time'] / data['count']:.2f}",
                round(data["chars"] / data["count"]),
                f"{data['score'] / data['count']:.3f}",
            ]
            for model, data in by_model.items()
        ]

    def dashboard(self):
        if not EVAL_LOG.exists():
            return [["total_runs", 0], ["low_confidence_runs", 0]]
        with EVAL_LOG.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        total = len(rows)
        low_confidence = sum(row.get("low_confidence") == "True" for row in rows)
        avg_time = sum(float(row.get("response_time_sec") or 0) for row in rows) / total if total else 0
        avg_score = sum(float(row.get("top_similarity_score") or 0) for row in rows) / total if total else 0
        modes = {}
        for row in rows:
            mode = row.get("mode", "unknown")
            modes[mode] = modes.get(mode, 0) + 1
        data = [
            ["total_runs", total],
            ["low_confidence_runs", low_confidence],
            ["avg_response_time_sec", f"{avg_time:.2f}"],
            ["avg_top_similarity_score", f"{avg_score:.3f}"],
        ]
        data.extend([[f"mode_{mode}", count] for mode, count in sorted(modes.items())])
        return data
