from app.pinecone_client import get_or_create_index


if __name__ == "__main__":
    index = get_or_create_index()

    print("Pinecone connection successful")
    print("Index:", index)