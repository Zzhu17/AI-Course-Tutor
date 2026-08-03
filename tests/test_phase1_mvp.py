import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agents.framework import AgentFramework
from agents.memory_agent import MemoryAgent
from config import CHAT_MODELS, DEFAULT_MODEL, EMBED_MODEL, TOP_K
from document_ingest import detect_week_day, load_course_documents


class Phase1MVPTests(unittest.TestCase):
    def test_automatic_course_file_ingest_for_md_and_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp)
            (source / "Week6_Day1_notes.md").write_text("Intro\n\nData curation matters.", encoding="utf-8")
            (source / "Week7_Day3_notes.txt").write_text("QLoRA training\n\nSFTTrainer.", encoding="utf-8")

            docs = load_course_documents(source, max_chars=80)
            ids = {doc["id"] for doc in docs}

        self.assertTrue(any("week6-day1" in item for item in ids))
        self.assertTrue(any("week7-day3" in item for item in ids))
        self.assertEqual(detect_week_day(Path("Week8_Day5_notes.md")), (8, 5))

    def test_quiz_feedback_updates_study_memory(self):
        old_cwd = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            memory = MemoryAgent()
            memory.remember_quiz_feedback("Week 5 RAG quiz", "RAG retrieves context.", "Got it", "llama3.2")
            rows = memory.read()
            os.chdir(old_cwd)

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["mode"], "Quiz Feedback")
        self.assertEqual(rows[0]["quiz_result"], "Got it")

    def test_framework_returns_friendly_error_for_missing_index(self):
        framework = AgentFramework()
        framework.retriever.run = lambda _message: (_ for _ in ()).throw(
            FileNotFoundError("rag_index.json not found. Run: python ingest.py")
        )

        reply, rows, memory = list(framework.stream("What is RAG?", [], "llama3.2", "Answer"))[-1]

        self.assertIn("rag_index.json", reply)
        self.assertEqual(rows, [])
        self.assertIsInstance(memory, list)

    def test_config_file_controls_core_settings(self):
        self.assertIn(DEFAULT_MODEL, CHAT_MODELS)
        self.assertEqual(EMBED_MODEL, "nomic-embed-text")
        self.assertGreaterEqual(TOP_K, 1)

    def test_readme_documents_architecture_and_ingest(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("MVP Architecture", readme)
        self.assertIn("python ingest.py --source-dir", readme)
        self.assertIn("Your Quiz Answer", readme)


if __name__ == "__main__":
    unittest.main()
