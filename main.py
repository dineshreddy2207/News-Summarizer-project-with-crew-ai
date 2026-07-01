from crew import crew
from dotenv import load_dotenv

load_dotenv()

# take input from user
topic = input("Enter your topic: ")

result = crew.kickoff(
    inputs={"topic": topic}
)

print("\nFINAL OUTPUT:\n")
print(result)