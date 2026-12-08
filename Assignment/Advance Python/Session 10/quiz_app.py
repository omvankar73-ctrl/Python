import tkinter as tk
root = tk.Tk()
root.title("Indian Geography Quiz")
root.geometry("450x350")
root.resizable(False, False)
questions = [
    {
        "question": "1. What is the capital of India?",
        "options": ["Mumbai", "New Delhi", "Ahmedabad", "Chennai"],
        "answer": "New Delhi"
    },
    {
        "question": "2. Which is the longest river in India?",
        "options": ["Yamuna", "Godavari", "Ganga", "Narmada"],
        "answer": "Ganga"
    },
    {
        "question": "3. Which is the largest Indian state by area?",
        "options": ["Gujarat", "Rajasthan", "Maharashtra", "Madhya Pradesh"],
        "answer": "Rajasthan"
    },
    {
        "question": "4. Which mountain range is in northern India?",
        "options": ["Aravalli", "Western Ghats", "Himalayas", "Satpura"],
        "answer": "Himalayas"
    },
    {
        "question": "5. Which Indian state is famous for backwaters?",
        "options": ["Punjab", "Kerala", "Bihar", "Haryana"],
        "answer": "Kerala"
    }
]
# Store question index and score
state = {
    "index": 0,
    "score": 0
}


heading = tk.Label(
    root,
    text="INDIAN GEOGRAPHY QUIZ",
    font=("Arial", 16, "bold")
)
heading.grid(row=0, column=0, columnspan=2, pady=15)

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    wraplength=420
)
question_label.grid(row=1, column=0, columnspan=2, pady=10)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold")
)
result_label.grid(row=2, column=0, columnspan=2, pady=5)

score_label = tk.Label(
    root,
    text="Score: 0/5",
    font=("Arial", 11, "bold")
)
score_label.grid(row=3, column=0, columnspan=2, pady=5)

def check(option):
    current_question = questions[state["index"]]
    if option == current_question["answer"]:
        result_label.config(text="Correct!", fg="green")
        state["score"] += 1
    else:
        result_label.config(
            text="Wrong! Correct answer: " + current_question["answer"],
            fg="red"
        )
    score_label.config(
        text=f"Score: {state['score']}/5"
    )
    for button in option_buttons:
        button.config(state="disabled")

option_buttons = []
for i in range(4):
    button = tk.Button(
        root,
        text="",
        width=20,
        font=("Arial", 10)
    )

    button.grid(
        row=4 + i // 2,
        column=i % 2,
        padx=10,
        pady=8
    )
    option_buttons.append(button)

def load_question():
    current_question = questions[state["index"]]
    question_label.config(
        text=current_question["question"]
    )
    result_label.config(text="")
    for i, option in enumerate(current_question["options"]):
        option_buttons[i].config(
            text=option,
            state="normal",
            command=lambda option=option: check(option)
        )
def show_result():
    question_label.config(
        text=f"Your score: {state['score']}/5",
        font=("Arial", 16, "bold")
    )
    result_label.config(text="Quiz Completed!")
    score_label.grid_remove()
    for button in option_buttons:
        button.grid_remove()
    next_button.grid_remove()
    restart_button.grid(
        row=4,
        column=0,
        columnspan=2,
        pady=20
    )

def next_question():
    if state["index"] < 4:
        state["index"] += 1
        load_question()
    else:
        show_result()

def restart_quiz():
    state["index"] = 0
    state["score"] = 0
    score_label.config(text="Score: 0/5")
    score_label.grid()
    restart_button.grid_remove()
    next_button.grid()
    for button in option_buttons:
        button.grid()
    load_question()

next_button = tk.Button(
    root,
    text="Next",
    width=15,
    command=next_question
)
next_button.grid(
    row=7,
    column=0,
    columnspan=2,
    pady=10
)
restart_button = tk.Button(
    root,
    text="Restart Quiz",
    width=15,
    command=restart_quiz
)
load_question()
root.mainloop()
