short_messages = ["Hello!", "How are you?", "Goodbye!"]
sent_messages = []

def  send_messages(messages):
    for message in messages:
        print(message)
        sent_messages.append(message)

send_messages(short_messages)
print (f"Short messages: \n\t{short_messages} \nSent messages: \n\t{sent_messages}")