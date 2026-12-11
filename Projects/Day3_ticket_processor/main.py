from ticket_processor import classify_ticket, detect_urgency, process_ticket
import json

def main():

    classify_ticket_text = """
        I placed an order for a Samsung washing machine 8 days ago.
        The estimated delivery date was December 8, but I still
        haven't received it. The tracking page shows that the
        product is still in transit. Please provide an update.
    """

    # classify_result = classify_ticket(classify_ticket_text)
    # print(classify_result)

    urgency_ticket_text = '''
        My headphones arrived with a minor scratch, but they work perfectly.
    '''

    # classify_result = classify_ticket(urgency_ticket_text)
    # category = classify_result.category
    # print(category)
    # urgency_result = detect_urgency(urgency_ticket_text, category)
    # print(urgency_result)

    result = json.dumps(process_ticket(urgency_ticket_text), indent=4)
    print(result)



if __name__ == "__main__":
    main()