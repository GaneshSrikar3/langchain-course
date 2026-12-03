
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

load_dotenv()


def main():
    print("Hello from langchain-course!")

    information = """
    The Triumph Speed Twin 900 is a modern classic roadster
    powered by a 900cc liquid-cooled parallel-twin engine.

    It delivers 65 PS and 80 Nm of torque.
    It features cornering ABS, traction control,
    Road and Rain riding modes.

    Riders praise its low-end grunt and nimble city handling.
    Some criticize its headlight output and basic display.
    """

    summary_template = """
    Given the information {information} about the bike,
    create:

    1. A short summary.
    2. A list of pros.
    3. A list of cons.
    """

    prompt = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    llm = ChatOllama(model="gemma3:270m",temperature=0)
   # llm = ChatOpenAI(model="gpt-5", temperature=0)

    chain = prompt | llm

    response = chain.invoke({
        "information": information
    })

    print(response.content)


if __name__ == "__main__":
    main()
