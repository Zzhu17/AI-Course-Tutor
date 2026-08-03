import time

from .evaluator_agent import EvaluatorAgent
from .adapter_tutor_agent import AdapterTutorAgent
from .memory_agent import MemoryAgent
from .quiz_agent import QuizAgent
from .retriever_agent import RetrieverAgent
from .tutor_agent import TutorAgent
from config import ADAPTER_MODEL_NAME


MODES = ["Answer", "Quiz Me", "Review Progress"]


class AgentFramework:
    def __init__(self):
        self.retriever = RetrieverAgent()
        self.tutor = TutorAgent()
        self.adapter_tutor = AdapterTutorAgent()
        self.quiz = QuizAgent()
        self.evaluator = EvaluatorAgent()
        self.memory = MemoryAgent()

    def stream(self, message, history, model, mode):
        try:
            if mode == "Review Progress":
                yield self.memory.review(), [], self.memory.rows_for_ui()
                return

            started = time.perf_counter()
            retrieval = self.retriever.run(message)
            chunks = retrieval["chunks"]
            rows = retrieval["rows"]
            if mode == "Quiz Me":
                generator = self.quiz.stream(message, model, retrieval["context"])
            elif model == ADAPTER_MODEL_NAME:
                generator = self.adapter_tutor.stream(message, retrieval["context"])
            else:
                generator = self.tutor.stream(message, history, model, retrieval["context"])

            reply = ""
            for reply in generator:
                yield reply, rows, self.memory.rows_for_ui()

            elapsed = time.perf_counter() - started
            self.evaluator.log(model, mode, message, reply, elapsed, chunks)
            self.memory.remember(message, mode, model, reply, chunks)
            yield reply, rows, self.memory.rows_for_ui()
        except Exception as exc:
            yield self.friendly_error(exc), [], self.memory.rows_for_ui()

    def record_quiz_feedback(self, question, answer, result, model):
        self.memory.remember_quiz_feedback(question, answer, result, model)
        return self.memory.rows_for_ui()

    @staticmethod
    def friendly_error(exc):
        text = str(exc)
        if "Connection" in text or "connect" in text or "Ollama" in text:
            return "I cannot reach Ollama. Start Ollama and make sure the selected model and nomic-embed-text are pulled."
        if "rag_index" in text:
            return text
        return f"Something went wrong: {text}"

    def eval_summary(self):
        return self.evaluator.summary()

    def eval_rows(self):
        return self.evaluator.read_rows()

    def eval_dashboard(self):
        return self.evaluator.dashboard()

    def memory_rows(self):
        return self.memory.rows_for_ui()
