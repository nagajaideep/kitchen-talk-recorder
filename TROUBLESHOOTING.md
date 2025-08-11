# 🔧 Troubleshooting Guide for Kitchen Talk Recorder

## ❌ "Failed to transcribe audio" Error

### **Most Common Cause: Missing or Invalid API Key**

The app requires a **Hugging Face API key** to transcribe audio. Here's how to fix it:

#### Step 1: Get Your Free API Key
1. Go to [huggingface.co](https://huggingface.co)
2. **Sign up** for a free account (or login if you have one)
3. Go to [Settings → Access Tokens](https://huggingface.co/settings/tokens)
4. Click **"New token"**
5. Give it a name: `Kitchen Talk Recorder`
6. Select **"Read"** permissions
7. Click **"Generate token"**
8. **Copy the token** (it starts with `hf_`)

#### Step 2: Use the API Key in the App
1. In the app sidebar, find **"Enter Hugging Face API Key"**
2. **Paste your API key** (the one starting with `hf_`)
3. Click **"🧪 Test API Key"** to verify it works
4. You should see: ✅ **API key is valid!**

### **Other Common Issues:**

#### 🔑 **API Key Format Error**
- **Problem**: "Invalid Hugging Face API key format"
- **Solution**: Make sure your key starts with `hf_`

#### 🚫 **Unauthorized Error (401)**
- **Problem**: "Unauthorized - Check your Hugging Face API key"
- **Solution**: 
  - Get a new API key from Hugging Face
  - Make sure you're logged in to Hugging Face
  - Check if the key has expired

#### 🚫 **Forbidden Error (403)**
- **Problem**: "Forbidden - API key may be invalid or expired"
- **Solution**: 
  - Generate a new API key
  - Make sure you have a Hugging Face account

#### ⏰ **Rate Limited (429)**
- **Problem**: "Rate limited - Try again in a few minutes"
- **Solution**: Wait a few minutes and try again

#### 🖥️ **Server Error (500+)**
- **Problem**: "Server error - Hugging Face service is down"
- **Solution**: Wait and try again later

### **Audio File Issues:**

#### 📁 **File Format**
- **Supported**: WAV, MP3, M4A, FLAC
- **Not Supported**: AVI, MOV, other video formats

#### 📏 **File Size**
- **Recommended**: Under 10 MB
- **Maximum**: 25 MB (may take longer)

#### 🎵 **Audio Quality**
- **Good**: Clear speech, minimal background noise
- **Poor**: Muffled audio, lots of background noise

### **Language Issues:**

#### 🗣️ **Telugu Speech**
- **Good**: Clear Telugu pronunciation, normal speaking pace
- **Poor**: Very fast speech, mixed languages, unclear pronunciation

### **Network Issues:**

#### 🌐 **Internet Connection**
- **Check**: Your internet connection is stable
- **Try**: Refreshing the page if it seems stuck

### **Step-by-Step Fix:**

1. **Get API Key**: Follow the steps above to get your Hugging Face API key
2. **Test API Key**: Use the "🧪 Test API Key" button in the sidebar
3. **Upload Audio**: Only after you see "✅ API key is valid!"
4. **Check Format**: Make sure your audio file is supported format
5. **Try Again**: If it still fails, check the specific error message

### **Still Having Issues?**

If you're still getting errors after following these steps:

1. **Check the error message** - it should now be more specific
2. **Try a different audio file** - maybe the current one has issues
3. **Check your internet connection**
4. **Make sure you're using the latest version** of the app

### **Need Help?**

- Check the error message in the app
- Make sure your API key is valid
. Try with a simple, clear Telugu audio file
- Ensure your audio file is in a supported format

---

**Remember**: The most common issue is missing or invalid API key. Get your free Hugging Face API key and the app should work perfectly! 🎉
