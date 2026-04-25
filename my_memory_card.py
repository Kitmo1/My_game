from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget,
    QHBoxLayout, QVBoxLayout,
    QGroupBox, QButtonGroup, QRadioButton,
    QPushButton, QLabel
)
from random import shuffle


class Question:
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3


questions_list = [
    {
        'question': 'Выбери перевод слова "переменная"',
        'right_answer': 'variable',
        'wrong1': 'variation',
        'wrong2': 'variant',
        'wrong3': 'changing'
    },
    {
        'question': 'Какой цвет получится при смешении синего и жёлтого?',
        'right_answer': 'Зелёный',
        'wrong1': 'Красный',
        'wrong2': 'Фиолетовый',
        'wrong3': 'Оранжевый'
    },
    {
        'question': 'В каком году распался СССР?',
        'right_answer': '1991',
        'wrong1': '2000',
        'wrong2': '1945',
        'wrong3': '1981'
    },
    {
        'question': 'Какой символ используется для комментариев в Python?',
        'right_answer': '#',
        'wrong1': '//',
        'wrong2': '/*',
        'wrong3': '--'
    },
    {
        'question': 'На каком материке нет действующих вулканов?',
        'right_answer': 'Австралия',
        'wrong1': 'Африка',
        'wrong2': 'Северная Америка',
        'wrong3': 'Евразия'
    }
]


shuffle(questions_list)

app = QApplication([])


btn_OK = QPushButton('Ответить')
lb_Question = QLabel('Самый сложный вопрос в мире!')

RadioGroupBox = QGroupBox("Варианты ответов")
rbtn_1 = QRadioButton('Вариант 1')
rbtn_2 = QRadioButton('Вариант 2')
rbtn_3 = QRadioButton('Вариант 3')
rbtn_4 = QRadioButton('Вариант 4')

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)
RadioGroupBox.setLayout(layout_ans1)

AnsGroupBox = QGroupBox("Результат теста")
lb_Result = QLabel('прав ты или нет?')
lb_Correct = QLabel('ответ будет тут!')
layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, alignment=(Qt.AlignLeft | Qt.AlignTop))
layout_res.addWidget(lb_Correct, alignment=Qt.AlignHCenter, stretch=2)
AnsGroupBox.setLayout(layout_res)

layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(lb_Question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()

layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=2)
layout_line3.addStretch(1)

layout_card = QVBoxLayout()
layout_card.addLayout(layout_line1, stretch=2)
layout_card.addLayout(layout_line2, stretch=8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=1)
layout_card.addStretch(1)
layout_card.setSpacing(5)

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]


current_question = 0
score = 0

def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Следующий вопрос')

def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Ответить')
    RadioGroup.setExclusive(False)
    for btn in answers:
        btn.setChecked(False)
    RadioGroup.setExclusive(True)

def ask(q_dict):
    shuffle(answers)
    answers[0].setText(q_dict['right_answer'])
    answers[1].setText(q_dict['wrong1'])
    answers[2].setText(q_dict['wrong2'])
    answers[3].setText(q_dict['wrong3'])
    lb_Question.setText(q_dict['question'])
    lb_Correct.setText(q_dict['right_answer'])
    show_question()

def show_correct(res):
    lb_Result.setText(res)
    show_result()

def check_answer():
    global current_question, score
    if btn_OK.text() == 'Ответить':
        if answers[0].isChecked():
            show_correct('Правильно!')
            score += 1
        else:
            show_correct('Неверно!')
        btn_OK.setText('Следующий вопрос')
    else:
        current_question += 1
        if current_question < len(questions_list):
            ask(questions_list[current_question])
        else:
            show_final_result()

def show_final_result():
    lb_Question.setText(f'Тест завершён!\nПравильных ответов: {score} из {len(questions_list)}')
    RadioGroupBox.hide()
    AnsGroupBox.hide()
    btn_OK.setText('Завершить')
    btn_OK.clicked.disconnect()
    btn_OK.clicked.connect(app.quit)


btn_OK.clicked.connect(check_answer)

window = QWidget()
window.setLayout(layout_card)
window.setWindowTitle('Memo Card')
ask(questions_list[current_question]) 
window.resize(500, 300)
window.show()

app.exec()

# это мое второе изменения файла на github
print("Hello world")
