import pywebio
from pywebio import start_server
from pywebio.input import actions, input_group, radio
from pywebio.output import put_markdown, put_processbar, clear, toast, put_success, put_error

#data for quizzes
modules = [
    {
        "id": 1,
        "title": "Passwords",
        "questions": [
            {
                "question": "Which of these passwords is the most secure?",
                "options": ["passwor367", "worldcup1967", "qwerty12345", "hello-dog-monkey-spain"],
                "answer": "hello-dog-monkey-spain",
                "info": "Passwords consisting of 3 or more random words are both secure and easy to remember."
            },
            {
                "question": "What is the best way to keep track of your passwords?",
                "options": ["Write them in a notebook", "Use the same password everywhere", "Save them in an online document", "Use a password manager"],
                "answer": "Use a password manager",
                "info": "Password managers safely and securely store your passwords so you dont have to remember them."
            },
            {
                "question": "What should you do if a website you use has been involved in a data breach?",
                "options": ["Nothing", "Change your password for the site, along with anywhere you used the same one", "Delete your account on the website", "Send an angry email to the company asking why they had a data breach"],
                "answer": "Change your password for the site, along with anywhere you used the same one",
                "info": "Leaked passwords get tried on other sites so change it everywhere."
            },
            {
                "question": "Which one of your accounts would be most important to protect with a strong password?",
                "options": ["Your email account", "Your uber eats account", "A takeway app", "A gaming account"],
                "answer": "Your email account",
                "info": "Your email can be used to reset passwords alongside containing sensitive information."
            },


        ],
    },
    {
        "id": 2,
        "title": "Phishing",
        "questions": [
            {
                "question": "You have just recieved an email saying your student finance account will be shut unless you click a link, what do you do?",
                "options": ["Click the link", "Share the email to your friends as they need to know", "Dont click the link and report the email", "Ignore the email"],
                "answer": "Dont click the link and report the email",
                "info": "Scammers often use urgent threats to get you to click on links without thinking properly."
            },
            {
                "question": "How can you check where a link goes before clicking on it?",
                "options": ["Click the link and quickly close it", "Open it if the email looks real",
                            "Send it to a friend to open first", "Hover over it to see the real address"],
                "answer": "Hover over it to see the real address",
                "info": "A link can be disguised and hovering over it can show the real address.",
            },
        ],
    },
    {"id": 3, "title": "Wi-Fi safety", "questions": []},
    {"id": 4, "title": "Social Media", "questions": []},
    {"id": 5, "title": "Device Security", "questions": []},
]

#progress stats - store in memory so resets after an app restart

pass_score = 65
xp_per_correct = 10

progress_stats = {"xp": 0, "unlocked": [1], "passed": []}

xp_per_level = 50

def get_level(xp): #function to return the users level from their total xp
    return xp//xp_per_level + 1

def mark_quiz(questions, user_answers): #function to return how many correct answers
    score = 0
    for question, answer in zip(questions, user_answers): #zip to match each question with the user answer
        if answer == question["answer"]:
            score += 1
    return score

def update_progress(module_id, score, total): #adds xp after each quiz and if passed, unlocks the next one
    progress_stats["xp"] += score * xp_per_correct

    passed = score / total * 100 >= pass_score
    if passed:
        if module_id not in progress_stats["passed"]:
            progress_stats["passed"].append(module_id)
        next_id = module_id + 1
        if next_id <= len(modules) and next_id not in progress_stats["unlocked"]:
            progress_stats["unlocked"].append(next_id)
        return passed
def modules_page(): #page displaying modules and level/xp bar
    clear()
    put_markdown("# Cyber Learn")
    put_markdown(f"**Level {get_level(progress_stats['xp'])}** - {progress_stats['xp']} XP") #displays level and current xp

    put_processbar("xp", init=(progress_stats["xp"] % xp_per_level) / xp_per_level)

    buttons = []
    for module in modules:
        locked = module["id"] not in progress_stats["unlocked"]
        label = module["title"] + " (Locked)" if locked else module["title"]
        buttons.append({"label": label, "value": module["id"], "color": "secondary" if locked else "primary"})

    return actions("Modules", buttons=buttons)

def quiz_page(module): #displays all of the questions in the module and returns user answers
    clear()
    put_markdown(f"# {module['title']} Quiz")

    #add input buttons for each question
    inputs = []
    for i,q in enumerate(module["questions"]):
        inputs.append(radio(q["question"], options=q["options"], name=str(i), required=True))

    answers = input_group("Answer each question and then press the Submit button", inputs)

    #turn answers into a list in order of questions
    return [answers[str(i)] for i in range(len(module["questions"]))]

def results_page(module, user_answers, score, passed): #function to display score, xp, pass or fail and information for incorrect answers
    clear()
    total = len(module["questions"])
    put_markdown(f"# {module['title']} Results")
    put_markdown(f"## You scored {score}/{total} ({round(score/total *100)}%)")
    put_markdown(f"**+{score * xp_per_correct} XP**")

    #display pass or fail messages
    if passed:
        if module["id"] < len(modules):
            put_success(f"Passed! {modules[module['id']]['title']} is now unlocked.")
        else:
            put_success("Passed!")
    else:
        put_error(f"not passed - you need {pass_score}% to unlock the next module.")

    #display information for each incorrect answer
    for question, answer in zip(module["questions"], user_answers):
        if answer != question["answer"]:
            put_markdown(f"**{question['question']}**\n\nYou answered: {answer}\n\nCorrect answer: {question['answer']}\n\n*{question['info']}*")

    return actions("", buttons=[{"label": "Retake quiz", "value": "retake"}, {"label": "Back to the modules", "value": "back"}])

def main(): #app loop
    while True:
        module_id = modules_page()

        #block to prevent locked modules from being opened
        if module_id not in progress_stats["unlocked"]:
            toast("Locked - pass prior module to unlock!")
            continue

        module = modules[module_id -1] #so ids match the list order

        #this block displays quiz, marks the answers and displays the final score
        while True:
            user_answers = quiz_page(module)
            score = mark_quiz(module["questions"], user_answers)
            passed = update_progress(module_id, score, len(module["questions"]))
            choice = results_page(module, user_answers, score, passed)
            if choice == "back":
                break








if __name__ == "__main__":
    start_server(main, port=8080,debug=True)