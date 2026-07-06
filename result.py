from database import Database
from questions import Question

class Result:
    FILE_NAME = "data/results.json"
    @classmethod

    def submit_test(
        cls,
        student_id,
        test,
        answers=None,
        answer=None
    ):
        if answers is None:
            answers = answer or {}

        questions = Question.get_all_questions()

        score = 0
        total_marks = 0
        correct = 0
        wrong = 0

        answer_details = []

        for q_id in test["questions"]:
            current_question = None

            for q in questions:
                if q["question_id"] == q_id:
                    current_question = q
                    break
            if current_question is None:
                continue   

            total_marks += current_question.get("marks", 0)

            student_answer = answers.get(str(q_id)) 

            is_correct = (
                student_answer == current_question.get("correct_answer")
            )

            if  is_correct :
                score += current_question.get("marks", 0)
                correct += 1

            else:
                wrong = wrong + 1

            answer_details.append({
                "question_id":q_id,
                "question":current_question.get("question", "No question text"),
                "student_answer":student_answer,
                "correct_answer": current_question.get("correct_answer"),
                "marks":current_question.get("marks", 0),
                "status":"correct" if is_correct else "wrong"
            })   

        percentage = 0

        if total_marks > 0:
            percentage = round((score / total_marks) * 100, 2)

        result = {
            "student_id": student_id,
            "test_id": test["test_id"],
            "test_title": test["title"],
            "total_marks": total_marks,
            "score": score,
            "correct": correct,
            "wrong": wrong,
            "percentage": percentage,
            "answers": answer_details
        }

        results = Database.load_data(cls.FILE_NAME)
        results.append(result)
        Database.save_data(cls.FILE_NAME, results)

        return result
    @classmethod
    def get_student_result(
        cls,
        student_id
    ):
        results = Database.load_data(
            cls.FILE_NAME
        )  
              
        return [
            result
            for result in results
            if result["student_id"] == student_id
        ]

    @classmethod
    def get_all_results(cls):
        return Database.load_data(cls.FILE_NAME)
