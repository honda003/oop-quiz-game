from qustion_model import Question
from quiz_brain import QuizBrain
from data import question_data

question_bank = []

for data in question_data:
    question_text = data["text"]
    question_answer = data["answer"]
    new_question = Question(question_text,question_answer)
    question_bank.append(new_question)


quiz = QuizBrain(question_bank)
quiz.next_question()
x = quiz.still_has_question()

while x < 12:
    quiz.next_question()
    x = quiz.still_has_question()

