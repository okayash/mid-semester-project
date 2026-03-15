from orchestral import Agent, define_tool
from orchestral.llm import Ollama

@define_tool()
def get_exoplanet_info(name: str) -> str:
    """Return basic information about a known exoplanet."""
    planets = {
        "WASP-39b": "A hot Saturn-like exoplanet about 700 light-years away.",
        "HD 209458b": "One of the first transiting exoplanets discovered.",
        "Kepler-22b": "A planet located in the habitable zone of its star."
    }
    return planets.get(name, "Planet not found.")

agent = Agent(
    llm=Ollama(model="llama3.2:3b"),
    tools=[get_exoplanet_info],
    system_prompt="""
You are an exoplanet research assistant inspired by the ASTER system
described in the Orchestral AI paper.
Use tools to retrieve planetary information and explain results clearly.
"""
)

print("Exoplanet Research Assistant")
print("Type 'quit' to exit.\n")

while True:
    query = input("User: ")

    if query.lower() == "quit":
        break

    response = agent.run(query)
    print("\nAgent:", response, "\n")