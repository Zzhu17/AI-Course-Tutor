import time

from .evaluator_agent import EvaluatorAgent
from .memory_agent import MemoryAgent
from .quiz_agent import QuizAgent
from .retriever_agent import RetrieverAgent
from .tutor_agent import TutorAgent


MODES = ["Answer", "Quiz Me", "Review Progress"]


class AgentFramework:
    def __init__(self):
        self.retriever = RetrieverAgent()
        self.tutor = TutorAgent()
        self.quiz = QuizAgent()
        self.evaluator = EvaluatorAgent()
        self.memory = MemoryAgent()

    def stream(self, message, history, model, mode):
        if mode == "Review Progress":
            yield self.memory.review(), [], self.memory.rows_for_ui()
            return

        started = time.perf_counter()
        retrieval = self.retriever.run(message)
        chunks = retrieval["chunks"]
        rows = retrieval["rows"]
        generator = (
            self.quiz.stream(message, model, retrieval["context"])
            if mode == "Quiz Me"
            else self.tutor.stream(message, history, model, retrieval["context"])
        )

        reply = ""
        for reply in generator:
            yield reply, rows, self.memory.rows_for_ui()

        elapsed = time.perf_counter() - started
        self.evaluator.log(model, mode, message, reply, elapsed, chunks)
        self.memory.remember(message, mode, model, reply, chunks)
        yield reply, rows, self.memory.rows_for_ui()

    def eval_summary(self):
        return self.evaluator.summary()

    def eval_rows(self):
        return self.evaluator.read_rows()

    def memory_rows(self):
        return self.memory.rows_for_ui()

