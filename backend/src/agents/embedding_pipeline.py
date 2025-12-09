import os
import asyncio
import uuid
from typing import List
# from qdrant_client import QdrantClient, models
# from openai import OpenAI
# from dotenv import load_dotenv

# from ..services.rag_service import parse_markdown_content, embed_text

# load_dotenv()

# QDRANT_URL = os.getenv("QDRANT_URL")
# QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
# openai_client = OpenAI(api_key=OPENAI_API_KEY)

COLLECTION_NAME = "book_content"
DOCS_PATH = os.path.join(os.getcwd(), "textbook", "docs") # Assuming docs are in textbook/docs

async def upsert_vectors_to_qdrant(points: List[dict]):
    """
    Placeholder: Upserts a list of points (vectors + payload) to Qdrant.
    """
    # try:
    #     operation_info = await asyncio.to_thread(
    #         qdrant_client.upsert,
    #         collection_name=COLLECTION_NAME,
    #         wait=True,
    #         points=points
    #     )
    #     print(f"Qdrant upsert operation: {operation_info}")
    #     return operation_info
    # except Exception as e:
    #     print(f"Error upserting to Qdrant: {e}")
    #     return None
    print(f"Mock upserting {len(points)} points to Qdrant.")
    return {"status": "mock_success"}


def process_markdown_file(file_path: str):
    """
    Reads a markdown file, parses its content, embeds chunks, and prepares points for Qdrant.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # chunks = await parse_markdown_content(content) # Use the service function
    chunks = [chunk.strip() for chunk in content.split("\n\n") if chunk.strip()] # Mock parsing

    points = []
    for chunk in chunks:
        if chunk:
            # embedding = await embed_text(chunk) # Use the service function
            embedding = [float(i) for i in range(1536)] # Mock embedding
            points.append(
                models.PointStruct(
                    id=str(uuid.uuid4()), # Generate unique ID for each chunk
                    vector=embedding,
                    payload={"content": chunk, "source": os.path.basename(file_path)}
                )
            )
    return points

def run_embedding_pipeline():
    """
    Main function to run the embedding pipeline for all markdown files in the docs directory.
    """
    all_points = []
    # Walk through the docs directory to find all markdown files
    for root, _, files in os.walk(DOCS_PATH):
        for file in files:
            if file.endswith((".md", ".mdx")):
                file_path = os.path.join(root, file)
                print(f"Processing {file_path}...")
                points = process_markdown_file(file_path)
                all_points.extend(points)
    
    if all_points:
        upsert_vectors_to_qdrant(all_points)
        print(f"Successfully processed and prepared {len(all_points)} content chunks for Qdrant.")
    else:
        print("No markdown files found to process.")

if __name__ == "__main__":
    asyncio.run(run_embedding_pipeline())
