from documents import documents as docs
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
from difflib import get_close_matches

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector_store = Chroma(
    collection_name="sample",
    embedding_function=embeddings,
    persist_directory="my_chroma_db"
)

# Add documents only once
if vector_store._collection.count() == 0:
    vector_store.add_documents(docs)


# Fetch unique metadata values from vector database
def get_metadata_values():
    """
    Dynamically fetch all unique metadata values from the vector store.
    Returns a dictionary with metadata keys and their unique values.
    """
    all_docs = vector_store.get()
    metadata_map = {}
    
    if all_docs and 'metadatas' in all_docs:
        for metadata in all_docs['metadatas']:
            for key, value in metadata.items():
                if key not in metadata_map:
                    metadata_map[key] = set()
                metadata_map[key].add(value)
    
    # Convert sets to lists for easier processing
    return {key: list(values) for key, values in metadata_map.items()}


# Fuzzy match function
def fuzzy_match_metadata(query_term, valid_values, cutoff=0.6):
    """
    Find the closest match for a query term from a list of valid values.
    
    Args:
        query_term: The term to match (potentially misspelled)
        valid_values: List of correct values from database
        cutoff: Similarity threshold (0.0 to 1.0)
    
    Returns:
        Best matching value or None
    """
    matches = get_close_matches(query_term.lower(), 
                                [v.lower() for v in valid_values], 
                                n=1, 
                                cutoff=cutoff)
    
    if matches:
        # Return the original cased version
        for value in valid_values:
            if value.lower() == matches[0]:
                return value
    return None
 

# Enhanced filter extraction with fuzzy matching
def extract_filters(query):
    """
    Extract filters from query using fuzzy matching against actual database values.
    """
    query_lower = query.lower()
    filters = {}
    
    # Get actual metadata values from database
    metadata_values = get_metadata_values()
    
    # Extract potential team mentions
    if 'team' in metadata_values:
        # Check for common team abbreviations and full names
        team_keywords = [
            'csk', 'chennai', 'super kings',
            'rcb', 'royal challengers', 'bangalore',
            'mi', 'mumbai', 'indians',
            'kkr', 'kolkata', 'knight riders',
            'rr', 'rajasthan', 'royals'
        ]
        
        for keyword in team_keywords:
            if keyword in query_lower:
                # Try to fuzzy match the keyword to actual team names
                matched_team = fuzzy_match_metadata(keyword, metadata_values['team'], cutoff=0.5)
                if matched_team:
                    filters['team'] = matched_team
                    break
        
        # If no keyword match, try fuzzy matching entire query words against team names
        if 'team' not in filters:
            words = query_lower.split()
            for word in words:
                if len(word) > 3:  # Avoid matching short words
                    matched_team = fuzzy_match_metadata(word, metadata_values['team'], cutoff=0.6)
                    if matched_team:
                        filters['team'] = matched_team
                        break
    
    # Extract role mentions with fuzzy matching
    if 'role' in metadata_values:
        role_keywords = {
            'captain': ['captain', 'skipper', 'leader'],
            'batsman': ['batsman', 'batter', 'batting'],
            'bowler': ['bowler', 'bowling'],
            'all-rounder': ['all-rounder', 'allrounder', 'all rounder']
        }
        
        for role, keywords in role_keywords.items():
            for keyword in keywords:
                if keyword in query_lower:
                    # Fuzzy match to actual role values
                    matched_role = fuzzy_match_metadata(keyword, metadata_values['role'], cutoff=0.6)
                    if matched_role:
                        filters['role'] = matched_role
                        break
            if 'role' in filters:
                break
    
    return filters


# LLM setup
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    groq_api_key=GROQ_API_KEY
)

prompt_template = ChatPromptTemplate.from_messages([
    ("system",
     """You are an expert IPL cricket analyst.
     Answer ONLY from the provided context.
     If the answer is not present in the context, clearly say:
     'The answer to this question is not available in the documents I have.'
     Do not guess or add external knowledge.
     """),
    ("user", """Context:
{context}

Question: {question}

Answer:""")
])

chain = prompt_template | llm


# FastAPI callable function
def run_ipl_query(query: str):
    filters = extract_filters(query)
    query_embedding = embeddings.embed_query(query)
    
    if filters:
        if len(filters) > 1:
            where_filter = {"$and": [{key: value} for key, value in filters.items()]}
        else:
            where_filter = filters
        
        results_with_score = vector_store.similarity_search_by_vector_with_relevance_scores(
            embedding=query_embedding,
            k=3,
            filter=where_filter
        )
    else:
        results_with_score = vector_store.similarity_search_by_vector_with_relevance_scores(
            embedding=query_embedding,
            k=3
        )
    
    # Minimum relevance threshold
    MIN_SCORE = 0.75
    
    # Filter weak results
    filtered_results = [
        doc for doc, score in results_with_score if score >= MIN_SCORE
    ]
    
    if not filtered_results:
        return "The answer to this question is not available."
    
    results = filtered_results
    
    print(f"Query: {query}")
    print(f"Applied Filters: {filters}")
    print(f"\nNumber of results retrieved: {len(results)}")
    print("\n" + "="*80)
    
    for idx, doc in enumerate(results, 1):
        print(f"\n--- Result {idx} ---")
        print(f"Content: {doc.page_content}")
        print(f"Metadata: {doc.metadata}")
        print("\n" + "="*80)
    
    context_parts = []
    for i, doc in enumerate(results, 1):
        context_parts.append(
            f"""
Document {i}:
Team: {doc.metadata.get('team')}
Role: {doc.metadata.get('role')}
Information: {doc.page_content}
"""
        )
    
    full_context = "\n".join(context_parts)
    print("ASSEMBLED CONTEXT:")
    print(full_context)
    
    response = chain.invoke({"context": full_context, "question": query})
    
    return response.content
