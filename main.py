import spacy 
from fastapi import FastAPI , File , UploadFile 
import fitz 

app = FastAPI()

#loading spacy model 

model = spacy.load("en_core_web_sm")

def extract_text_from_pdf(file_bytes):
    doc = fitz.open("pdf",file_bytes)
    full_text = ""
    for page in doc :
        full_text += page.get_text()
    return full_text

@app.post("/analyze_cotract")
async def analyze_contract(file:UploadFile = File(...)):
    content = await file.read()
    text = extract_text_from_pdf(content)
    
    doc = model(text)
    
    result=[]
    for sent in doc.sents:
        entities = [(ent.text , ent.label_) for ent in sent.ent]
        if entities:
            result.append({
                "text":sent.text.strip(),
                "entities":entities
            })
    return {"clauses":result}