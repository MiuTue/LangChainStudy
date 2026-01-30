from dotenv import load_dotenv
import os

load_dotenv()

def main():
    print("Hello from langchain-course!")
    print(os.environ.get("OPEN_AI_KEY"))
    print(os.environ.get("GOOGLE_AI_KEY"))


if __name__ == "__main__":
    main()
