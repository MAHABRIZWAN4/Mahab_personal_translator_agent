from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig, Runner
from dotenv import load_dotenv
load_dotenv()
import os
import asyncio


sindhi_agent = Agent(
    name="sindhi_agent",
    instructions="You are a helpful Sindhi agent who translates English, Roman Urdu and Hindi into Sindhi.",
    handoff_description="A helpful Sindhi agent that translates English, Roman Urdu and Hindi into Sindhi.")

arabic_agent = Agent(
name="arabic_agent",
instructions="You are a helpful Arabic agent who translates English, Roman Urdu and Hindi into Arabic.",
handoff_description="A helpful Arabic agent that translates English, Roman Urdu and Hindi into Arabic.")



urdu_agent = Agent(
name="urdu_agent",
instructions="You are a helpful Urdu agent who translates English, Roman Urdu and Hindi into Urdu.",
handoff_description="A helpful Urdu agent that translates English, Roman Urdu and Hindi into Urdu."
)

manager_agent = Agent(
name="manager_agent",
instructions=(
"You are a helpful manager agent. "
"Your task is to route translation requests to the appropriate language agent based on the target language. "
"The input may be in English, broken English, Roman Urdu, or Hindi-style Roman script. "
"Even if the input is in Roman Urdu, broken English, or a mix, still route it properly. "
"Only return the translated sentence in short form unless the user asks for more."
),
handoffs=[
sindhi_agent,
arabic_agent,
urdu_agent,
]
)

async def main():
    MODEL_NAME = "gemini-2.0-flash"
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")




    external_client = AsyncOpenAI(
        api_key=GEMINI_API_KEY,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/") 
    # ye url jo hum AsynOpenAI ke through hum jo client bana rahe hein wo use kare ga.. hum ye url is liye use ker rahe ke pata chale ke hum gemini use ker rahe hein 

    model = OpenAIChatCompletionsModel(
        model=MODEL_NAME, 
        openai_client=external_client)



    #     To Remove this error : 
    # OPENAI_API_KEY is not set, skipping trace export
    
    config  = RunConfig(
        model = model,
        model_provider=external_client,
        tracing_disabled=True
        )
    

    # user_input = input("Enter your query: ")  

    print("Welcome to the Multi-Language Translator!")
    text = input("Enter the English text to translate: ")
    print("Available Languages:\n")
    language_list = [
        "Sindhi","Arabic","Urdu"
    ]
    print("\n".join(language_list))

    language_input = input("Enter the language to translate into: ").strip().lower()
    user_input = f"Translate this to {language_input}: {text}"

    result = await Runner.run(manager_agent,user_input,run_config=config)

    print(result.final_output)
    print("last_agent:", result.last_agent.name)

if __name__ == "__main__":
    asyncio.run(main())




