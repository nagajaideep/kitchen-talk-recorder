"""
Configuration file for Kitchen Talk Recorder
Modify these settings to customize the app behavior
"""

# Model Configuration
ASR_MODEL = (
    "openai/whisper-small"  # Options: whisper-tiny, whisper-small, whisper-medium
)
SUMMARIZATION_MODEL = "facebook/bart-large-cnn"  # Multilingual summarization

# Alternative Telugu-specific models (if available)
# ASR_MODEL = "ai4bharat/indicwav2vec_v1_hindi"  # Example for Indian languages
# SUMMARIZATION_MODEL = "ai4bharat/IndicBART"     # Example for Indian languages

# Audio Configuration
MAX_AUDIO_SIZE_MB = 50  # Maximum audio file size in MB
SUPPORTED_FORMATS = ["wav", "mp3", "m4a", "flac"]

# Data Configuration
DATA_DIR = "data"
RECORDINGS_DIR = "data/recordings"
CSV_FILE = "data/submitted_recipes.csv"

# App Configuration
PAGE_TITLE = "Kitchen Talk Recorder"
PAGE_ICON = "🍳"
LAYOUT = "wide"

# UI Text (Multilingual support)
APP_TITLE = "🍳 Kitchen Talk Recorder"
APP_DESCRIPTION = """
### Welcome to the **Kitchen Talk Recorder**!  
This app allows you to record and upload your cooking recipes in **Telugu** to help build better speech recognition models.

**How it works:**
1. Upload your Telugu audio recipe
2. Our AI will transcribe and summarize your recipe
3. Provide additional metadata
4. Submit your contribution!
"""

# Recipe Categories
RECIPE_CATEGORIES = [
    "Main Dish",
    "Side Dish",
    "Snack",
    "Sweet",
    "Curry",
    "Rice Dish",
    "Breakfast",
    "Beverage",
    "Other",
]

# Processing Configuration
USE_GPU = True  # Set to False to force CPU usage
TRANSCRIPTION_LANGUAGE = "te"  # Telugu language code for Whisper

# Summarization Configuration
SUMMARY_MAX_LENGTH = 150
SUMMARY_MIN_LENGTH = 30
SUMMARY_DO_SAMPLE = False

# CSV Backup Configuration
CREATE_BACKUPS = True
MAX_BACKUPS = 10

# Error Messages
ERROR_MESSAGES = {
    "file_too_large": f"File size exceeds {MAX_AUDIO_SIZE_MB}MB limit",
    "invalid_format": f"Please upload a file in one of these formats: {', '.join(SUPPORTED_FORMATS)}",
    "transcription_failed": "Failed to transcribe audio. Please check the audio quality and try again.",
    "summarization_failed": "Failed to generate summary. Using original transcription.",
    "save_failed": "Failed to save your submission. Please try again.",
    "missing_fields": "Please fill in all required fields.",
    "model_load_failed": "Failed to load AI models. Please refresh and try again.",
}

# Success Messages
SUCCESS_MESSAGES = {
    "upload_success": "✅ Audio file uploaded successfully!",
    "transcription_success": "✅ Audio transcribed successfully!",
    "summary_success": "✅ Recipe summary generated!",
    "submission_success": "🎉 Thank you! Your recipe has been submitted successfully!",
}
