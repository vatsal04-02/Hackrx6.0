import pinecone
import openai
from typing import List, Dict, Any
import logging
from app.config import settings

logger = logging.getLogger(__name__)

class VectorStore:
    def __init__(self):
        self.pinecone_api_key = settings.PINECONE_API_KEY
        self.pinecone_environment = settings.PINECONE_ENVIRONMENT
        self.index_name = settings.PINECONE_INDEX_NAME
        self.embedding_model = settings.EMBEDDING_MODEL
        
        # Initialize Pinecone
        if self.pinecone_api_key and self.pinecone_environment:
            pinecone.init(api_key=self.pinecone_api_key, environment=self.pinecone_environment)
            self.index = self._get_or_create_index()
        else:
            logger.warning("Pinecone credentials not configured. Using in-memory storage.")
            self.index = None
    
    def _get_or_create_index(self):
        """Get existing index or create new one"""
        try:
            if self.index_name not in pinecone.list_indexes():
                pinecone.create_index(
                    name=self.index_name,
                    dimension=1536,  # OpenAI ada-002 embedding dimension
                    metric="cosine"
                )
                logger.info(f"Created new Pinecone index: {self.index_name}")
            
            return pinecone.Index(self.index_name)
        except Exception as e:
            logger.error(f"Error initializing Pinecone index: {str(e)}")
            return None
    
    async def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Create embeddings for text chunks"""
        try:
            if not settings.OPENAI_API_KEY:
                raise Exception("OpenAI API key not configured")
            
            openai.api_key = settings.OPENAI_API_KEY
            
            embeddings = []
            for text in texts:
                response = openai.Embedding.create(
                    input=text,
                    model=self.embedding_model
                )
                embeddings.append(response['data'][0]['embedding'])
            
            return embeddings
        except Exception as e:
            logger.error(f"Error creating embeddings: {str(e)}")
            raise Exception(f"Failed to create embeddings: {str(e)}")
    
    async def store_documents(self, texts: List[str], metadata: List[Dict[str, Any]] = None) -> bool:
        """Store document chunks in vector database"""
        try:
            if not self.index:
                logger.warning("Vector store not available. Skipping storage.")
                return False
            
            # Create embeddings
            embeddings = await self.create_embeddings(texts)
            
            # Prepare vectors for storage
            vectors = []
            for i, (text, embedding) in enumerate(zip(texts, embeddings)):
                vector_data = {
                    'id': f"chunk_{i}_{hash(text) % 1000000}",
                    'values': embedding,
                    'metadata': {
                        'text': text,
                        'chunk_index': i,
                        **(metadata[i] if metadata and i < len(metadata) else {})
                    }
                }
                vectors.append(vector_data)
            
            # Store in batches
            batch_size = 100
            for i in range(0, len(vectors), batch_size):
                batch = vectors[i:i + batch_size]
                self.index.upsert(vectors=batch)
            
            logger.info(f"Stored {len(vectors)} document chunks in vector database")
            return True
            
        except Exception as e:
            logger.error(f"Error storing documents: {str(e)}")
            return False
    
    async def search_similar(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        try:
            if not self.index:
                logger.warning("Vector store not available. Returning empty results.")
                return []
            
            # Create query embedding
            query_embedding = await self.create_embeddings([query])
            
            # Search in vector database
            results = self.index.query(
                vector=query_embedding[0],
                top_k=top_k,
                include_metadata=True
            )
            
            # Format results
            formatted_results = []
            for match in results.matches:
                formatted_results.append({
                    'text': match.metadata.get('text', ''),
                    'score': match.score,
                    'metadata': match.metadata
                })
            
            return formatted_results
            
        except Exception as e:
            logger.error(f"Error searching similar documents: {str(e)}")
            return []
    
    async def clear_index(self) -> bool:
        """Clear all documents from the index"""
        try:
            if self.index:
                self.index.delete(delete_all=True)
                logger.info("Cleared vector database index")
                return True
            return False
        except Exception as e:
            logger.error(f"Error clearing index: {str(e)}")
            return False 