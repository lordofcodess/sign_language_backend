from fastapi import APIRouter, HTTPException
from app.models.schemas import TextInput, SignResponse
from app.utils import get_video_url, video_exists

router = APIRouter()


@router.post("/text-to-sign", response_model=SignResponse)
async def text_to_sign(input: TextInput):
    """
    Convert text to sign language representation.
    
    This endpoint takes text input and returns sign language data.
    Videos are looked up from the static/videos directory.
    Video files should be named: word.mp4 (e.g., "hello.mp4", "thank_you.mp4")
    """
    try:
        words = input.text.split()
        
        # Look up videos for each word
        # For now, check if a combined video exists for the full phrase
        # You can modify this to return individual word videos or a combined video
        full_phrase = input.text.lower().strip().replace(" ", "_")
        video_url = get_video_url(full_phrase)
        
        # If no full phrase video, try to get first word's video as example
        if not video_url and words:
            video_url = get_video_url(words[0])
        
        # Build response
        return SignResponse(
            text=input.text,
            sign_video_url=video_url,  # URL to video file (e.g., "/static/videos/hello.mp4")
            animation_data=None,  # Replace with animation sequence if using avatar
            words=words,
            message=f"Translation for '{input.text}'" + (" (video found)" if video_url else " (no video found)")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Translation error: {str(e)}")

