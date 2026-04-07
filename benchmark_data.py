DOCUMENTS = [
    "Ronaldo scored an incredible goal last night.",
    "Messi won the World Cup with Argentina.",
    "Real Madrid won the Champions League final.",
    "Liverpool defeated Manchester City in the premier league.",
    "Nadal won his 14th tennis grand slam.",
    "Python is a great programming language for beginners.",
    "Machine learning is used in stock price prediction.",
    "TensorFlow and PyTorch are popular deep learning frameworks.",
    "Artificial intelligence is revolutionizing software development.",
    "Cloud computing provides scalable infrastructure.",
    "The stock market crashed badly this week.",
    "Interest rates are rising due to inflation.",
    "Bitcoin reached a new all-time high.",
    "The Federal Reserve raised interest rates.",
    "Real estate prices continue to rise in major cities.",
    "Regular exercise improves cardiovascular health.",
    "COVID-19 vaccines have saved millions of lives.",
    "Mental health awareness is becoming increasingly important.",
    "Healthy diet and sleep patterns prevent chronic diseases.",
    "Meditation reduces stress and anxiety.",
]

QUERY_TESTS = [
    {
        "query": "football player scored a goal",
        "expected_category": "sports",
        "description": "Sports-related query"
    },
    {
        "query": "machine learning and artificial intelligence",
        "expected_category": "technology",
        "description": "Tech-related query"
    },
    {
        "query": "money and market crash",
        "expected_category": "finance",
        "description": "Finance-related query"
    },
    {
        "query": "exercise and health",
        "expected_category": "health",
        "description": "Health-related query"
    },
    {
        "query": "programming languages and software",
        "expected_category": "technology",
        "description": "Programming query"
    },
]

def get_metadata_for_doc(doc_index):
    categories = ["sports"] * 5 + ["technology"] * 5 + ["finance"] * 5 + ["health"] * 5
    return {"category": categories[doc_index]}
