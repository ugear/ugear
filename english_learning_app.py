from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import json
import os
from datetime import datetime
import sqlite3
import requests
import re

# Try to import local config, fall back to default config
try:
    from config_local import *
except ImportError:
    try:
        from config import *
    except ImportError:
        # Default fallback configuration
        GOOGLE_TRANSLATE_API_KEY = os.environ.get('GOOGLE_TRANSLATE_API_KEY', 'your-api-key-here')
        GOOGLE_TRANSLATE_URL = 'https://translation.googleapis.com/language/translate/v2'
        SECRET_KEY = 'your-secret-key-here'
        DEBUG = True
        HOST = '0.0.0.0'
        PORT = 5000

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Google Translate API configuration
GOOGLE_TRANSLATE_URL = 'https://translation.googleapis.com/language/translate/v2'

# -----------------------
# UI Translations (i18n)
# -----------------------

UI_TRANSLATIONS = {
    'en': {
        'app_title': 'English Learning App',
        'home': 'Home',
        'add_text': 'Add Text',
        'read_texts': 'Read Texts',
        'vocabulary': 'Vocabulary',
        'flashcards': 'Flashcards',
        'settings': 'Settings',
        'user_language_settings': 'User Language Settings',
        'known_language': 'Language You Know',
        'learning_language': 'Language You Are Learning',
        'known_language_help': 'This is your native or comfortable language. Word translations will be shown in this language.',
        'learning_language_help': 'All texts will be automatically translated into this language for reading practice.',
        'update_language': 'Update Language',
        'back': 'Back',
        'translation_panel': 'Translation Panel',
        'select_text_to_translate_title': 'Select Text to Translate',
        'select_text_to_translate_help': 'Click on words or select phrases to see translations and add them to your vocabulary.',
        'selected_text': 'Selected Text',
        'add_to_vocabulary': 'Add to Vocabulary',
        'success': 'Success!',
        'view_vocabulary': 'View Vocabulary',
        'auto_translated_subheading': 'Auto-translated to your learning language',
    },
    'es': {
        'app_title': 'Aplicación de Aprendizaje de Inglés',
        'home': 'Inicio',
        'add_text': 'Agregar Texto',
        'read_texts': 'Leer Textos',
        'vocabulary': 'Vocabulario',
        'flashcards': 'Tarjetas',
        'settings': 'Configuración',
        'user_language_settings': 'Configuración de Idioma del Usuario',
        'known_language': 'Idioma que Conozco',
        'learning_language': 'Idioma que Estoy Aprendiendo',
        'known_language_help': 'Este es tu idioma nativo o cómodo. Las traducciones de palabras se mostrarán en este idioma.',
        'learning_language_help': 'Todos los textos se traducirán automáticamente a este idioma para la lectura.',
        'update_language': 'Actualizar Idioma',
        'back': 'Atrás',
        'translation_panel': 'Panel de Traducción',
        'select_text_to_translate_title': 'Selecciona texto para traducir',
        'select_text_to_translate_help': 'Haz clic en palabras o selecciona frases para ver traducciones y agregarlas a tu vocabulario.',
        'selected_text': 'Texto Seleccionado',
        'add_to_vocabulary': 'Agregar al Vocabulario',
        'success': '¡Éxito!',
        'view_vocabulary': 'Ver Vocabulario',
        'auto_translated_subheading': 'Traducido automáticamente a tu idioma de aprendizaje',
    },
    'ru': {
        'app_title': 'Приложение для изучения английского',
        'home': 'Главная',
        'add_text': 'Добавить текст',
        'read_texts': 'Чтение текстов',
        'vocabulary': 'Словарь',
        'flashcards': 'Флэш-карты',
        'settings': 'Настройки',
        'user_language_settings': 'Языковые настройки пользователя',
        'known_language': 'Язык, который я знаю',
        'learning_language': 'Язык, который я изучаю',
        'known_language_help': 'Это ваш родной или удобный язык. Переводы слов будут показываться на этом языке.',
        'learning_language_help': 'Все тексты будут автоматически переводиться на этот язык для практики чтения.',
        'update_language': 'Обновить язык',
        'back': 'Назад',
        'translation_panel': 'Окно перевода',
        'select_text_to_translate_title': 'Выберите текст для перевода',
        'select_text_to_translate_help': 'Кликайте по словам или выделяйте фразы, чтобы увидеть перевод и добавить их в словарь.',
        'selected_text': 'Выбранный текст',
        'add_to_vocabulary': 'Добавить в словарь',
        'success': 'Успешно!',
        'view_vocabulary': 'Перейти к словарю',
        'auto_translated_subheading': 'Автоматически переведено на язык обучения',
    }
}

def get_ui_text(key: str, lang: str) -> str:
    fallback = UI_TRANSLATIONS.get('en', {})
    by_lang = UI_TRANSLATIONS.get(lang, {})
    return by_lang.get(key, fallback.get(key, key))

@app.context_processor
def inject_i18n():
    known_language = session.get('known_language', 'en')
    return {
        't': lambda key: get_ui_text(key, known_language),
        'current_lang': known_language
    }

# Language detection patterns
LANGUAGE_PATTERNS = {
    'en': {
        'name': 'English',
        'patterns': [r'\b(the|and|or|but|in|on|at|to|for|of|with|by)\b', r'\b(is|are|was|were|have|has|had|will|would|could|should)\b'],
        'chars': 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    },
    'es': {
        'name': 'Spanish',
        'patterns': [r'\b(el|la|los|las|de|del|con|por|para|sin|sobre|entre|hacia|desde)\b', r'\b(es|son|era|eran|tiene|tienen|había|habían)\b'],
        'chars': 'áéíóúñüÁÉÍÓÚÑÜabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    },
    'fr': {
        'name': 'French',
        'patterns': [r'\b(le|la|les|de|du|des|avec|pour|sans|sur|sous|entre|vers|depuis)\b', r'\b(est|sont|était|étaient|a|ont|avait|avaient)\b'],
        'chars': 'àâäéèêëïîôöùûüÿçÀÂÄÉÈÊËÏÎÔÖÙÛÜŸÇabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    },
    'de': {
        'name': 'German',
        'patterns': [r'\b(der|die|das|den|dem|des|mit|für|ohne|auf|unter|zwischen|nach|von)\b', r'\b(ist|sind|war|waren|hat|haben|hatte|hatten)\b'],
        'chars': 'äöüßÄÖÜabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    },
    'ru': {
        'name': 'Russian',
        'patterns': [r'\b(и|в|на|с|по|для|от|до|из|за|под|над|между|через)\b', r'\b(есть|был|была|были|имеет|имеют|было)\b'],
        'chars': 'абвгдеёжзийклмнопрстуфхцчшщъыьэюяАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
    },
    'zh': {
        'name': 'Chinese',
        'patterns': [r'[\u4e00-\u9fff]', r'[\u3400-\u4dbf]'],
        'chars': '的一是在不了有和人这中大为上个国我以要他时来用们生到作地于出就分对成会可主发年动同工也能下过子说产种面而方后多定行学法所民得经十三之进着等部度家电力里如水化高自二理起小物现实加量都两体制机当使点从业本去把性好应开它合还因由其些然前外天政四日那社义事平形相全表间样与关各重新线内数正心反你明看原又么利比或但质气第向道命此变条只没结解问意建月公无系军很情者最立代想已通并提直题党程展五果料象员革位入常文总次品式活设及管特件长求老头基资边流路级少图山统接知较将组见计别她手角期根论运农指几九区强放决西被干做必战先回则任取据处队南给色光门即保治北造百规热领七海口东导器压志世金增争济阶油思术极交受联什认六共权收证改清己美再采转更单风切打白教速花带安场身车例真务具万每目至达走积示议声报斗完类八离华名确才科张信马节话米整空元况今集温传土许步群广石记需段研界拉林律叫且究观越织装影算低持音众书布复容儿须际商非验连断深难近矿千周委素技备半办青省列习响约支般史感劳便团往酸历市克深除著段继师举曲春元超负砂封换太模贫减阳扬江析亩木言球朝医校古呢稻宋听唯输滑站另卫字鼓刚写刘微略范供阿块某功套友限项余倒卷创律雨让母父应慢识床亚族苦火包兴亮海讲型料阿包房助半城皮助兴'
    },
    'ja': {
        'name': 'Japanese',
        'patterns': [r'[\u3040-\u309f]', r'[\u30a0-\u30ff]', r'[\u4e00-\u9fff]'],
        'chars': 'あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんアイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン'
    },
    'ko': {
        'name': 'Korean',
        'patterns': [r'[\uac00-\ud7af]', r'[\u1100-\u11ff]'],
        'chars': '가나다라마바사아자차카타파하거너더러머버서어저처커터퍼헤기니디리미비시이지치키티피히구누두루무부수우주추쿠투푸후그느드르므브스으즈츠크트프흐'
    },
    'it': {
        'name': 'Italian',
        'patterns': [r'\b(il|la|lo|i|gli|le|di|del|della|dell\'|dei|delle|con|per|senza|su|sotto|tra|verso|da)\b', r'\b(è|sono|era|erano|ha|hanno|aveva|avevano)\b'],
        'chars': 'àèéìíîòóùÀÈÉÌÍÎÒÓÙabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    },
    'pt': {
        'name': 'Portuguese',
        'patterns': [r'\b(o|a|os|as|de|do|da|dos|das|com|para|sem|sobre|sob|entre|para|por|sem|contra|desde)\b', r'\b(é|são|era|eram|tem|têm|tinha|tinham)\b'],
        'chars': 'áâãàçéêíóôõúÁÂÃÀÇÉÊÍÓÔÕÚabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    }
}

def detect_language(text):
    """Detect the language of the given text using pattern matching."""
    if not text or len(text.strip()) < 10:
        return 'en'  # Default to English for very short texts
    
    text_lower = text.lower()
    scores = {}
    
    for lang_code, lang_info in LANGUAGE_PATTERNS.items():
        score = 0
        # Check for language-specific patterns
        for pattern in lang_info['patterns']:
            matches = len(re.findall(pattern, text_lower))
            score += matches * 2  # Pattern matches are weighted higher
        
        # Check for language-specific characters
        char_score = sum(1 for char in text if char in lang_info['chars'])
        score += char_score * 0.1
        
        scores[lang_code] = score
    
    # Return the language with the highest score
    if scores:
        detected_lang = max(scores, key=scores.get)
        # Only return detected language if score is significant
        if scores[detected_lang] > 1:
            return detected_lang
    
    return 'en'  # Default to English

# Database initialization
def init_db():
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    
    # Check if language column exists, add if not
    cursor.execute("PRAGMA table_info(texts)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'language' not in columns:
        cursor.execute('ALTER TABLE texts ADD COLUMN language TEXT DEFAULT "en"')
    
    # Create texts table (if it doesn't exist)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS texts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            language TEXT DEFAULT "en",
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create vocabulary table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word_or_phrase TEXT NOT NULL,
            translation TEXT NOT NULL,
            notes TEXT,
            difficulty INTEGER DEFAULT 1,
            last_reviewed TIMESTAMP,
            next_review TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create flashcard_reviews table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS flashcard_reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vocabulary_id INTEGER,
            reviewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (vocabulary_id) REFERENCES vocabulary (id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on app startup
init_db()

@app.route('/')
def index():
    return render_template('index.html')

# -----------------------
# Language settings
# -----------------------

SUPPORTED_LANGUAGES = globals().get('SUPPORTED_LANGUAGES', {
    'en': 'English',
    'es': 'Spanish (Español)',
    'fr': 'French (Français)',
    'de': 'German (Deutsch)',
    'ru': 'Russian (Русский)',
    'zh': 'Chinese (中文)',
    'ja': 'Japanese (日本語)',
    'ko': 'Korean (한국어)',
    'it': 'Italian (Italiano)',
    'pt': 'Portuguese (Português)'
})
# Ensure English is always available in the selector
if 'en' not in SUPPORTED_LANGUAGES:
    SUPPORTED_LANGUAGES['en'] = 'English'

def get_user_languages():
    """Return (known_language, learning_language) from session with sensible defaults."""
    known_language = session.get('known_language', 'en')
    learning_language = session.get('learning_language', 'en')
    return known_language, learning_language

@app.route('/settings', methods=['GET', 'POST'])
def settings():
    if request.method == 'POST':
        data = request.get_json(silent=True) or request.form
        known_language = data.get('known_language')
        learning_language = data.get('learning_language')
        if known_language in SUPPORTED_LANGUAGES:
            session['known_language'] = known_language
        if learning_language in SUPPORTED_LANGUAGES:
            session['learning_language'] = learning_language
        if request.is_json:
            return jsonify({'success': True})
        return redirect(url_for('settings'))
    
    known_language, learning_language = get_user_languages()
    return render_template('settings.html', 
                           supported_languages=SUPPORTED_LANGUAGES,
                           known_language=known_language,
                           learning_language=learning_language)

@app.route('/add_text', methods=['GET', 'POST'])
def add_text():
    if request.method == 'POST':
        data = request.get_json()
        title = data.get('title')
        content = data.get('content')
        
        # Detect language automatically
        detected_language = detect_language(content)
        
        conn = sqlite3.connect('english_learning.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO texts (title, content, language) VALUES (?, ?, ?)', 
                      (title, content, detected_language))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True, 
            'message': 'Text added successfully',
            'detected_language': detected_language,
            'language_name': LANGUAGE_PATTERNS.get(detected_language, {}).get('name', 'Unknown')
        })
    
    return render_template('add_text.html')

@app.route('/read_texts')
def read_texts():
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, language, created_at FROM texts ORDER BY created_at DESC')
    texts = cursor.fetchall()
    conn.close()
    
    # Group texts by language
    texts_by_language = {}
    for text in texts:
        lang = text[2] or 'en'  # Default to English if no language detected
        if lang not in texts_by_language:
            texts_by_language[lang] = []
        texts_by_language[lang].append({
            'id': text[0],
            'title': text[1],
            'language': lang,
            'created_at': text[3]
        })
    
    return render_template('read_texts.html', 
                         texts_by_language=texts_by_language,
                         language_patterns=LANGUAGE_PATTERNS)

@app.route('/read_text/<int:text_id>')
def read_text(text_id):
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM texts WHERE id = ?', (text_id,))
    text = cursor.fetchone()
    conn.close()
    
    if text:
        # Auto-translate full text into user's learning language
        _, learning_language = get_user_languages()
        translated_content = translate_full_text(text[2], learning_language)
        return render_template('read_text.html', 
                             text=text, 
                             translated_content=translated_content,
                             known_language=get_user_languages()[0],
                             learning_language=learning_language,
                             text_language=text[3] if len(text) > 3 else 'en',
                             language_patterns=LANGUAGE_PATTERNS)
    else:
        return "Text not found", 404

@app.route('/vocabulary')
def vocabulary():
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM vocabulary ORDER BY created_at DESC')
    vocabulary_items = cursor.fetchall()
    conn.close()
    
    return render_template('vocabulary.html', vocabulary_items=vocabulary_items)

@app.route('/add_vocabulary', methods=['POST'])
def add_vocabulary():
    data = request.get_json()
    word_or_phrase = data.get('word_or_phrase')
    translation = data.get('translation')
    notes = data.get('notes', '')
    
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO vocabulary (word_or_phrase, translation, notes) VALUES (?, ?, ?)', 
                   (word_or_phrase, translation, notes))
    conn.commit()
    new_id = cursor.lastrowid
    cursor.execute('SELECT * FROM vocabulary WHERE id = ?', (new_id,))
    item = cursor.fetchone()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Vocabulary added successfully', 'item': {
        'id': item[0], 'word_or_phrase': item[1], 'translation': item[2], 'notes': item[3], 'difficulty': item[4], 'created_at': item[7] if len(item) > 7 else None
    }})

# -------- Vocabulary API (list/update/delete)
@app.route('/api/vocabulary', methods=['GET'])
def api_list_vocabulary():
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, word_or_phrase, translation, notes, difficulty, created_at FROM vocabulary ORDER BY created_at DESC')
    rows = cursor.fetchall()
    conn.close()
    items = [{
        'id': r[0], 'word_or_phrase': r[1], 'translation': r[2], 'notes': r[3], 'difficulty': r[4], 'created_at': r[5]
    } for r in rows]
    return jsonify({'success': True, 'items': items})

@app.route('/api/vocabulary/<int:item_id>', methods=['PUT'])
def api_update_vocabulary(item_id: int):
    data = request.get_json()
    fields = []
    values = []
    if 'word_or_phrase' in data:
        fields.append('word_or_phrase = ?')
        values.append(data['word_or_phrase'])
    if 'translation' in data:
        fields.append('translation = ?')
        values.append(data['translation'])
    if 'notes' in data:
        fields.append('notes = ?')
        values.append(data['notes'])
    if 'difficulty' in data:
        fields.append('difficulty = ?')
        values.append(int(data['difficulty']))
    if not fields:
        return jsonify({'success': False, 'message': 'No fields to update'}), 400
    values.append(item_id)
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute(f'UPDATE vocabulary SET {", ".join(fields)} WHERE id = ?', values)
    conn.commit()
    cursor.execute('SELECT id, word_or_phrase, translation, notes, difficulty, created_at FROM vocabulary WHERE id = ?', (item_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return jsonify({'success': False, 'message': 'Item not found'}), 404
    item = {'id': row[0], 'word_or_phrase': row[1], 'translation': row[2], 'notes': row[3], 'difficulty': row[4], 'created_at': row[5]}
    return jsonify({'success': True, 'item': item})

@app.route('/api/vocabulary/<int:item_id>', methods=['DELETE'])
def api_delete_vocabulary(item_id: int):
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM vocabulary WHERE id = ?', (item_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()
    if deleted == 0:
        return jsonify({'success': False, 'message': 'Item not found'}), 404
    return jsonify({'success': True})

@app.route('/flashcards')
def flashcards():
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM vocabulary ORDER BY RANDOM() LIMIT 10')
    flashcards = cursor.fetchall()
    conn.close()
    
    return render_template('flashcards.html', flashcards=flashcards)

@app.route('/review_flashcard', methods=['POST'])
def review_flashcard():
    data = request.get_json()
    vocabulary_id = data.get('vocabulary_id')
    result = data.get('result')  # 'correct', 'incorrect', 'hard'
    
    conn = sqlite3.connect('english_learning.db')
    cursor = conn.cursor()
    
    # Add review record
    cursor.execute('INSERT INTO flashcard_reviews (vocabulary_id, result) VALUES (?, ?)', 
                   (vocabulary_id, result))
    
    # Update vocabulary difficulty and next review
    if result == 'correct':
        cursor.execute('UPDATE vocabulary SET difficulty = MAX(1, difficulty - 1) WHERE id = ?', (vocabulary_id,))
    elif result == 'hard':
        cursor.execute('UPDATE vocabulary SET difficulty = MIN(5, difficulty + 1) WHERE id = ?', (vocabulary_id,))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/translate', methods=['POST'])
def translate():
    data = request.get_json()
    text = data.get('text', '')
    # Default target for word/phrase lookups is user's known language
    default_known = get_user_languages()[0]
    target_language = data.get('target_language', default_known)
    
    if not text:
        return jsonify({
            'original': text,
            'translation': 'No text provided',
            'language': 'Unknown'
        })
    
    try:
        # Use Google Translate API
        if GOOGLE_TRANSLATE_API_KEY and GOOGLE_TRANSLATE_API_KEY != 'your-api-key-here':
            # Real Google Translate API call
            params = {
                'q': text,
                'target': target_language,
                'key': GOOGLE_TRANSLATE_API_KEY
            }
            
            response = requests.get(GOOGLE_TRANSLATE_URL, params=params)
            
            if response.status_code == 200:
                result = response.json()
                if 'data' in result and 'translations' in result['data']:
                    translation = result['data']['translations'][0]['translatedText']
                    detected_language = result['data']['translations'][0].get('detectedSourceLanguage', 'en')
                    
                    return jsonify({
                        'original': text,
                        'translation': translation,
                        'language': get_language_name(detected_language),
                        'target_language': get_language_name(target_language)
                    })
            
            # Fallback to mock translations if API fails
            return jsonify(get_mock_translation(text, target_language))
            
        else:
            # Use mock translations if no API key is configured
            return jsonify(get_mock_translation(text, target_language))
            
    except Exception as e:
        print(f"Translation error: {e}")
        # Fallback to mock translations
        return jsonify(get_mock_translation(text, target_language))

def get_mock_translation(text, target_language):
    """Fallback mock translations for common words"""
    mock_translations = {
        'es': {  # Spanish
            'hello': 'hola',
            'world': 'mundo',
            'good': 'bueno',
            'morning': 'mañana',
            'night': 'noche',
            'book': 'libro',
            'read': 'leer',
            'write': 'escribir',
            'learn': 'aprender',
            'study': 'estudiar',
            'computer': 'computadora',
            'language': 'idioma',
            'english': 'inglés',
            'spanish': 'español',
            'french': 'francés',
            'german': 'alemán',
            'italian': 'italiano',
            'portuguese': 'portugués',
            'russian': 'ruso',
            'chinese': 'chino',
            'japanese': 'japonés',
            'korean': 'coreano',
            'arabic': 'árabe',
            'time': 'tiempo',
            'day': 'día',
            'month': 'mes',
            'year': 'año',
            'water': 'agua',
            'food': 'comida',
            'house': 'casa',
            'car': 'coche',
            'work': 'trabajo',
            'school': 'escuela',
            'university': 'universidad',
            'friend': 'amigo',
            'family': 'familia',
            'love': 'amor',
            'life': 'vida',
            'music': 'música',
            'art': 'arte',
            'science': 'ciencia',
            'history': 'historia',
            'math': 'matemáticas',
            'technology': 'tecnología',
            'internet': 'internet',
            'phone': 'teléfono',
            'money': 'dinero',
            'business': 'negocio',
            'government': 'gobierno',
            'country': 'país',
            'city': 'ciudad',
            'street': 'calle',
            'park': 'parque',
            'beach': 'playa',
            'mountain': 'montaña',
            'river': 'río',
            'ocean': 'océano',
            'sun': 'sol',
            'moon': 'luna',
            'star': 'estrella',
            'cloud': 'nube',
            'rain': 'lluvia',
            'snow': 'nieve',
            'hot': 'caliente',
            'cold': 'frío',
            'big': 'grande',
            'small': 'pequeño',
            'new': 'nuevo',
            'old': 'viejo',
            'good': 'bueno',
            'bad': 'malo',
            'beautiful': 'hermoso',
            'ugly': 'feo',
            'happy': 'feliz',
            'sad': 'triste',
            'angry': 'enojado',
            'tired': 'cansado',
            'hungry': 'hambriento',
            'thirsty': 'sediento',
            'sleepy': 'soñoliento',
            'excited': 'emocionado',
            'nervous': 'nervioso',
            'calm': 'tranquilo',
            'busy': 'ocupado',
            'free': 'libre',
            'easy': 'fácil',
            'difficult': 'difícil',
            'important': 'importante',
            'interesting': 'interesante',
            'boring': 'aburrido',
            'funny': 'gracioso',
            'serious': 'serio',
            'strange': 'extraño',
            'normal': 'normal',
            'special': 'especial',
            'common': 'común',
            'rare': 'raro',
            'expensive': 'caro',
            'cheap': 'barato',
            'rich': 'rico',
            'poor': 'pobre',
            'strong': 'fuerte',
            'weak': 'débil',
            'fast': 'rápido',
            'slow': 'lento',
            'early': 'temprano',
            'late': 'tarde',
            'now': 'ahora',
            'then': 'entonces',
            'always': 'siempre',
            'never': 'nunca',
            'sometimes': 'a veces',
            'often': 'a menudo',
            'rarely': 'raramente',
            'usually': 'usualmente',
            'maybe': 'tal vez',
            'probably': 'probablemente',
            'definitely': 'definitivamente',
            'certainly': 'ciertamente',
            'obviously': 'obviamente',
            'clearly': 'claramente',
            'exactly': 'exactamente',
            'almost': 'casi',
            'nearly': 'casi',
            'about': 'aproximadamente',
            'around': 'alrededor de',
            'between': 'entre',
            'among': 'entre',
            'inside': 'dentro de',
            'outside': 'fuera de',
            'above': 'arriba de',
            'below': 'abajo de',
            'behind': 'detrás de',
            'in front of': 'delante de',
            'next to': 'al lado de',
            'near': 'cerca de',
            'far from': 'lejos de',
            'up': 'arriba',
            'down': 'abajo',
            'left': 'izquierda',
            'right': 'derecha',
            'forward': 'adelante',
            'backward': 'hacia atrás',
            'here': 'aquí',
            'there': 'allí',
            'everywhere': 'en todas partes',
            'nowhere': 'en ninguna parte',
            'somewhere': 'en algún lugar',
            'anywhere': 'en cualquier lugar',
            'everyone': 'todos',
            'no one': 'nadie',
            'someone': 'alguien',
            'anyone': 'cualquiera',
            'everything': 'todo',
            'nothing': 'nada',
            'something': 'algo',
            'anything': 'cualquier cosa'
        },
        'fr': {  # French
            'hello': 'bonjour',
            'world': 'monde',
            'good': 'bon',
            'morning': 'matin',
            'night': 'nuit',
            'book': 'livre',
            'read': 'lire',
            'write': 'écrire',
            'learn': 'apprendre',
            'study': 'étudier'
        },
        'de': {  # German
            'hello': 'hallo',
            'world': 'welt',
            'good': 'gut',
            'morning': 'morgen',
            'night': 'nacht',
            'book': 'buch',
            'read': 'lesen',
            'write': 'schreiben',
            'learn': 'lernen',
            'study': 'studieren'
        }
    }
    
    # Get translations for the target language
    translations = mock_translations.get(target_language, mock_translations['es'])
    
    # Try to find exact match first
    translation = translations.get(text.lower(), None)
    
    if translation:
        return {
            'original': text,
            'translation': translation,
            'language': get_language_name(target_language),
            'target_language': get_language_name(target_language)
        }
    
    # If no exact match, try to find partial matches
    for key, value in translations.items():
        if key in text.lower() or text.lower() in key:
            return {
                'original': text,
                'translation': f"[Partial: {value}]",
                'language': get_language_name(target_language),
                'target_language': get_language_name(target_language)
            }
    
    # Default fallback
    return {
        'original': text,
        'translation': f"[Translation for: {text}]",
        'language': get_language_name(target_language),
        'target_language': get_language_name(target_language)
    }

def get_language_name(language_code):
    """Convert language codes to readable names"""
    language_names = {
        'en': 'English',
        'es': 'Spanish',
        'fr': 'French',
        'de': 'German',
        'it': 'Italian',
        'pt': 'Portuguese',
        'ru': 'Russian',
        'zh': 'Chinese',
        'ja': 'Japanese',
        'ko': 'Korean',
        'ar': 'Arabic'
    }
    return language_names.get(language_code, language_code.upper())

# -----------------------
# Helpers
# -----------------------

def translate_full_text(text: str, target_language: str) -> str:
    """Translate full text to target language using Google Translate API if available.
    Falls back to returning original text if translation not available."""
    if not text or not target_language:
        return text
    try:
        if GOOGLE_TRANSLATE_API_KEY and GOOGLE_TRANSLATE_API_KEY != 'your-api-key-here':
            params = {
                'q': text,
                'target': target_language,
                'key': GOOGLE_TRANSLATE_API_KEY
            }
            response = requests.get(GOOGLE_TRANSLATE_URL, params=params)
            if response.status_code == 200:
                result = response.json()
                if 'data' in result and 'translations' in result['data']:
                    return result['data']['translations'][0]['translatedText']
        # Fallback: if no API or failure, return original text
        return text
    except Exception as e:
        print(f"Full text translation error: {e}")
        return text

if __name__ == '__main__':
    app.run(debug=DEBUG, host=HOST, port=PORT)
