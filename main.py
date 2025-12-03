from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uuid
from doc_generator import generate_doc
from llm_engine import generate_text

app = FastAPI()

class DraftInput(BaseModel):
    prompt: str

@app.post("/draft-document")
async def draft_document(data: DraftInput):
    try:
        # Step 1 → Generate content using LLM
        content = generate_text(data.prompt)

        # Step 2 → Generate DOCX file
        file_path = generate_doc(content)

        return FileResponse(
            path=file_path,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            filename=file_path
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
