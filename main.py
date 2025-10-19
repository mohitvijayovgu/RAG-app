from fastapi import FastAPI, File, UploadFile, HTTPException
from pydantic_model import QueryInput, QueryResponse, DocumentInfo , DeleteFileRequest
from langchain_utils import get_rag_chain
from db_utils import insert_application_logs, get_chat_history, insert_document_record, get_all_documents, delete_document_record
from qdrant import index_document_to_qdrant, delete_document_from_qdrant
import os
import uuid
import shutil
import logging

# setup logging
logging.basicConfig(
    filename='app.log',
    level=logging.INFO
)

# initialize FastAPI app
app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Welcome to RAG API",
        "docs": "/docs",
        "endpoints": {
            "chat": "POST /chat",
            "upload": "POST /upload-doc",
            "list": "GET /list-doc",
            "delete": "DELETE /delete-doc"
        }
    }

from fastapi import FastAPI, File, UploadFile, HTTPException
from pydantic_model import QueryInput, QueryResponse, DocumentInfo , DeleteFileRequest
from langchain_utils import get_rag_chain
from db_utils import insert_application_logs, get_chat_history, insert_document_record, get_all_documents, delete_document_record
from qdrant import index_document_to_qdrant, delete_document_from_qdrant
import os
import uuid
import shutil
import logging

# setup logging
logging.basicConfig(
    filename='app.log',
    level=logging.INFO
)

# initialize FastAPI app
app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Welcome to RAG API",
        "docs": "/docs",
        "endpoints": {
            "chat": "POST /chat",
            "upload": "POST /upload-doc",
            "list": "GET /list-doc",
            "delete": "DELETE /delete-doc"
        }
    }

@app.post("/chat", response_model=QueryResponse)
def chat(query_input: QueryInput):
    session_id = query_input.session_id or str(uuid.uuid4())
    logging.info(f"Session ID:{session_id}, User Query : {query_input.query}, Model : {query_input.model.value}")

    try:
        chat_history = get_chat_history(session_id)
        rag_chain = get_rag_chain(query_input.model.value)
        
        response = rag_chain({  # Direct function call, not using invoke
            "input": query_input.query,
            "chat_history": chat_history
        })
        
        answer = response["answer"]
        insert_application_logs(session_id, query_input.query, answer, query_input.model.value)
        logging.info(f"Session ID:{session_id}, Answer : {answer}")
        
        return QueryResponse(
            session_id=session_id,
            answer=answer,
            model=query_input.model
        )
    
    except Exception as e:
        logging.error(f"Error in chat endpoint: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat request: {str(e)}"
        )


# Endpoint to upload a file
@app.post("/upload-doc")
def upload_and_index_document(file: UploadFile=File(...)):
    allowed_extensions = {".html", ".pdf", ".docx"}
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension not in allowed_extensions:
        raise HTTPException(status_code=400, detail="Unsupported file type. Only .html, .pdf, and .docx are allowed.")
    
    temp_file_path= f"temp_{file.filename}"
    logging.info(f"Starting upload for file: {file.filename}")

    try:
        with open(temp_file_path,"wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        logging.info(f"File saved to: {temp_file_path}")
        
        file_id=insert_document_record(file.filename)
        logging.info(f"Document record created with file_id: {file_id}")
        
        success=index_document_to_qdrant(temp_file_path, file_id)

        if success:
            logging.info(f"Successfully indexed document: {file.filename}")
            return {"message":f"File {file.filename} uploaded and indexed successfully.", "file_id": file_id}
        else:
            logging.error(f"Failed to index document: {file.filename}")
            delete_document_record(file_id)
            raise HTTPException(status_code=500, detail="Failed to index the document.")
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Unexpected error during upload: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Upload error: {str(e)}")
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
            logging.info(f"Cleaned up temp file: {temp_file_path}")

# Endpoint to list all uploaded documents
@app.get("/list-doc", response_model=list[DocumentInfo])
def list_documents():
    documents = get_all_documents()
    return documents

# Endpoint to delete a document
@app.delete("/delete-doc")
def delete_document(request: DeleteFileRequest):
    qdrant_delete_success=delete_document_from_qdrant(request.file_id)

    if qdrant_delete_success:
        db_delete_success=delete_document_record(request.file_id)
        if db_delete_success:
            return {"message": f"File with ID {request.file_id} deleted successfully."}
        else:
            return {"error": f"File with ID {request.file_id} deleted from Qdrant but failed to delete from database."}
    else:
        return {"error": f"Failed to delete file with ID {request.file_id} from Qdrant."}
    


# Endpoint to upload a file
@app.post("/upload-doc")
def upload_and_index_document(file: UploadFile=File(...)):
    allowed_extensions = {".html", ".pdf", ".docx"}
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension not in allowed_extensions:
        raise HTTPException(status_code=400, detail="Unsupported file type. Only .html, .pdf, and .docx are allowed.")
    
    temp_file_path= f"temp_{file.filename}"
    logging.info(f"Starting upload for file: {file.filename}")

    try:
        with open(temp_file_path,"wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        logging.info(f"File saved to: {temp_file_path}")
        
        file_id=insert_document_record(file.filename)
        logging.info(f"Document record created with file_id: {file_id}")
        
        success=index_document_to_qdrant(temp_file_path, file_id)

        if success:
            logging.info(f"Successfully indexed document: {file.filename}")
            return {"message":f"File {file.filename} uploaded and indexed successfully.", "file_id": file_id}
        else:
            logging.error(f"Failed to index document: {file.filename}")
            delete_document_record(file_id)
            raise HTTPException(status_code=500, detail="Failed to index the document.")
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Unexpected error during upload: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Upload error: {str(e)}")
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
            logging.info(f"Cleaned up temp file: {temp_file_path}")

# Endpoint to list all uploaded documents
@app.get("/list-doc", response_model=list[DocumentInfo])
def list_documents():
    documents = get_all_documents()
    return documents

# Endpoint to delete a document
@app.delete("/delete-doc")
def delete_document(request: DeleteFileRequest):
    qdrant_delete_success=delete_document_from_qdrant(request.file_id)

    if qdrant_delete_success:
        db_delete_success=delete_document_record(request.file_id)
        if db_delete_success:
            return {"message": f"File with ID {request.file_id} deleted successfully."}
        else:
            return {"error": f"File with ID {request.file_id} deleted from Qdrant but failed to delete from database."}
    else:
        return {"error": f"Failed to delete file with ID {request.file_id} from Qdrant."}
    