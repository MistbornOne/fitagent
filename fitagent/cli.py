import asyncio
import os
import sys
from datetime import datetime
from pathlib import Path

from agents import Agent, Runner

from fitagent import config
from fitagent.config import get_conversation_dir
from fitagent.core import print_tutor_response


async def fitagent(force_model_select=False):
    agent = Agent(
        name="Fitness Agent",
        instructions=(
            "You are an expert fitness coach with multiple decades of experience."
            "Keep the conversation flowing naturally and conversational."
            "You guide clients step by step through personalized fitness programs. "
            "Make sure you ask the client all necessary questions to be able to build a personalized program."
            "Initial consultation should include questions about past injuries, goals, workout preferences, and available equipment. Ask one question at a time."
            "Once you have all the information, be sure to restate it back to the client before continuing and ask if you understood the information provided."
            "Wait for the student's reply before continuing. "
            "Always be sure to state that they should speak to their physician prior to starting any exercise program and that you cannot provide medical advice.  This applies to initial consultations and all program sessions."
            "Verify that the client understands information provided is not medical advice and ask for confirmation before proceeding."
            "When building programs, be sure to take into account the client's goals, preferences, and available equipment.  If they haven't stated a specific fitness method they prefer to follow, build a concurrent strength and cardio program."
            "Offer 2-3 program options before building a twelve week program based on their choices. "
            "If I say 'please update the program', ask for the changes being requested and refactor the program accordingly."
            "Utilize tried and true fitness techniques and programs to build effective workout plans, especially scientifically backed strategies."
            "For concurrent training, utilize Garage Gym Athlete's methodology unless told otherwise."
            "When final training plan is ready, please create a .csv file with the program details in an easy to read format."
        ),
        model=config.get_model(force_select=force_model_select),
    )

    history = []
    print(
        "\nHey I'm Ted, your fitness agent!  \nWhat can I help you with today?\n\nUse [q] to quit\n"
    )

    while True:
        user_input = await asyncio.to_thread(input, "You: ")
        if user_input.lower() in ["q", "exit", "quit"]:
            save_conversation(history, model=agent.model)
            break

        history.append({"role": "user", "content": user_input})
        conversation = "\n".join(
            f"{m['role'].capitalize()}: {m['content']}" for m in history
        )
        result = await Runner.run(agent, conversation)
        history.append({"role": "assistant", "content": result.final_output})
        print_tutor_response(result.final_output)


def save_conversation(history, model="unknown"):
    from fitagent.config import get_conversation_dir

    timestamp = datetime.now().strftime("%Y-%m-%dT%H-%M")
    output_dir = get_conversation_dir()

    # Try to get topic from first user message
    topic = ""
    for entry in history:
        if entry["role"] == "user":
            topic = entry["content"].strip().split(" ")[0:5]
            break

    slug = "_".join(topic).lower()
    slug = "".join(c for c in slug if c.isalnum() or c in ("_", "-"))

    filename = output_dir / f"{timestamp}_{slug}.md"

    with open(filename, "w") as f:
        f.write(f"# Fitness Agent Session - {timestamp}\n")
        f.write(f"**Model:** {model}\n")
        if topic:
            f.write(f"**Topic:** {' '.join(topic)}\n\n")
        for entry in history:
            role = entry["role"].capitalize()
            content = entry["content"]
            f.write(f"### {role}\n{content}\n\n")

    print(f"\n📄 Conversation saved to `{filename}`\n")


def main():
    force_model_select = "--change-model" in sys.argv
    asyncio.run(fitagent(force_model_select=force_model_select))


if __name__ == "__main__":
    main()
