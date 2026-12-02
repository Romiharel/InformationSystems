import pandas as pd
import random


class Question:
    def __init__(self, question, answers, correct_answer, img, correct_position):
        self.question = question
        self.answers = answers
        self.correct_answer = correct_answer
        self.img = img
        self.correct_position = correct_position


# טעינת הטבלה המעורבבת פעם אחת בלבד
_shuffled_df = None


def _load_and_shuffle_questions():
    global _shuffled_df
    if _shuffled_df is None:
        df = pd.read_csv("db_questions.csv")
        _shuffled_df = df.sample(frac=1).reset_index(drop=True)
    return _shuffled_df


def read_question(k):
    df = _load_and_shuffle_questions()
    row = df.iloc[k]

    # רשימת התשובות המקורית
    answers_list = [row["answer1"], row["answer2"], row["answer3"], row["answer4"]]

    # שמירת הטקסט של התשובה הנכונה (correctAnswer הוא 1-4, ולכן -1 לאינדקס)
    correct_text = answers_list[int(row["correctAnswer"]) - 1]

    # ערבוב התשובות
    random.shuffle(answers_list)

    # מציאת המיקום החדש של התשובה הנכונה (1-4 להתאמה ל-route)
    correct_position = answers_list.index(correct_text) + 1

    question = Question(row["question"],
                    answers_list,
                    row["correctAnswer"],
                    row["img_file"],
                    correct_position)

    return question


def total_questions():
    df = _load_and_shuffle_questions()
    num_rows = len(df)

    return num_rows
