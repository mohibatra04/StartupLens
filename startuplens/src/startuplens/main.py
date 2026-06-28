from dotenv import load_dotenv
load_dotenv()

from startuplens.crew import startuplens_crew

def run():
    inputs = {"idea": "ai finance app for students"}
    startuplens_crew.kickoff(inputs=inputs)

if __name__ == "__main__":
    run()