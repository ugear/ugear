# Google Translate API Setup Guide

This guide will help you set up Google Translate API integration for the English Learning App.

## 🚀 Quick Setup (3 Steps)

### Step 1: Get Google Cloud API Key
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the Cloud Translation API
4. Create credentials (API key)
5. Copy your API key

### Step 2: Configure the App
Choose one of these methods:

**Method A: Environment Variable (Recommended)**
```bash
# Windows (PowerShell)
$env:GOOGLE_TRANSLATE_API_KEY="your-actual-api-key-here"

# Windows (Command Prompt)
set GOOGLE_TRANSLATE_API_KEY=your-actual-api-key-here

# macOS/Linux
export GOOGLE_TRANSLATE_API_KEY="your-actual-api-key-here"
```

**Method B: Configuration File**
1. Copy `config.py` to `config_local.py`
2. Edit `config_local.py` and replace `your-google-translate-api-key-here` with your actual API key
3. Save the file

### Step 3: Restart the App
```bash
python english_learning_app.py
```

## 📋 Detailed Setup Instructions

### 1. Google Cloud Console Setup

#### Create a Google Cloud Project
1. Visit [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a project" → "New Project"
3. Enter project name (e.g., "English Learning App")
4. Click "Create"

#### Enable Cloud Translation API
1. In your project, go to "APIs & Services" → "Library"
2. Search for "Cloud Translation API"
3. Click on "Cloud Translation API"
4. Click "Enable"

#### Create API Credentials
1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "API key"
3. Copy the generated API key
4. (Optional) Click "Restrict key" to limit usage

### 2. App Configuration

#### Option A: Environment Variable (Recommended for Production)
```bash
# Set the environment variable before running the app
export GOOGLE_TRANSLATE_API_KEY="AIzaSyC..."  # Your actual key

# Run the app
python english_learning_app.py
```

#### Option B: Configuration File (Good for Development)
1. Copy the configuration file:
   ```bash
   cp config.py config_local.py
   ```

2. Edit `config_local.py`:
   ```python
   GOOGLE_TRANSLATE_API_KEY = 'AIzaSyC...'  # Your actual key
   ```

3. Run the app:
   ```bash
   python english_learning_app.py
   ```

### 3. Verify Setup

1. Start the app
2. Go to "Add Text" and add some English text
3. Go to "Read Texts" and click on your text
4. Click on a word - you should see:
   - Loading spinner
   - Translation from Google Translate
   - Status badge showing "Google Translate"

## 🔑 API Key Security

### Best Practices
- **Never commit API keys to version control**
- Use environment variables in production
- Restrict API keys to specific IPs/domains
- Monitor API usage in Google Cloud Console

### Environment Variables
```bash
# Development
export GOOGLE_TRANSLATE_API_KEY="your-key"

# Production (add to system environment)
# Windows: System Properties → Environment Variables
# macOS/Linux: ~/.bashrc or ~/.zshrc
```

## 💰 Pricing & Limits

### Google Translate API Pricing (as of 2024)
- **Free Tier**: 500,000 characters/month
- **Paid Tier**: $20 per 1 million characters
- **Real-time Translation**: $20 per 1 million characters

### Rate Limits
- **Free Tier**: 100 requests/second
- **Paid Tier**: 1000 requests/second

### Cost Estimation
- **Small text (100 words)**: ~$0.0004
- **Medium article (1000 words)**: ~$0.004
- **Book chapter (5000 words)**: ~$0.02

## 🚨 Troubleshooting

### Common Issues

#### "API key not valid" Error
- Check if API key is correct
- Verify Cloud Translation API is enabled
- Check if billing is enabled for your project

#### "Quota exceeded" Error
- Check your usage in Google Cloud Console
- Upgrade to paid tier if needed
- Wait for quota reset (monthly for free tier)

#### "API not enabled" Error
1. Go to Google Cloud Console
2. Navigate to "APIs & Services" → "Library"
3. Search for "Cloud Translation API"
4. Click "Enable"

#### App falls back to mock translations
- Check if API key is properly set
- Verify environment variable is loaded
- Check console for error messages

### Debug Steps
1. **Check API key format**: Should be ~39 characters starting with "AIza"
2. **Verify environment variable**:
   ```bash
   echo $GOOGLE_TRANSLATE_API_KEY
   ```
3. **Check app logs** for error messages
4. **Test API directly**:
   ```bash
   curl "https://translation.googleapis.com/language/translate/v2?q=hello&target=es&key=YOUR_API_KEY"
   ```

## 🔄 Alternative Translation Services

If Google Translate doesn't meet your needs:

### DeepL API
- Higher quality translations
- More expensive ($5.49 per 1M characters)
- Limited language support

### Microsoft Translator
- Good quality
- $10 per 1M characters
- Azure integration

### LibreTranslate
- Free and open-source
- Self-hosted option
- Lower quality than commercial services

## 📱 Mobile & Production Deployment

### Environment Variables in Production
```bash
# Docker
docker run -e GOOGLE_TRANSLATE_API_KEY="your-key" your-app

# Heroku
heroku config:set GOOGLE_TRANSLATE_API_KEY="your-key"

# AWS/GCP
# Set in environment configuration
```

### Security in Production
1. Use environment variables, not config files
2. Restrict API keys to your domain
3. Monitor API usage
4. Set up billing alerts

## 📊 Monitoring & Analytics

### Google Cloud Console
- Monitor API usage
- Set up billing alerts
- View request logs
- Track costs

### App-Level Monitoring
- Translation success rate
- API response times
- Fallback usage
- User language preferences

## 🎯 Next Steps

After setting up Google Translate:

1. **Test with different languages**
2. **Add more texts** to your library
3. **Build vocabulary** from translations
4. **Practice with flashcards**
5. **Monitor API usage** in Google Cloud Console

## 📞 Support

### Google Cloud Support
- [Cloud Translation API Documentation](https://cloud.google.com/translate/docs)
- [Google Cloud Console Help](https://cloud.google.com/support)
- [API Quotas & Pricing](https://cloud.google.com/translate/quotas)

### App Support
- Check the main README for troubleshooting
- Review console logs for error messages
- Verify configuration setup

---

**Happy Learning! 🌍📚**

With Google Translate integration, you can now translate any English text into multiple languages and build your vocabulary more effectively!
