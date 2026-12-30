from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


MODEL_NAME = "google/mt5-small"

tokenizer = None
model = None

def load_model():
    """Load the model and tokenizer with error handling"""
    global tokenizer, model
    if tokenizer is None or model is None:
        try:
            print(f"Loading model {MODEL_NAME}...")
            tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
            model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
            
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            model = model.to(device)
            model.eval()
            
            if tokenizer.pad_token is None:
                tokenizer.pad_token = tokenizer.eos_token
            
            print(f"Model loaded successfully on {device}")
        except Exception as e:
            raise RuntimeError(f"Failed to load model: {str(e)}")

# Load model on startup
try:
    load_model()
except Exception as e:
    print(f"Warning: Model loading failed: {e}")
    print("Model will be loaded on first request")

class TextRequest(BaseModel):
    text: str
    language: str

@app.get("/")
def read_root():
    """Health check endpoint"""
    return {"message": "Text Summarization API is running", "model": MODEL_NAME}

@app.post("/summarize")
async def summarize(request: TextRequest):
    
    if not request.text or not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    if not request.language or not request.language.strip():
        raise HTTPException(status_code=400, detail="Language cannot be empty")
    
    
    try:
        if tokenizer is None or model is None:
            load_model()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model not available: {str(e)}")
    
    try:
        prompt = f"summarize: {request.text.strip()}"
        
        inputs = tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True,
        )
        
        device = next(model.parameters()).device
        inputs = {k: v.to(device) for k, v in inputs.items()}
        
        decoder_start_token_id = tokenizer.pad_token_id
        
        # Generate summary
        with torch.no_grad(): 
            summary_ids = model.generate(
                inputs["input_ids"],
                attention_mask=inputs.get("attention_mask"),
                max_length=250,
                min_length=80,
                num_beams=5,
                early_stopping=False,
                pad_token_id=tokenizer.pad_token_id,
                decoder_start_token_id=decoder_start_token_id,
                no_repeat_ngram_size=2,  
            )
        
        summary_text = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        
        summary_text = re.sub(r'<extra_id_\d+>', '', summary_text)
        
        metadata_markers = [
            r'\s+Read more\.\.\.',
            r'\s+Continue reading',
            r'\s+→',
            r'\s+Archives\s*[-:]',
            r'\s+\w+\.com\s*$',
        ]
        
        min_split_pos = len(summary_text)
        for marker in metadata_markers:
            match = re.search(marker, summary_text, flags=re.IGNORECASE)
            if match:
                min_split_pos = min(min_split_pos, match.start())
        
        if min_split_pos < len(summary_text):
            summary_text = summary_text[:min_split_pos]
        
        summary_text = re.sub(r'http[s]?://\S+', '', summary_text)
        summary_text = re.sub(r'www\.\S+', '', summary_text)
        
        summary_text = re.sub(r'\s+\w+\.com\s*', ' ', summary_text, flags=re.IGNORECASE)
        
        summary_text = re.sub(r'→+', '', summary_text)
        summary_text = re.sub(r'\.\.\.+', '...', summary_text)  
        
        summary_text = ' '.join(summary_text.split())
        
        summary_text = summary_text.strip().rstrip('→').strip()
        summary_text = re.sub(r'[\.]{2,}$', '.', summary_text)  
        
        if not summary_text or not summary_text.strip():
            raise HTTPException(status_code=500, detail="Generated summary is empty")
        
        return {"summary": summary_text.strip()}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")
