from hr_assistant.pipeline import ask, build_hr_assistant

def main():
    print("Building the HR policy assistant...")
    agent = build_hr_assistant()
    print("Assitant ready! \n")

    demo_question = [
        "How many paid leave days do I get?",
        "What is the notice period during probation?",
        "Can I work from home every day?"
    ]

    for ques in demo_question:
        print("="*60)
        print("Question:", ques)
        print("-"*60)
        print("Agent:", ask(agent, ques))
        print("="*60)
        print()

if __name__ == "__main__":
    main()