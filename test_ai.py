from rule_engine import detect_algorithm

def run_test():
    messages = []
    
    # User asks first prompt
    prompt1 = "I need to find the shortest path in a weighted graph."
    messages.append({"role": "user", "content": prompt1})
    print("User:", prompt1)
    
    res1 = detect_algorithm(prompt1, messages)
    print("\nBot:", res1)
    messages.append({"role": "bot", "content": res1})
    
    # User asks follow-up prompt
    prompt2 = "Can you provide the python code for it?"
    messages.append({"role": "user", "content": prompt2})
    print("\nUser:", prompt2)
    
    res2 = detect_algorithm(prompt2, messages)
    print("\nBot:", res2)

if __name__ == "__main__":
    run_test()
