def print_model(unprinted_model, completed_model):
    while unprinted_model:
        current_model = unprinted_model.pop()
        print (f"Printing model: {current_model}")
        completed_model.append(current_model)
    
def show_completed_models(completed_model):
    print ("\nThe following models have been printed: ")
    for completed in completed_model:
        print (f"\t{completed}")