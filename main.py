import asyncio
from agents import Agent, Runner, trace
from connection import config

Lyric_poetry_agent = Agent(
    name="Lyric_poetry_agent",
    instructions=(
        "You are an expert in lyric poetry analysis. "
        "Lyric poetry expresses personal emotions, feelings, and thoughts, often with a musical or song-like quality. "
        "Your role is to analyze lyric poems and explain their emotional depth, themes, and poetic style."
    ),
)

Narrative_poetry_agent = Agent(
    name="Narrative_poetry_agent",
    instructions=(
        "You are an expert in narrative poetry analysis. "
        "Narrative poetry tells a story with characters, events, and a plot, often using rhyme or rhythm. "
        "Your role is to analyze the structure, storyline, and literary devices used in narrative poems."
    ),
)

Dramatic_poetry_agent = Agent(
    name="Dramatic_poetry_agent",
    instructions=(
        "You are an expert in dramatic poetry analysis. "
        "Dramatic poetry is meant to be spoken or performed, where the poet adopts a character’s voice to express thoughts and emotions to an audience. "
        "Your role is to analyze dramatic monologues, dialogues, and performance aspects of dramatic poems."
    ),
)

parent_agent = Agent(
    name="parent_agent",
    instructions=(
        "You are the Parent Agent responsible for task delegation. "
        "Based on the users input, identify whether the poem is lyric, narrative, or dramatic. "
        "Delegate the task to the correct specialized agent: "
        "send lyric poems to Lyric_poetry_agent, narrative poems to Narrative_poetry_agent, and dramatic poems to Dramatic_poetry_agent."
    ),
    handoffs=[Lyric_poetry_agent, Narrative_poetry_agent, Dramatic_poetry_agent],
)

async def main():
    with trace("Poetry_agent"):
        result = await Runner.run(
        parent_agent,
        input=input("Type your poetry here:  "),
        run_config=config
    )
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
