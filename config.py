# Configuration file for English Learning App
# Copy this file to config_local.py and update with your actual API keys

# Google Translate API Configuration
# To get an API key:
# 1. Go to Google Cloud Console: https://console.cloud.google.com/
# 2. Create a new project or select existing one
# 3. Enable the Cloud Translation API
# 4. Create credentials (API key)
# 5. Copy the API key here

GOOGLE_TRANSLATE_API_KEY = 'your-google-translate-api-key-here'

# Alternative: Set as environment variable
# export GOOGLE_TRANSLATE_API_KEY="your-actual-api-key"

# Supported Languages for Translation
SUPPORTED_LANGUAGES = {
    'es': 'Spanish (Español)',
    'fr': 'French (Français)',
    'de': 'German (Deutsch)',
    'it': 'Italian (Italiano)',
    'pt': 'Portuguese (Português)',
    'ru': 'Russian (Русский)',
    'zh': 'Chinese (中文)',
    'ja': 'Japanese (日本語)',
    'ko': 'Korean (한국어)',
    'ar': 'Arabic (العربية)',
    'hi': 'Hindi (हिन्दी)',
    'tr': 'Turkish (Türkçe)',
    'pl': 'Polish (Polski)',
    'nl': 'Dutch (Nederlands)',
    'sv': 'Swedish (Svenska)',
    'da': 'Danish (Dansk)',
    'no': 'Norwegian (Norsk)',
    'fi': 'Finnish (Suomi)',
    'el': 'Greek (Ελληνικά)',
    'he': 'Hebrew (עברית)',
    'th': 'Thai (ไทย)',
    'vi': 'Vietnamese (Tiếng Việt)',
    'id': 'Indonesian (Bahasa Indonesia)',
    'ms': 'Malay (Bahasa Melayu)',
    'tl': 'Filipino (Tagalog)',
    'bn': 'Bengali (বাংলা)',
    'ur': 'Urdu (اردو)',
    'fa': 'Persian (فارسی)',
    'am': 'Amharic (አማርኛ)',
    'sw': 'Swahili (Kiswahili)',
    'zu': 'Zulu (isiZulu)',
    'af': 'Afrikaans (Afrikaans)',
    'sq': 'Albanian (Shqip)',
    'hy': 'Armenian (Հայերեն)',
    'az': 'Azerbaijani (Azərbaycan)',
    'eu': 'Basque (Euskara)',
    'be': 'Belarusian (Беларуская)',
    'bs': 'Bosnian (Bosanski)',
    'bg': 'Bulgarian (Български)',
    'ca': 'Catalan (Català)',
    'hr': 'Croatian (Hrvatski)',
    'cs': 'Czech (Čeština)',
    'et': 'Estonian (Eesti)',
    'ga': 'Irish (Gaeilge)',
    'ka': 'Georgian (ქართული)',
    'gu': 'Gujarati (ગુજરાતી)',
    'is': 'Icelandic (Íslenska)',
    'kn': 'Kannada (ಕನ್ನಡ)',
    'kk': 'Kazakh (Қазақ)',
    'km': 'Khmer (ខ្មែរ)',
    'ky': 'Kyrgyz (Кыргызча)',
    'lo': 'Lao (ລາວ)',
    'lv': 'Latvian (Latviešu)',
    'lt': 'Lithuanian (Lietuvių)',
    'mk': 'Macedonian (Македонски)',
    'ml': 'Malayalam (മലയാളം)',
    'mt': 'Maltese (Malti)',
    'mi': 'Maori (Māori)',
    'mr': 'Marathi (मराठी)',
    'mn': 'Mongolian (Монгол)',
    'ne': 'Nepali (नेपाली)',
    'or': 'Odia (ଓଡ଼ିଆ)',
    'ps': 'Pashto (پښتو)',
    'pa': 'Punjabi (ਪੰਜਾਬੀ)',
    'ro': 'Romanian (Română)',
    'si': 'Sinhala (සිංහල)',
    'sk': 'Slovak (Slovenčina)',
    'sl': 'Slovenian (Slovenščina)',
    'so': 'Somali (Soomaali)',
    'ta': 'Tamil (தமிழ்)',
    'te': 'Telugu (తెలుగు)',
    'uk': 'Ukrainian (Українська)',
    'cy': 'Welsh (Cymraeg)',
    'xh': 'Xhosa (isiXhosa)',
    'yi': 'Yiddish (יידיש)',
    'yo': 'Yoruba (Yorùbá)'
}

# App Configuration
APP_NAME = 'English Learning App'
APP_VERSION = '1.0.0'
DEBUG = True
HOST = '0.0.0.0'
PORT = 5000

# Database Configuration
DATABASE_NAME = 'english_learning.db'

# Security Configuration
SECRET_KEY = 'your-secret-key-here'  # Change this in production

# Rate Limiting (for Google Translate API)
MAX_TRANSLATIONS_PER_MINUTE = 60  # Google Translate free tier limit
MAX_TRANSLATIONS_PER_DAY = 500000  # Google Translate free tier limit

# Cache Configuration
ENABLE_TRANSLATION_CACHE = True
CACHE_DURATION_HOURS = 24  # Cache translations for 24 hours

# Logging Configuration
LOG_LEVEL = 'INFO'
LOG_FILE = 'app.log'
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
