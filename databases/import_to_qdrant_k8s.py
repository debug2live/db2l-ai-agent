import re
import uuid
import sys
import ollama
from typing import List, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.http import models

# --- CONFIGURATION ---
QDRANT_HOST = "http://localhost:6333"  # Port-forwarded address
QDRANT_API_KEY = None                  # Set if your K8s setup requires auth
COLLECTION_NAME = "expert_knowledge_base"
EMBEDDING_MODEL = "nomic-embed-text"
VECTOR_SIZE = 768                      # Dimension for nomic-embed-text
SOURCE_FILE = "profiles.md"

def connect_to_qdrant() -> QdrantClient:
    """Establishes connection to the Qdrant instance."""
    try:
        client = QdrantClient(url=QDRANT_HOST, api_key=QDRANT_API_KEY)
        # Simple health check
        client.get_collections()
        print(f"✅ [SUCCESS] Connected to Qdrant at {QDRANT_HOST}")
        return client
    except Exception as e:
        print(f"❌ [ERROR] Could not connect to Qdrant. Ensure 'kubectl port-forward' is running.")
        print(f"Details: {str(e)}")
        sys.exit(1)

def parse_markdown_file(file_path: str) -> List[Dict[str, Any]]:
    """Parses the Markdown file to extract structured user profiles."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"❌ [ERROR] File {file_path} not found.")
        sys.exit(1)

    # Split content by the separator defined in the MD file
    raw_segments = content.split('---')
    parsed_profiles = []

    print(f"📖 [INFO] Parsing file: {file_path}...")

    for segment in raw_segments:
        if "PROFILE_START" not in segment:
            continue
        
        # Extract Metadata using Regex
        id_match = re.search(r'\*\*ID\*\*: (.*)', segment)
        name_match = re.search(r'\*\*Name\*\*: (.*)', segment)
        skills_match = re.search(r'\*\*Skills\*\*: (.*)', segment)
        
        # Extract Content (CV Details) for embedding
        cv_start_idx = segment.find("## CV Details")
        cv_content = segment[cv_start_idx:].strip() if cv_start_idx != -1 else ""

        if id_match and name_match:
            # Clean and format data
            user_id = id_match.group(1).strip()
            full_name = name_match.group(1).strip()
            skills_str = skills_match.group(1).strip() if skills_match else ""
            
            # Convert comma-separated string to List for better filtering
            skills_list = [s.strip() for s in skills_str.split(',') if s.strip()]

            profile_data = {
                "id": user_id,
                "payload": {
                    "full_name": full_name,
                    "skills": skills_list,         # Array for filtering
                    "skills_display": skills_str,  # String for display
                    "technical_context": cv_content
                },
                "text_to_embed": cv_content
            }
            parsed_profiles.append(profile_data)

    print(f"🔍 [INFO] Found {len(parsed_profiles)} valid profiles.")
    return parsed_profiles

def main():
    # 1. Initialize Connection
    client = connect_to_qdrant()

    # 2. Setup Collection (Reset schema)
    print(f"⚙️  [INFO] Recreating collection '{COLLECTION_NAME}'...")
    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=models.VectorParams(
            size=VECTOR_SIZE,
            distance=models.Distance.COSINE
        )
    )

    # 3. Process Data
    profiles = parse_markdown_file(SOURCE_FILE)
    if not profiles:
        print("⚠️ [WARNING] No profiles to import. Exiting.")
        return

    # 4. Generate Embeddings & Prepare Points
    points = []
    print(f"🚀 [INFO] Generating embeddings using local model: {EMBEDDING_MODEL}...")

    for profile in profiles:
        try:
            # Call Ollama locally on Mac M4
            response = ollama.embeddings(
                model=EMBEDDING_MODEL, 
                prompt=profile["text_to_embed"]
            )
            vector = response["embedding"]

            # Generate Deterministic UUID based on User ID
            # This ensures re-running the script updates the record instead of duplicating it
            point_uuid = str(uuid.uuid5(uuid.NAMESPACE_DNS, profile["id"]))

            # Create Point Structure
            points.append(models.PointStruct(
                id=point_uuid,
                vector=vector,
                payload=profile["payload"]
            ))
            print(f"   -> Processed: {profile['payload']['full_name']}")

        except Exception as e:
            print(f"❌ [ERROR] Failed to process user {profile['id']}: {e}")

    # 5. Upload to K8s Qdrant
    if points:
        print(f"📤 [INFO] Uploading {len(points)} vectors to Qdrant (K8s)...")
        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points
        )
        print("✅ [SUCCESS] Import completed successfully!")
    else:
        print("⚠️ [WARNING] No points were generated.")

if __name__ == "__main__":
    main()