# rule_engine.py

# 🔹 Import Gemini fallback
from ai_refiner import ask_gemini


# ---------------- Conversational Formatter ----------------
def format_conversational_output(result, problem, language):
    return f"""
👋 Hey! I’ve analyzed your problem:

📝 **Problem:** "{problem}"

🎯 **Suggested Algorithm:** {result['name']}

💡 **Why this algorithm?**  
{result['reason']}

⏱ **Time Complexity:** {result['time']}  
💾 **Space Complexity:** {result['space']}

✨ This algorithm fits well because it efficiently solves the given problem optimally.

If you'd like, I can:
• Explain how {result['name']} works step-by-step  
• Provide pseudocode  
• Generate {language} implementation  
• Compare it with other algorithms  

Just tell me what you’d like next! 🚀
"""


# ---------------- Main Detection Engine ----------------
def detect_algorithm(problem, messages=None, language="Python"):
    problem_lower = problem.lower()

    # 🔥 Algorithm Knowledge Base
    algorithms = [
        {
            "name": "Merge Sort",
            "keywords": ["sort", "divide", "conquer", "merge"],
            "time": "O(n log n)",
            "space": "O(n)",
            "reason": "Stable and efficient divide-and-conquer sorting algorithm."
        },
        {
            "name": "Quick Sort",
            "keywords": ["sort", "pivot", "partition"],
            "time": "O(n log n) average",
            "space": "O(log n)",
            "reason": "Efficient in-place sorting algorithm using partition strategy."
        },
        {
            "name": "Binary Search",
            "keywords": ["sorted", "search", "binary"],
            "time": "O(log n)",
            "space": "O(1)",
            "reason": "Efficient searching technique for sorted arrays."
        },
        {
            "name": "Breadth First Search (BFS)",
            "keywords": ["unweighted", "shortest", "level", "graph"],
            "time": "O(V + E)",
            "space": "O(V)",
            "reason": "Best for shortest path in unweighted graphs."
        },
        {
            "name": "Dijkstra Algorithm",
            "keywords": ["shortest", "path", "weighted"],
            "time": "O((V + E) log V)",
            "space": "O(V)",
            "reason": "Efficient for shortest path in weighted graphs without negative weights."
        },
        {
            "name": "Bellman-Ford Algorithm",
            "keywords": ["shortest", "negative", "weight"],
            "time": "O(VE)",
            "space": "O(V)",
            "reason": "Handles graphs with negative edge weights."
        },
        {
            "name": "Dynamic Programming",
            "keywords": ["optimal", "maximize", "minimize", "subproblem", "dp", "knapsack"],
            "time": "Varies based on problem",
            "space": "Varies based on problem",
            "reason": "Used when problem can be broken into overlapping subproblems."
        },
        {
            "name": "Kosaraju’s Algorithm",
            "keywords": ["strongly connected", "scc", "components", "directed graph"],
            "time": "O(V + E)",
            "space": "O(V)",
            "reason": "Used to find strongly connected components in a directed graph using DFS and graph transpose."
        },
        {
            "name": "Tarjan’s Algorithm",
            "keywords": ["strongly connected", "scc", "low link"],
            "time": "O(V + E)",
            "space": "O(V)",
            "reason": "Efficient single-pass DFS algorithm to find strongly connected components."
        },
        {
            "name": "Backtracking",
            "keywords": ["permutation", "combination", "constraint", "n queen"],
            "time": "Exponential",
            "space": "Varies",
            "reason": "Used for constraint satisfaction and combinatorial problems."
        }
    ]

    best_match = None
    highest_score = 0

    # 🔎 Scoring Logic
    for algo in algorithms:
        score = sum(1 for keyword in algo["keywords"] if keyword in problem_lower)

        if score > highest_score:
            highest_score = score
            best_match = algo

    # ✅ If strong rule match found
    if best_match and highest_score >= 2:
        def stream_string(s):
            # Stream by words to mimic LLM typing
            words = s.split(" ")
            for i, word in enumerate(words):
                if i < len(words) - 1:
                    yield word + " "
                else:
                    yield word
        return stream_string(format_conversational_output(best_match, problem, language))

    # 🤖 If weak or no match → Use Gemini AI generator
    return ask_gemini(problem, messages, language)