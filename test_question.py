from questions import Question

success , message = Question.add_question(
    2,
    "What is java ?",
    "P L",
    "Coffe",
    "Browser",
    "Editor",
    "P L",
    

    1
)
print(message)

print(Question.get_all_questions())

