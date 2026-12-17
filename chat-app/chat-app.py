import os
import traceback
from dotenv import load_dotenv

# import namespaces
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider


def main():

    # Clear console
    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        # Load configuration
        load_dotenv()

        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")

        print("\nDEBUG INFO")
        print("Endpoint =", azure_openai_endpoint)
        print("Deployment =", model_deployment)
        print()

        # Create token provider
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(),
            "https://ai.azure.com/.default"
        )

        # Initialize OpenAI client
        openai_client = OpenAI(
            base_url=azure_openai_endpoint,
            api_key=token_provider
        )

        print("Client initialized successfully.\n")
        last_response_id = None

        # Main loop
        while True:

            input_text = input(
                '\nEnter a prompt (or type "quit" to exit): '
            )

            if input_text.lower() == "quit":
                print("Goodbye!")
                break

            if len(input_text.strip()) == 0:
                print("Please enter a prompt.")
                continue

            try:
                print("\nCalling model...")
                # Get a response

                # Get a response
                stream = openai_client.responses.create(
                            model=model_deployment,
                            instructions="You are a helpful AI assistant that answers questions and provides information.",
                            input=input_text,
                            previous_response_id=last_response_id,
                            stream=True
                )
                for event in stream:
                    if event.type == "response.output_text.delta":
                        print(event.delta, end="")
                    elif event.type == "response.completed":
                        last_response_id = event.response.id
                print()

            except Exception:
                print("\nREQUEST ERROR:")
                traceback.print_exc()

    except Exception:
        print("\nSTARTUP ERROR:")
        traceback.print_exc()


if __name__ == "__main__":
    main()