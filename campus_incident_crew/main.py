from src.crew_setup import run_crew

if __name__ == "__main__":
    text = "Broken window in building B, room 215. Glass on the floor and students nearby."
    result = run_crew(text)
    print("\n=== RESULT ===")
    print(result)