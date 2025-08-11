# Quick Start Guide - Kitchen Talk Recorder

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Test Your Setup (Optional)
```bash
python test_setup.py
```

### Step 3: Run the App
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📱 Using the App

1. **Upload Audio**: Choose a Telugu cooking recipe audio file
2. **Wait for Processing**: AI will transcribe and summarize your recipe
3. **Fill Metadata**: Add recipe name, your name, and other details
4. **Submit**: Your contribution is saved to the dataset!

---

## 🔧 Troubleshooting

### Common Issues

**"Model loading failed"**
- Ensure you have at least 8GB RAM
- Check internet connection for model downloads
- Try running `python test_setup.py` first

**"Audio upload failed"**
- Check file size (max 50MB)
- Ensure format is wav, mp3, m4a, or flac
- Try converting audio to wav format

**"Transcription taking too long"**
- This is normal for first run (models are downloading)
- Subsequent runs will be faster
- Consider using whisper-tiny model for faster processing

### Performance Tips

- First run takes 5-10 minutes (downloading models)
- Use shorter audio files (under 5 minutes) for faster processing
- Close other applications to free up RAM

---

## 📊 Data Location

Your collected data is stored in:
- **Audio files**: `data/recordings/`
- **Metadata**: `data/submitted_recipes.csv`

---

## 🌐 Deployment Options

### Hugging Face Spaces (Recommended)
1. Create account at huggingface.co
2. Create new Space (Streamlit type)
3. Upload all files from this directory
4. Space will auto-deploy

### Streamlit Cloud
1. Push code to GitHub
2. Connect repository to streamlit.io
3. Deploy with main file: `app.py`

### Local Network Sharing
```bash
streamlit run app.py --server.address 0.0.0.0
```
Access from other devices using your computer's IP address.

---

## 🎯 Next Steps

1. **Test the app** with a sample Telugu audio file
2. **Customize settings** in `config.py` if needed
3. **Deploy** to make it accessible to your community
4. **Share** with Telugu speakers to collect more data

---

## 📞 Need Help?

- Check the main README.md for detailed documentation
- Run `python test_setup.py` to diagnose issues
- Open an issue in the repository for support

---

*Happy collecting! 🍳*
