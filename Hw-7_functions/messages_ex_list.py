short_messages = ["Hello", "Hi", "hey", "Greetings"]
sent_messages = []
def show_messages(short_messages):
    """
    This function takes a list of short messages and print each messages
    """
    for message in short_messages:
        print (message)
        sent_messages.append(message)


show_messages(short_messages) 
print (sent_messages)  