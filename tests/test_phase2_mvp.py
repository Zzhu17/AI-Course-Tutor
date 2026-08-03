import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agents.adapter_tutor_agent import AdapterTutorAgent
from agents.evaluator_agent import EvaluatorAgent
from config import VECTOR_BACKEND
from vector_store import ChromaVectorStore, JsonVectorStore


class Phase2MVPTests(unittest.TestCase):
    def test_json_vector_store_retrieves_by_similarity_and_week(self):
        chunks = [
            {"id": "week5-day1", "week": 5, "embedding": [1, 0], "title": "RAG", "content": "rag"},
            {"id": "week8-day5", "week": 8, "embedding": [0, 1], "title": "Agents", "content": "agents"},
        ]
        store = JsonVectorStore(chunks)

        results = store.retrieve([0, 1], week=8, top_k=1)

        self.assertEqual(results[0]["id"], "week8-day5")
        self.assertEqual(VECTOR_BACKEND, "json")

    def test_chroma_backend_is_available_as_optional_class(self):
        self.assertEqual(ChromaVectorStore.COLLECTION_NAME, "course_chunks")

    def test_evaluation_dashboard_counts_runs_and_low_confidence(self):
        old_cwd = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            evaluator = EvaluatorAgent()
            evaluator.log("llama3.2", "Answer", "q1", "reply", 1.0, [{"id": "a", "title": "A", "score": 0.9}])
            evaluator.log("llama3.2", "Quiz Me", "q2", "reply", 3.0, [{"id": "b", "title": "B", "score": 0.1}])
            dashboard = dict(evaluator.dashboard())
            os.chdir(old_cwd)

        self.assertEqual(dashboard["total_runs"], 2)
        self.assertEqual(dashboard["low_confidence_runs"], 1)
        self.assertEqual(dashboard["mode_Answer"], 1)
        self.assertEqual(dashboard["mode_Quiz Me"], 1)

    def test_adapter_agent_reports_missing_adapter_without_crashing(self):
        with tempfile.TemporaryDirectory() as tmp:
            agent = AdapterTutorAgent(adapter_path=Path(tmp) / "missing-adapter")
            reply = list(agent.stream("What is RAG?", "context"))[-1]

        self.assertIn("not available", reply)

    def test_deployment_docs_state_registration_requirements(self):
        deployment = (ROOT / "DEPLOYMENT.md").read_text(encoding="utf-8")
        dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")

        self.assertIn("Hugging Face Spaces", deployment)
        self.assertIn("requires Hugging Face registration", deployment)
        self.assertIn("OLLAMA_URL", deployment)
        self.assertIn("CMD", dockerfile)


if __name__ == "__main__":
    unittest.main()

