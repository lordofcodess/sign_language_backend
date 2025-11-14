import os
import json
from pathlib import Path


# Base directory for the project
BASE_DIR = Path(__file__).parent.parent

# Videos directory path
VIDEOS_DIR = BASE_DIR / "static" / "videos"

# Video mapping file path
MAPPING_FILE = BASE_DIR / "app" / "video_mapping.json"


def load_video_mapping() -> dict:
    """
    Load the video mapping from JSON file.
    Maps video numbers/IDs to word names.
    """
    if MAPPING_FILE.exists():
        try:
            with open(MAPPING_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def get_mapped_video(word: str) -> str | None:
    """
    Get the video file name for a word using the mapping.
    Returns the numbered video file if mapped, None otherwise.
    """
    mapping = load_video_mapping()
    # Reverse lookup: find the number/ID for this word
    for video_id, mapped_word in mapping.items():
        if mapped_word == word.lower().strip().replace(" ", "_"):
            # Check for .mov files (numbered videos)
            for ext in ["mov", "mp4", "MOV", "MP4"]:
                video_path = VIDEOS_DIR / f"{video_id}.{ext}"
                if video_path.exists():
                    return f"{video_id}.{ext.lower()}"
    return None


def get_video_path(word: str, extension: str = "mp4") -> Path:
    """
    Get the file path for a sign language video.
    
    Args:
        word: The word/sign name (e.g., "hello", "thank_you")
        extension: Video file extension (default: "mp4")
    
    Returns:
        Path object to the video file
    """
    # Normalize word: lowercase, replace spaces with underscores
    normalized_word = word.lower().strip().replace(" ", "_")
    filename = f"{normalized_word}.{extension}"
    return VIDEOS_DIR / filename


def get_video_url(word: str, extension: str = "mp4") -> str | None:
    """
    Get the URL path for a sign language video.
    First checks for mapped videos (numbered), then looks for named videos.
    
    Args:
        word: The word/sign name
        extension: Video file extension (default: "mp4")
    
    Returns:
        URL path if video exists, None otherwise
    """
    # First, try to find a mapped video (numbered files)
    mapped_file = get_mapped_video(word)
    if mapped_file:
        return f"/static/videos/{mapped_file}"
    
    # Then, try to find a directly named video
    video_path = get_video_path(word, extension)
    
    if video_path.exists():
        # Return relative URL that frontend can use
        normalized_word = word.lower().strip().replace(" ", "_")
        return f"/static/videos/{normalized_word}.{extension}"
    
    # Try other common extensions
    for ext in ["mov", "webm", "avi"]:
        if ext != extension:
            video_path = get_video_path(word, ext)
            if video_path.exists():
                normalized_word = word.lower().strip().replace(" ", "_")
                return f"/static/videos/{normalized_word}.{ext}"
    
    return None


def video_exists(word: str, extension: str = "mp4") -> bool:
    """
    Check if a video file exists for a given word.
    
    Args:
        word: The word/sign name
        extension: Video file extension (default: "mp4")
    
    Returns:
        True if video exists, False otherwise
    """
    return get_video_path(word, extension).exists()

