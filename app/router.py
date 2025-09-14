from semantic_router import Route
from semantic_router.encoders import HuggingFaceEncoder

encoder = HuggingFaceEncoder(
    name="sentence-transformers/all-MiniLM-L6-v2"
)

faq = Route(
    name='faq',
    utterances=[
        "What is the return policy of the products?",
        "Do I get discount with the HDFC credit card?",
        "How can I track my order?",
        "What payment methods are accepted?",
        "How long does it take to process a refund?",
    ]
)

sql = Route(
    name='sql',
    utterances=[
        "I want to buy nike shoes that have 50% discount.",
        "Are there any shoes under Rs. 3000?",
        "Do you have formal shoes in size 9?",
        "Are there any Puma shoes on sale?",
        "What is the price of puma running shoes?",
    ]
)

# Try different approaches to create router
try:
    from semantic_router import RouteLayer

    router = RouteLayer(routes=[faq, sql], encoder=encoder)
except ImportError:
    try:
        from semantic_router import Router

        router = Router(routes=[faq, sql], encoder=encoder)
    except ImportError:
        # Fallback: Create a simple router function
        import numpy as np
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

        # Pre-compute embeddings for all utterances
        faq_embeddings = model.encode(faq.utterances)
        sql_embeddings = model.encode(sql.utterances)


        class SimpleRouter:
            def __init__(self, routes):
                self.routes = routes

            def __call__(self, query):
                query_embedding = model.encode([query])

                # Calculate similarities
                faq_similarities = np.dot(query_embedding, faq_embeddings.T).flatten()
                sql_similarities = np.dot(query_embedding, sql_embeddings.T).flatten()

                max_faq_sim = np.max(faq_similarities)
                max_sql_sim = np.max(sql_similarities)

                if max_faq_sim > max_sql_sim:
                    return type('Route', (), {'name': 'faq'})()
                else:
                    return type('Route', (), {'name': 'sql'})()


        router = SimpleRouter([faq, sql])

if __name__ == "__main__":
    print(router("What is your policy on defective product?").name)
    print(router("Pink Puma shoes in price range 5000 to 1000").name)

if __name__ == "__main__":
    print(router("What is your policy on defective product?").name)
    print(router("Pink Puma shoes in price range 5000 to 1000").name)