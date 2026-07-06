def get_question_value(question, key, default=""):
    if not isinstance(question, dict):
        return default
    return question.get(key, default)
