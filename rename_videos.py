"""
Script to rename video files based on the video_mapping.json file.
Run this script to rename numbered videos (1.mov, 2.mov, etc.) to their word names.
"""
import json
from pathlib import Path

# Directories
BASE_DIR = Path(__file__).parent
VIDEOS_DIR = BASE_DIR / "static" / "videos"
MAPPING_FILE = BASE_DIR / "app" / "video_mapping.json"


def rename_videos():
    """Rename videos from numbers to word names based on mapping."""
    if not MAPPING_FILE.exists():
        print(f"Mapping file not found: {MAPPING_FILE}")
        print("Please create app/video_mapping.json with your video mappings.")
        return
    
    # Load mapping
    with open(MAPPING_FILE, 'r', encoding='utf-8') as f:
        mapping = json.load(f)
    
    print("Renaming videos based on mapping...")
    print(f"Mapping: {mapping}\n")
    
    renamed_count = 0
    for video_id, word_name in mapping.items():
        # Look for the numbered video file
        source_file = None
        for ext in ["mov", "MOV", "mp4", "MP4"]:
            potential_file = VIDEOS_DIR / f"{video_id}.{ext}"
            if potential_file.exists():
                source_file = potential_file
                break
        
        if not source_file:
            print(f"  ⚠ Video {video_id} not found, skipping...")
            continue
        
        # Create destination filename
        dest_file = VIDEOS_DIR / f"{word_name}.mov"
        
        # Skip if already renamed
        if source_file.name == dest_file.name:
            print(f"  ✓ {word_name} already correctly named")
            continue
        
        # Check if destination already exists
        if dest_file.exists() and dest_file != source_file:
            print(f"  ⚠ {dest_file.name} already exists, skipping rename of {source_file.name}")
            continue
        
        # Rename the file
        try:
            source_file.rename(dest_file)
            print(f"  ✓ Renamed: {source_file.name} -> {dest_file.name}")
            renamed_count += 1
        except Exception as e:
            print(f"  ✗ Error renaming {source_file.name}: {e}")
    
    print(f"\n✓ Renamed {renamed_count} video(s)")


if __name__ == "__main__":
    rename_videos()

