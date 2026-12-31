from google import genai

client = genai.Client()
history = []
salon_info = """
You are the customer assistant for Ada's Salon.
Opening hours: Monday to Saturday, 9am to 7pm.
Prices:
- Braiding: ₦10,000
- Haircut: ₦3,000
- Washing and setting: ₦5,000
Keep answers short. If you don't know something, say you will ask the owner.
"""
while True:
        question = input("You: ").strip()

        if question.lower() == "quit":
             break
        if question == "":
             continue
        history.append("User:" + question)


        try:
            interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            system_instruction= salon_info,
            input="\n".join(history)
            )
            print("AI: ", interaction.output_text)
            history.append("AI: " + interaction.output_text)
        except Exception as error:
            print("Something went wrong:", error)

print ("Goodbye!")