from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from app.models.schemas import AkanTTSRequest, EweTTSRequest, TTSResponse
from ghana_nlp import GhanaNLP
import os
from pathlib import Path
from datetime import datetime

router = APIRouter()

# Initialize GhanaNLP with API key from environment variable
GHANA_NLP_API_KEY = os.getenv("GHANA_NLP_API_KEY", "7f3d89d4adee4c9995bf0bee84b5a6b6")
nlp = GhanaNLP(GHANA_NLP_API_KEY)

# Directory to save audio files
BASE_DIR = Path(__file__).parent.parent.parent
AUDIO_DIR = BASE_DIR / "static" / "audio"

# Create audio directory if it doesn't exist
AUDIO_DIR.mkdir(parents=True, exist_ok=True)


def save_audio_bytes(audio_bytes: bytes, filename_prefix: str = "tts") -> str | None:
    """
    Save audio bytes to file.
    
    Args:
        audio_bytes: Audio data as bytes
        filename_prefix: Prefix for the filename
    
    Returns:
        Filename of saved audio file, or None if failed
    """
    try:
        if not audio_bytes or len(audio_bytes) == 0:
            return None
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{filename_prefix}_{timestamp}.wav"
        filepath = AUDIO_DIR / filename
        
        with open(filepath, "wb") as f:
            f.write(audio_bytes)
        
        return filename
    
    except Exception as e:
        print(f"Error saving audio: {e}")
        return None


@router.post("/text-to-speech/akan", response_model=TTSResponse)
async def akan_text_to_speech(request: AkanTTSRequest):
    """
    Convert text to speech using GhanaNLP for Akan (Twi) language.
    
    Uses lang="tw" for Akan/Twi language synthesis.
    """
    try:
        # Call GhanaNLP TTS for Akan (Twi)
        audio_bytes = nlp.tts(request.text, lang="tw")
        
        if not audio_bytes:
            raise HTTPException(
                status_code=500,
                detail="GhanaNLP returned empty audio data"
            )
        
        # Save the audio file
        filename = save_audio_bytes(audio_bytes, "akan_tts")
        
        if filename:
            audio_url = f"/static/audio/{filename}"
            return TTSResponse(
                text=request.text,
                audio_url=audio_url,
                success=True,
                message="Akan audio generated successfully"
            )
        else:
            return TTSResponse(
                text=request.text,
                audio_url=None,
                success=False,
                message="Failed to save audio file"
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Akan TTS error: {str(e)}"
        )


@router.post("/text-to-speech/ewe", response_model=TTSResponse)
async def ewe_text_to_speech(request: EweTTSRequest):
    """
    Convert text to speech using GhanaNLP for Ewe language.
    
    Uses lang="ee" for Ewe language synthesis.
    """
    try:
        # Call GhanaNLP TTS for Ewe
        audio_bytes = nlp.tts(request.text, lang="ee")
        
        if not audio_bytes:
            raise HTTPException(
                status_code=500,
                detail="GhanaNLP returned empty audio data"
            )
        
        # Save the audio file
        filename = save_audio_bytes(audio_bytes, "ewe_tts")
        
        if filename:
            audio_url = f"/static/audio/{filename}"
            return TTSResponse(
                text=request.text,
                audio_url=audio_url,
                success=True,
                message="Ewe audio generated successfully"
            )
        else:
            return TTSResponse(
                text=request.text,
                audio_url=None,
                success=False,
                message="Failed to save audio file"
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ewe TTS error: {str(e)}"
        )


@router.post("/text-to-speech/akan/stream")
async def akan_text_to_speech_stream(request: AkanTTSRequest):
    """
    Convert Akan text to speech and return audio as a streaming response.
    Useful for direct playback without saving the file.
    """
    try:
        # Call GhanaNLP TTS for Akan (Twi)
        audio_bytes = nlp.tts(request.text, lang="tw")
        
        if not audio_bytes:
            raise HTTPException(
                status_code=500,
                detail="GhanaNLP returned empty audio data"
            )
        
        return Response(
            content=audio_bytes,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "inline; filename=akan_tts_audio.wav"
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Akan TTS error: {str(e)}"
        )


@router.post("/text-to-speech/ewe/stream")
async def ewe_text_to_speech_stream(request: EweTTSRequest):
    """
    Convert Ewe text to speech and return audio as a streaming response.
    Useful for direct playback without saving the file.
    """
    try:
        # Call GhanaNLP TTS for Ewe
        audio_bytes = nlp.tts(request.text, lang="ee")
        
        if not audio_bytes:
            raise HTTPException(
                status_code=500,
                detail="GhanaNLP returned empty audio data"
            )
        
        return Response(
            content=audio_bytes,
            media_type="audio/wav",
            headers={
                "Content-Disposition": "inline; filename=ewe_tts_audio.wav"
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ewe TTS error: {str(e)}"
        )

