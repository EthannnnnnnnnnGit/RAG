class Evaluate():
    def __init__(self):
        ...

    def evaluate(self, student_path: str,  answer_path: str) -> None:
        answers, answered = self.load_result(student_path, answer_path)

    def load_result(self, student_path: str,
                    answer_path: str) -> tuple[list, list]:
        try:
            with open(student_path, "r") as f:
                f.read()
            with open(student_path, "r") as f:
                f.read()
        except OSError:
            print("Issue while reading file")
        except Exception:
            print("File is not expected format")

    def score_result(self) -> None:
        ...
