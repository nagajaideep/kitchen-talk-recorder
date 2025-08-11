import streamlit as st
import pandas as pd
import os
import datetime
import warnings
import requests
import time

# Fix OpenMP library conflict (Windows issue)
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import google.generativeai as genai

# Suppress warnings
warnings.filterwarnings("ignore")

# Configuration
DATA_DIR = "data"
RECORDINGS_DIR = os.path.join(DATA_DIR, "recordings")
CSV_FILE = os.path.join(DATA_DIR, "submitted_recipes.csv")

# Ensure directories exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(RECORDINGS_DIR, exist_ok=True)

# Initialize session state
if "transcription" not in st.session_state:
    st.session_state.transcription = ""
if "summary" not in st.session_state:
    st.session_state.summary = ""
if "audio_filename" not in st.session_state:
    st.session_state.audio_filename = ""


def configure_gemini(api_key):
    """Configure Gemini API"""
    try:
        genai.configure(api_key=api_key)
        # Test the API key with a simple request
        model = genai.GenerativeModel("gemini-2.0-flash")
        _ = model.generate_content("Hello")
        return True
    except Exception as e:
        st.error(f"Error configuring Gemini: {str(e)}")
        return False


def transcribe_audio_fallback(audio_path, progress_bar, status_text, api_key):
    """Fallback transcription using a different Whisper model"""
    try:
        # Try with a different model
        API_URL = "https://api-inference.huggingface.co/models/openai/whisper-base"
        headers = {"Authorization": f"Bearer {api_key}"}

        status_text.text("🔄 Trying fallback transcription method...")
        progress_bar.progress(0.3)

        with open(audio_path, "rb") as f:
            data = f.read()

        # Simple request without language specification
        response = requests.post(API_URL, headers=headers, data=data)

        if response.status_code == 200:
            result = response.json()
            transcription = result.get("text", "").strip()
            
            progress_bar.progress(0.8)
            status_text.text("✅ Fallback transcription complete!")
            return transcription
        else:
            error_msg = f"Fallback transcription failed (Status: {response.status_code})"
            if response.status_code == 401:
                error_msg = "❌ Unauthorized - Check your Hugging Face API key"
            elif response.status_code == 403:
                error_msg = "❌ Forbidden - API key may be invalid or expired"
            elif response.status_code == 429:
                error_msg = "❌ Rate limited - Try again in a few minutes"
            elif response.status_code >= 500:
                error_msg = "❌ Server error - Hugging Face service is down"
            
            return f"Error: {error_msg}"

    except Exception as e:
        return f"Error: Fallback transcription error - {str(e)}"


def transcribe_audio_hf(audio_path, progress_bar, status_text, api_key):
    """Transcribe audio using Hugging Face hosted Whisper API with better Telugu support"""
    try:
        # Use a better Whisper model for Telugu
        API_URL = "https://api-inference.huggingface.co/models/openai/whisper-large-v3"
        headers = {"Authorization": f"Bearer {api_key}"}

        status_text.text("🔄 Uploading audio to Hugging Face for transcription...")
        progress_bar.progress(0.2)

        with open(audio_path, "rb") as f:
            data = f.read()

        # Send request with language specification for Telugu
        payload = {
            "inputs": data,
            "parameters": {
                "language": "te",  # Telugu language code
                "task": "transcribe"
            }
        }

        # Send request to Hugging Face
        response = requests.post(API_URL, headers=headers, json=payload)

        if response.status_code == 200:
            result = response.json()
            transcription = result.get("text", "").strip()

            progress_bar.progress(0.9)
            status_text.text("✅ Transcription complete!")

            return transcription
        else:
            # Try fallback method
            error_msg = f"Primary method failed (Status: {response.status_code})"
            if response.status_code == 401:
                error_msg = "❌ Unauthorized - Check your Hugging Face API key"
            elif response.status_code == 403:
                error_msg = "❌ Forbidden - API key may be invalid or expired"
            elif response.status_code == 429:
                error_msg = "❌ Rate limited - Try again in a few minutes"
            elif response.status_code >= 500:
                error_msg = "❌ Server error - Hugging Face service is down"
            
            status_text.text(f"⚠️ {error_msg}, trying fallback...")
            return transcribe_audio_fallback(audio_path, progress_bar, status_text, api_key)

    except Exception as e:
        status_text.text(f"❌ Error transcribing audio: {str(e)}")
        # Try fallback method
        return transcribe_audio_fallback(audio_path, progress_bar, status_text, api_key)


def enhance_transcription_with_gemini(transcription, progress_bar, status_text):
    """Use Gemini to clean up the Telugu transcription"""
    try:
        progress_bar.progress(0.7)
        status_text.text("🔄 Enhancing Telugu transcription with Gemini...")

        model = genai.GenerativeModel("gemini-2.0-flash")

        enhancement_prompt = f"""
You are helping to clean up a Telugu recipe transcription. The transcription may have errors from speech recognition.

Original transcription: {transcription}

Please:
1. Clean up any obvious speech recognition errors
2. Fix any Telugu spelling mistakes while preserving the original meaning
3. Keep all the original recipe content and cooking instructions
4. Ensure proper Telugu grammar and sentence structure
5. DO NOT add new information or change the recipe
6. If the transcription is mostly correct, return it as-is with minor improvements
7. Focus on making the text more readable while maintaining authenticity

Return only the cleaned Telugu text:
"""

        response = model.generate_content(enhancement_prompt)
        enhanced = response.text.strip()

        # Use enhanced version if it's substantially different and better
        if len(enhanced) > len(transcription) * 0.8 and len(enhanced) < len(transcription) * 1.5:
            return enhanced
        else:
            return transcription

    except Exception as e:
        st.warning(f"Gemini enhancement failed: {str(e)}")
        return transcription


def summarize_with_gemini(text, progress_bar, status_text):
    """Summarize Telugu recipe text using Gemini API"""
    try:
        status_text.text("📝 Generating Telugu recipe summary with Gemini...")
        progress_bar.progress(0.95)

        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
Please create a comprehensive summary of this Telugu cooking recipe:

Recipe Text: {text}

Instructions:
1. Create 4-6 bullet points covering:
   - Main ingredients needed
   - Key cooking steps
   - Cooking time/temperature if mentioned
   - Special techniques or tips
2. Keep the summary in Telugu (use English only for measurements/units)
3. Make it practical for someone who wants to cook this recipe
4. Use this format: • [point in Telugu]

Summary:
"""

        response = model.generate_content(prompt)
        summary = response.text.strip()

        # Ensure bullet format
        if not summary.startswith("•"):
            lines = summary.split("\n")
            formatted_lines = []
            for line in lines:
                line = line.strip()
                if line and not line.startswith("•"):
                    formatted_lines.append(f"• {line}")
                elif line:
                    formatted_lines.append(line)
            summary = "\n".join(formatted_lines)

        progress_bar.progress(1.0)
        status_text.text("✅ Processing complete!")

        return summary

    except Exception as e:
        st.warning(f"Gemini summarization failed: {str(e)}")
        return f"• {text[:100]}..." if len(text) > 100 else f"• {text}"


def create_simple_summary(text):
    """Create simple bullet point summary without AI"""
    lines = text.replace(".", "\n").split("\n")
    meaningful_lines = [line.strip() for line in lines if len(line.strip()) > 15]

    summary_points = []
    for i, line in enumerate(meaningful_lines[:4]):  # Max 4 points
        if line:
            summary_points.append(f"• {line}")

    if not summary_points:
        return f"• {text[:100]}..." if len(text) > 100 else f"• {text}"

    return "\n".join(summary_points)


def save_audio_file(uploaded_file):
    """Save uploaded audio file to the recordings directory"""
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{uploaded_file.name}"
        filepath = os.path.join(RECORDINGS_DIR, filename)

        with open(filepath, "wb") as f:
            f.write(uploaded_file.getbuffer())

        return filename, filepath
    except Exception as e:
        st.error(f"Error saving audio file: {str(e)}")
        return None, None


def save_to_csv(data):
    """Save submission data to CSV file"""
    try:
        df_new = pd.DataFrame([data])

        if os.path.exists(CSV_FILE):
            df_existing = pd.read_csv(CSV_FILE)
            df_combined = pd.concat([df_existing, df_new], ignore_index=True)
        else:
            df_combined = df_new

        df_combined.to_csv(CSV_FILE, index=False)
        return True
    except Exception as e:
        st.error(f"Error saving to CSV: {str(e)}")
        return False


# Streamlit App UI
st.set_page_config(page_title="Kitchen Talk Recorder", page_icon="🍳", layout="wide")

st.title("🍳 Kitchen Talk Recorder")
st.markdown("""
### Welcome to the **Kitchen Talk Recorder**!  
This app allows you to record and upload your cooking recipes in **Telugu** to help build better speech recognition models.

**How it works:**
1. Upload your Telugu audio recipe
2. Our AI will transcribe and summarize your recipe  
3. Provide additional metadata
4. Submit your contribution!
""")

# Sidebar Configuration
st.sidebar.title("⚙️ Configuration")

# Hugging Face API Key Input
hf_api_key = st.sidebar.text_input(
    "Enter Hugging Face API Key:",
    type="password",
    help="Required for audio transcription. Get your free API key from huggingface.co",
)

# Validate API key format
if hf_api_key and not hf_api_key.startswith("hf_"):
    st.sidebar.error("❌ Invalid Hugging Face API key format. Should start with 'hf_'")
    hf_api_key = ""

if not hf_api_key:
    st.sidebar.warning("⚠️ Hugging Face API key is required for transcription")
else:
    # Test API key button
    if st.sidebar.button("🧪 Test API Key"):
        with st.sidebar:
            with st.spinner("Testing API key..."):
                try:
                    # Test with a simple request
                    test_url = "https://api-inference.huggingface.co/models/openai/whisper-base"
                    headers = {"Authorization": f"Bearer {hf_api_key}"}
                    response = requests.get(test_url, headers=headers)
                    
                    if response.status_code == 200:
                        st.success("✅ API key is valid!")
                    elif response.status_code == 401:
                        st.error("❌ API key is invalid or expired")
                    elif response.status_code == 403:
                        st.error("❌ API key doesn't have required permissions")
                    else:
                        st.warning(f"⚠️ API key test returned status: {response.status_code}")
                except Exception as e:
                    st.error(f"❌ Error testing API key: {str(e)}")

# Gemini API Key Input
gemini_api_key = st.sidebar.text_input(
    "Enter Gemini API Key (Optional):",
    type="password",
    help="For better transcription enhancement and summarization",
)

USE_GEMINI = False
if gemini_api_key:
    if configure_gemini(gemini_api_key):
        st.sidebar.success("✅ Gemini API configured!")
        st.sidebar.info("🚀 Using enhanced processing with Gemini")
        USE_GEMINI = True
    else:
        st.sidebar.error("❌ Invalid Gemini API key")
else:
    st.sidebar.info("💡 Using Hugging Face API for transcription only")

# Audio Upload Section
st.header("🎤 Upload Your Telugu Recipe Audio")

if not hf_api_key:
    st.error("❌ Please enter your Hugging Face API key in the sidebar to continue")
    st.info("💡 Get your free API key from [huggingface.co](https://huggingface.co/settings/tokens)")
else:
    uploaded_file = st.file_uploader(
        "Choose an audio file (Telugu recipe recording)...",
        type=["wav", "mp3", "m4a", "flac"],
        help="Upload your Telugu cooking recipe audio file",
    )

    if uploaded_file:
        st.success("✅ Audio file uploaded successfully!")

        # Display audio player
        st.audio(uploaded_file, format="audio/wav")

        # Show file info and provide guidance
        try:
            file_size_mb = len(uploaded_file.getvalue()) / (1024 * 1024)
            st.info(f"📊 File size: {file_size_mb:.1f} MB")
            
            # Provide guidance for better transcription
            if file_size_mb > 10:
                st.warning("⚠️ Large file detected. Processing may take longer.")
            
            st.info("💡 **Tips for better Telugu transcription:**")
            st.info("• Speak clearly in Telugu")
            st.info("• Minimize background noise")
            st.info("• Use standard Telugu pronunciation")
            st.info("• Avoid rapid speech")
        except:
            pass

        # Process the audio
        st.subheader("🎧 Processing Audio")

        progress_bar = st.progress(0)
        status_text = st.empty()

        # Save audio file
        filename, filepath = save_audio_file(uploaded_file)

        if filename and filepath:
            st.session_state.audio_filename = filename

            # Step 1: Transcribe with Hugging Face
            transcription = transcribe_audio_hf(filepath, progress_bar, status_text, hf_api_key)

            # Check if transcription was successful
            if transcription and not transcription.startswith("Error:"):
                st.session_state.transcription = transcription
                
                # Step 2: Enhance with Gemini if available
                if USE_GEMINI:
                    transcription = enhance_transcription_with_gemini(
                        transcription, progress_bar, status_text
                    )
                    st.session_state.transcription = transcription

                # Step 3: Create summary
                if transcription and not transcription.startswith("Error:"):
                    if USE_GEMINI:
                        summary = summarize_with_gemini(
                            transcription, progress_bar, status_text
                        )
                    else:
                        progress_bar.progress(0.95)
                        status_text.text("📝 Creating simple summary...")
                        summary = create_simple_summary(transcription)
                        progress_bar.progress(1.0)
                        status_text.text("✅ Processing complete!")

                    st.session_state.summary = summary
            else:
                # Handle transcription failure
                if transcription.startswith("Error:"):
                    st.error(f"❌ {transcription}")
                    st.info("💡 **Troubleshooting tips:**")
                    st.info("• Check your internet connection")
                    st.info("• Verify your Hugging Face API key is valid")
                    st.info("• Try with a different audio file")
                    st.info("• Ensure the audio file is not corrupted")
                else:
                    st.error("❌ Failed to transcribe audio. Please try again with a different audio file.")
                    st.info("💡 Tips for better transcription:")
                    st.info("• Ensure clear Telugu speech")
                    st.info("• Reduce background noise")
                    st.info("• Speak at normal pace")
                    st.info("• Use good quality audio")
                
                # Clear session state
                st.session_state.transcription = ""
                st.session_state.summary = ""

# Display Results
if st.session_state.transcription and not st.session_state.transcription.startswith("Error:"):
    st.header("📄 Transcription (Telugu)")
    
    # Show success message
    st.success("🎉 Audio transcription completed successfully!")

    col1, col2 = st.columns([4, 1])

    with col1:
        st.text_area(
            "Your recipe transcription:",
            value=st.session_state.transcription,
            height=150,
            help="Select all text (Ctrl+A) and copy (Ctrl+C)",
        )

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📋 Copy Text"):
            st.info("💡 Use Ctrl+A to select all, then Ctrl+C to copy!")

elif st.session_state.transcription and st.session_state.transcription.startswith("Error:"):
    st.header("❌ Transcription Failed")
    st.error(st.session_state.transcription)
    st.info("💡 **Troubleshooting tips:**")
    st.info("• Check your internet connection")
    st.info("• Verify your Hugging Face API key is valid")
    st.info("• Try with a different audio file")
    st.info("• Ensure the audio file is not corrupted")

if st.session_state.summary and not st.session_state.summary.startswith("Error:"):
    st.header("📋 Recipe Summary")

    col1, col2 = st.columns([4, 1])

    with col1:
        st.text_area(
            "Recipe summary:",
            value=st.session_state.summary,
            height=120,
            help="Recipe summary in bullet points",
        )

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📋 Copy Summary"):
            st.info("💡 Use Ctrl+A to select all, then Ctrl+C to copy!")

# Metadata Section
if st.session_state.transcription and not st.session_state.transcription.startswith("Error:"):
    st.header("📝 Recipe Metadata")
    col1, col2 = st.columns(2)

    with col1:
        recipe_name = st.text_input("Recipe Name", placeholder="e.g., పులిహోర, Sambar")
        contributor_name = st.text_input("Your Name", placeholder="Enter your name")

    with col2:
        contributor_location = st.text_input(
            "Location (Optional)", placeholder="e.g., Hyderabad"
        )
        recipe_category = st.selectbox(
            "Recipe Category",
            ["Main Dish", "Side Dish", "Snack", "Sweet", "Curry", "Rice Dish", "Other"],
        )

    recipe_instructions = st.text_area(
        "Additional Instructions (Optional)",
        placeholder="Any additional recipe details...",
        height=100,
    )

    # Submit Section
    st.header("🚀 Submit Your Contribution")
    if st.button("Submit Recipe Data", type="primary", use_container_width=True):
        if recipe_name and contributor_name and st.session_state.transcription:
            submission_data = {
                "timestamp": datetime.datetime.now().isoformat(),
                "recipe_name": recipe_name,
                "contributor_name": contributor_name,
                "contributor_location": contributor_location,
                "recipe_category": recipe_category,
                "audio_filename": st.session_state.audio_filename,
                "transcription": st.session_state.transcription,
                "summary": st.session_state.summary,
                "additional_instructions": recipe_instructions,
            }

            if save_to_csv(submission_data):
                st.success(
                    f"🎉 Thank you, {contributor_name}! Your recipe '{recipe_name}' has been submitted!"
                )
                st.balloons()

                # Clear session state
                st.session_state.transcription = ""
                st.session_state.summary = ""
                st.session_state.audio_filename = ""
            else:
                st.error("❌ Error saving submission. Please try again.")
        else:
            missing = []
            if not recipe_name:
                missing.append("Recipe Name")
            if not contributor_name:
                missing.append("Your Name")
            if not st.session_state.transcription:
                missing.append("Audio Transcription")

            st.error(f"❌ Please complete: {', '.join(missing)}")
else:
    st.info("💡 Upload an audio file and get it transcribed to see the metadata form")

# Footer
st.markdown("---")
st.markdown(
    """
<div style='text-align: center'>
    <p>Built with ❤️ for Telugu cooking traditions | Powered by Hugging Face & Streamlit</p>
</div>
""",
    unsafe_allow_html=True,
)
