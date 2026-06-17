from huggingface_hub import InferenceClient
# from config import hf_api_key

#InferenceClient is a class from the huggingface_hub library. It provides an interface to interact with Hugging Face's Inference API, allowing you to send requests to various models hosted on the Hugging Face platform.
MODELS = [
    "ByteDance/SDXL-Lightning",
    "stabilityai/stable-diffusion-xl-base-1.0",
    "stabilityai/sdxl-turbo",
    "runwayml/stable-diffusion-v1-5",
]

client = InferenceClient(api_key=hf_api_key)

#print(f"Primary model: {MODELS[0]}")

prompt = input("Enter prompt: ").strip()

print("Generating image...\n")

success = False

for model in MODELS:
    print(f"Trying: {model}")

    try:
        image = client.text_to_image(
            prompt=prompt,
            model=model
        )

        filename = "generated_image.png"
        image.save(filename)

        print(f"\n✅ Image generated using: {model}")
        print(f"Saved as: {filename}")

        image.show()

        success = True
        break

    except Exception as e:
        print(f"❌ Failed with {model}")
        print(f"Reason: {e}\n")

if not success:
    print("❌ All models failed.")
    print("Check your API key, internet connection, or model availability.")