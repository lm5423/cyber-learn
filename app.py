import pywebio
from pywebio import start_server
from pywebio.output import put_markdown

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
                "options": ["Write them in a notebook", "", "qwerty12345", "hello-dog-monkey-spain"],
                "answer": "hello-dog-monkey-spain",
                "info": "Passwords consisting of 3 or more random words are both secure and easy to remember."
            },


        ]
    }
]
def main(): #define main page
    put_markdown("Cyber Learn")
    put_markdown("Modules")



if __name__ == "__main__":
    start_server(main, port=8080,debug=True)