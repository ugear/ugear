# English Learning App

A comprehensive web application designed to help users learn English through interactive reading, translation, and spaced repetition learning techniques.

## ✨ **New Feature: Google Translate Integration!**

The app now supports **real-time Google Translate API integration** for accurate translations in 100+ languages! 

- 🌍 **Multi-language Support**: Translate to Spanish, French, German, Chinese, Japanese, and 95+ more languages
- 🔄 **Real-time Translation**: Get instant translations when you click words or select phrases
- 📱 **Smart Fallback**: Falls back to built-in dictionary if Google Translate is unavailable
- 💰 **Cost-effective**: Free tier includes 500,000 characters/month

**Quick Setup**: See [GOOGLE_TRANSLATE_SETUP.md](GOOGLE_TRANSLATE_SETUP.md) for 3-step setup guide.

## Features

### 🎯 Core Learning Features
- **Text Management**: Add your own English texts, articles, or stories
- **Interactive Reading**: Click on words or select phrases for instant translations
- **Translation Panel**: Real-time translation display on the right side of the screen
- **Vocabulary Building**: Save new words and phrases to your personal dictionary
- **Flashcard Learning**: Practice vocabulary using spaced repetition techniques

### 📚 Reading Interface
- **Word-level Interaction**: Click individual words to see translations
- **Phrase Selection**: Select multiple words or phrases for longer translations
- **Translation Window**: Dedicated right-side panel for translation display
- **Vocabulary Integration**: Seamlessly add new words while reading
- **🌍 Multi-language Translation**: Support for 100+ target languages via Google Translate

### 🗂️ Vocabulary Management
- **Personal Dictionary**: Store and organize your vocabulary with translations and notes
- **Difficulty Levels**: Track word difficulty (1-5 scale) for adaptive learning
- **Search & Filter**: Find specific words or filter by difficulty level
- **Statistics Dashboard**: Visual overview of your vocabulary progress

### 🃏 Flashcard System
- **Spaced Repetition**: Adaptive learning based on your performance
- **Interactive Cards**: Beautiful 3D flip animations
- **Progress Tracking**: Monitor your learning session progress
- **Performance Analytics**: Track correct, incorrect, and hard responses

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite with SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome 6
- **Styling**: Custom CSS with modern design principles
- **🌍 Translation**: Google Translate API integration with fallback dictionary

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download
```bash
# If using git
git clone <repository-url>
cd english-learning-app

# Or simply download and extract the files
```

### Step 2: Install Dependencies
```bash
pip install -r requirements_english_app.txt
```

### Step 3: Configure Google Translate (Optional but Recommended)
For real-time translations in 100+ languages:

1. **Quick Setup** (3 steps): See [GOOGLE_TRANSLATE_SETUP.md](GOOGLE_TRANSLATE_SETUP.md)
2. **Get API Key**: Visit [Google Cloud Console](https://console.cloud.google.com/)
3. **Configure**: Set environment variable or edit config file

**Without API key**: App works with built-in dictionary for common words

### Step 4: Run the Application
```bash
python english_learning_app.py
```

### Step 5: Access the App
Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage Guide

### Getting Started
1. **Home Page**: Overview of app features and navigation
2. **Add Text**: Upload your first English text to begin learning
3. **Read Texts**: Browse and select texts to read
4. **Build Vocabulary**: Save new words as you encounter them
5. **Practice**: Use flashcards to reinforce your learning

### Adding Texts
1. Navigate to "Add Text" from the main menu
2. Enter a descriptive title for your text
3. Paste or type your English content
4. Click "Save Text" to add it to your library

### Reading and Learning
1. Go to "Read Texts" to see your saved texts
2. Click on a text to open the reading interface
3. **🌍 Choose Language**: Select your target language from the dropdown
4. **Click words**: Single-click individual words for translation
5. **Select phrases**: Drag to select multiple words or phrases
6. **Translation panel**: View translations on the right side
7. **Save vocabulary**: Click "Add to Vocabulary" for new words

### Managing Vocabulary
1. **View**: Access your vocabulary from the main menu
2. **Search**: Use the search bar to find specific words
3. **Filter**: Filter by difficulty level (1-5)
4. **Edit**: Modify translations, notes, or difficulty levels
5. **Delete**: Remove words you no longer need

### Flashcard Practice
1. **Start Session**: Navigate to "Flashcards" from the main menu
2. **Review Cards**: Click cards to flip and see translations
3. **Rate Difficulty**: Choose Easy, Hard, or Very Hard based on your knowledge
4. **Track Progress**: Monitor session statistics and completion
5. **Complete Session**: Review your performance summary

## 🌍 Translation Features

### Google Translate Integration
- **100+ Languages**: Support for major world languages
- **Real-time Translation**: Instant translations as you read
- **Smart Detection**: Automatically detects source language
- **Quality Indicators**: Shows whether translation is from Google or fallback

### Fallback Dictionary
- **500+ Common Words**: Built-in translations for frequent vocabulary
- **Multiple Languages**: Spanish, French, German support
- **Context-aware**: Partial matching for similar words

### Language Selection
- **Easy Switching**: Change target language anytime
- **Persistent Settings**: Remembers your language preference
- **Native Names**: Languages displayed in their native script

## Database Schema

### Tables
- **texts**: Stores user-added English texts
- **vocabulary**: Personal dictionary with words, translations, and notes
- **flashcard_reviews**: Tracks flashcard learning progress and difficulty

### Key Fields
- **vocabulary.difficulty**: 1-5 scale for adaptive learning
- **flashcard_reviews.result**: Tracks user performance (correct/incorrect/hard)
- **timestamps**: Creation and review dates for spaced repetition

## Customization

### Translation API
The app integrates with Google Translate API for professional-quality translations:

1. **Google Translate API**: High-quality translations in 100+ languages
2. **Fallback Dictionary**: Built-in translations for common words
3. **Custom Dictionary**: Add your own translation database

### Styling
- Modify CSS in `templates/base.html` for global changes
- Edit individual template CSS blocks for specific pages
- Customize color schemes and layouts as needed

### Features
- Add new learning modes (quizzes, games, etc.)
- Implement user accounts and progress syncing
- Add export/import functionality for vocabulary
- Integrate with external learning platforms

## File Structure

```
english-learning-app/
├── english_learning_app.py      # Main Flask application
├── requirements_english_app.txt  # Python dependencies
├── config.py                    # Configuration template
├── GOOGLE_TRANSLATE_SETUP.md    # Google Translate setup guide
├── README_English_App.md        # This documentation
├── templates/                   # HTML templates
│   ├── base.html               # Base template with navigation
│   ├── index.html              # Home page
│   ├── add_text.html           # Text addition form
│   ├── read_texts.html         # Text browsing interface
│   ├── read_text.html          # Interactive reading interface
│   ├── vocabulary.html         # Vocabulary management
│   └── flashcards.html         # Flashcard learning system
└── english_learning.db         # SQLite database (created automatically)
```

## Browser Compatibility

- **Chrome**: 90+ (Recommended)
- **Firefox**: 88+
- **Safari**: 14+
- **Edge**: 90+
- **Mobile**: Responsive design for tablets and smartphones

## Performance Tips

1. **Text Size**: Keep individual texts under 10,000 words for optimal performance
2. **Vocabulary**: Large vocabularies (>1000 words) may slow down search/filter
3. **Browser**: Use modern browsers for best performance
4. **Database**: The SQLite database is lightweight and suitable for personal use
5. **Translation**: Google Translate API has rate limits (100 req/sec free tier)

## Troubleshooting

### Common Issues

**App won't start:**
- Check Python version (3.7+ required)
- Verify all dependencies are installed
- Check if port 5000 is available

**Database errors:**
- Delete `english_learning.db` to reset
- Ensure write permissions in the app directory

**Translation not working:**
- Check Google Translate API setup
- Verify API key is configured correctly
- Check browser console for JavaScript errors
- App will fall back to built-in dictionary

**Flashcards not loading:**
- Ensure you have vocabulary items saved
- Check browser console for errors

### Getting Help

1. **Check Console**: Open browser developer tools for error messages
2. **Verify Setup**: Ensure all files are in the correct locations
3. **Dependencies**: Confirm all Python packages are installed
4. **Permissions**: Check file and directory access permissions
5. **Translation Setup**: See [GOOGLE_TRANSLATE_SETUP.md](GOOGLE_TRANSLATE_SETUP.md)

## Future Enhancements

### Planned Features
- **User Authentication**: Multi-user support with accounts
- **Progress Analytics**: Detailed learning statistics and charts
- **Export Options**: Backup vocabulary and progress data
- **Mobile App**: Native mobile application
- **Social Features**: Share progress and compete with friends

### Integration Possibilities
- **Anki Integration**: Export to Anki for advanced spaced repetition
- **Language Learning APIs**: Connect to Duolingo, Memrise, etc.
- **E-book Support**: Import EPUB and PDF files
- **Audio Integration**: Text-to-speech and pronunciation guides
- **More Translation APIs**: DeepL, Microsoft Translator integration

## Contributing

This is a personal learning project, but suggestions and improvements are welcome:

1. **Feature Requests**: Suggest new learning features
2. **Bug Reports**: Report issues or unexpected behavior
3. **UI/UX**: Propose design improvements
4. **Code**: Submit pull requests for enhancements

## License

This project is created for educational purposes. Feel free to use, modify, and distribute as needed.

## Support

For questions or support:
- Check this README for common solutions
- Review the code comments for implementation details
- Test with different browsers and devices
- Verify your Python environment and dependencies
- **Translation Issues**: See [GOOGLE_TRANSLATE_SETUP.md](GOOGLE_TRANSLATE_SETUP.md)

---

**Happy Learning! 🎓📚🌍**

This English Learning App is designed to make language learning engaging, interactive, and effective through modern web technologies, proven learning methodologies, and professional translation services.
