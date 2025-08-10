from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
    )
text = "Dhaka is the capital city of Bangladesh."

vector = embedding.embed_query(text)
print(str(vector))