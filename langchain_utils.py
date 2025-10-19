from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.documents import Document
from langchain_core.runnables import RunnablePassthrough
from typing import List, Dict, Any
import os
from qdrant import get_vectorstore

def get_retriever():
    """Get the vectorstore retriever"""
    vectorstore = get_vectorstore()
    return vectorstore.as_retriever(search_kwargs={"k": 2})

def format_docs(docs: List[Document]) -> str:
    """Format documents into a string"""
    return "\n\n".join(doc.page_content for doc in docs)

def get_rag_chain(model: str = "gpt-4o-mini"):
    """Create a RAG chain with chat history support"""
    llm = ChatOpenAI(model=model, temperature=0.7)
    retriever = get_retriever()
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful AI assistant. Use the following context to answer questions. 
        If you don't know the answer, say 'I don't have enough information to answer that.'
        
        Context: {context}"""),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}")
    ])
    
    def get_context(input_dict: Dict[str, Any]) -> str:
        docs = retriever.get_relevant_documents(input_dict["input"])
        return format_docs(docs)
    
    chain = (
        RunnablePassthrough.assign(
            context=get_context
        )
        | prompt 
        | llm 
        | StrOutputParser()
    )
    
    def format_chat_history(chat_history: List[tuple]) -> List[tuple]:
        formatted = []
        for message in chat_history:
            formatted.extend([
                ("human", message[0]),
                ("assistant", message[1])
            ])
        return formatted
    
    def process_with_chat_history(input_dict: Dict[str, Any]) -> Dict[str, str]:
        chat_history = input_dict.get("chat_history", [])
        formatted_history = format_chat_history(chat_history)
        
        result = chain.invoke({
            "input": input_dict["input"],
            "chat_history": formatted_history
        })
        
        return {"answer": str(result)}
    
    return process_with_chat_history