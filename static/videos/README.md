# Sign Language Videos Directory

This directory contains sign language video files.

## File Naming Convention

Videos should be named using lowercase letters with underscores for spaces:
- `hello.mp4` - for the word "hello"
- `thank_you.mp4` - for the phrase "thank you"
- `how_are_you.mp4` - for the phrase "how are you"

## Supported Formats

- `.mp4` (recommended)
- `.webm`
- `.mov`
- `.avi`

## Video Access

Videos are served as static files and can be accessed via:
- `http://localhost:8000/static/videos/hello.mp4`

## Adding Videos

1. Place your video files in this directory
2. Name them according to the word/phrase they represent
3. Use lowercase with underscores (e.g., `good_morning.mp4`)
4. The API will automatically look up videos when translating text

## Example

If you have a video for "hello":
- File: `static/videos/hello.mp4`
- Accessible at: `http://localhost:8000/static/videos/hello.mp4`
- The API will return this URL when translating "hello"

