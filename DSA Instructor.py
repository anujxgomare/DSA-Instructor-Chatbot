from google import genai

client = genai.Client(api_key="AIzaSyDzNkg1NjyhPExl21W4f2vFqcsLhNOZjSA")

chat = client.chats.create(
    model="gemini-2.5-flash",
    config={
    "system_instruction" : "You are a Data Structure and Algorithms instructor. Give answers to the solutions in short. If the user ask any question irrelevent to data structure and algorithm tell me you dumb keep quiet"
    }
)
print("Chat started (type 'exit' to stop)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chat.send_message(user_input)

    print("AI:", response.text, "\n")