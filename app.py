import pywebio
from pywebio import start_server
from pywebio.output import put_markdown

def main(): #define main page
    put_markdown("Cyber Learn")
    put_markdown("Modules")


if __name__ == "__main__":
    start_server(main, port=8080,debug=True)