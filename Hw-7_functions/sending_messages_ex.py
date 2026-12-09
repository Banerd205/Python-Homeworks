short_messages = ["Hello!", "How are you?", "Goodbye!"]
sent_messages = []
def send_messages(short_messages):
    """
    This function takes a list of short messages and print each messages
    """
    while short_messages:
        current_message = short_messages.pop(0)
        print (current_message)
        sent_messages.append(current_message)

send_messages(short_messages)
print (sent_messages)