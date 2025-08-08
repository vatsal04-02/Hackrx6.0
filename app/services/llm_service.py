import openai
from typing import List, Dict, Any
import logging
from app.config import settings

logger = logging.getLogger(__name__)

class LLMService:
    def __init__(self):
        self.model = settings.LLM_MODEL
        self.max_tokens = settings.MAX_TOKENS
        self.temperature = settings.TEMPERATURE
        
        if not settings.OPENAI_API_KEY:
            logger.warning("OpenAI API key not configured")
        else:
            openai.api_key = settings.OPENAI_API_KEY
    
    def _create_system_prompt(self) -> str:
        """Create system prompt for the LLM"""
        return """You are an expert insurance policy analyst. Your task is to answer questions about insurance policy documents based on the provided context.

Guidelines:
1. Only answer based on the information provided in the context
2. If the information is not available in the context, say "The information is not available in the provided document"
3. Be precise and accurate in your answers
4. Use the exact terminology from the policy document
5. Provide specific details like numbers, dates, and conditions when available
6. Keep answers concise but comprehensive
7. If a question has multiple parts, address each part clearly

Context will be provided with relevant sections from the insurance policy document."""
    
    def _create_user_prompt(self, question: str, context: List[str]) -> str:
        """Create user prompt with question and context"""
        context_text = "\n\n".join([f"Context {i+1}: {text}" for i, text in enumerate(context)])
        
        return f"""Based on the following context from an insurance policy document, please answer the question:

{context_text}

Question: {question}

Please provide a clear, accurate answer based only on the information in the context above."""
    
    async def generate_answer(self, question: str, context: List[str]) -> str:
        """Generate answer using GPT-4"""
        try:
            if not settings.OPENAI_API_KEY:
                raise Exception("OpenAI API key not configured")
            
            system_prompt = self._create_system_prompt()
            user_prompt = self._create_user_prompt(question, context)
            
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )
            
            answer = response.choices[0].message.content.strip()
            logger.info(f"Generated answer for question: {question[:50]}...")
            
            return answer
            
        except Exception as e:
            logger.error(f"Error generating answer: {str(e)}")
            return f"Error generating answer: {str(e)}"
    
    async def generate_answers_batch(self, questions: List[str], context: List[str]) -> List[str]:
        """Generate answers for multiple questions"""
        try:
            answers = []
            for question in questions:
                answer = await self.generate_answer(question, context)
                answers.append(answer)
            
            return answers
            
        except Exception as e:
            logger.error(f"Error generating batch answers: {str(e)}")
            return [f"Error generating answer: {str(e)}"] * len(questions)
    
    def _extract_relevant_context(self, question: str, all_context: List[Dict[str, Any]], top_k: int = 3) -> List[str]:
        """Extract most relevant context for a question"""
        # Simple keyword matching for now - can be enhanced with semantic search
        question_lower = question.lower()
        relevant_contexts = []
        
        for context_item in all_context:
            text = context_item.get('text', '').lower()
            score = context_item.get('score', 0)
            
            # Check for keyword matches
            keywords = question_lower.split()
            matches = sum(1 for keyword in keywords if keyword in text)
            
            if matches > 0 or score > 0.7:
                relevant_contexts.append(context_item.get('text', ''))
        
        # Return top-k most relevant contexts
        return relevant_contexts[:top_k]
    
    async def answer_with_rag(self, question: str, vector_store, top_k: int = 3) -> str:
        """Answer question using RAG approach"""
        try:
            # Search for relevant context
            similar_docs = await vector_store.search_similar(question, top_k=top_k)
            
            if not similar_docs:
                return "The information is not available in the provided document."
            
            # Extract relevant context
            context_texts = [doc['text'] for doc in similar_docs]
            
            # Generate answer
            answer = await self.generate_answer(question, context_texts)
            
            return answer
            
        except Exception as e:
            logger.error(f"Error in RAG answer generation: {str(e)}")
            return f"Error generating answer: {str(e)}" 