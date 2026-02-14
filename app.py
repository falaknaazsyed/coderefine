import streamlit as st
import json
import os
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv
import hashlib

# Load environment variables
load_dotenv()

# Initialize Groq client
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# File paths for JSON storage
USERS_FILE = "users.json"
HISTORY_FILE = "analysis_history.json"

# Supported programming languages
LANGUAGES = [
    "Python", "JavaScript", "Java", "C++", "C#", "Go", "Rust", 
    "PHP", "Ruby", "Swift", "Kotlin", "TypeScript", "HTML/CSS",
    "SQL", "R", "Scala", "Perl", "Dart", "Other"
]

# UI Language translations
TRANSLATIONS = {
    "English": {
        "app_title": "CodeRefine",
        "tagline": "AI-Powered Code Review & Optimization",
        "home": "Home",
        "login": "Login",
        "signup": "Sign Up",
        "logout": "Logout",
        "dashboard": "Dashboard",
        "history": "History",
        "welcome": "Welcome to CodeRefine",
        "description": "Transform your code with AI-powered analysis, optimization, and security insights.",
        "feature1": "🔍 Code Review",
        "feature1_desc": "Detect bugs, logic errors, and bad practices",
        "feature2": "⚡ Performance Optimization",
        "feature2_desc": "Improve performance, memory usage, and time complexity",
        "feature3": "🔒 Security Analysis",
        "feature3_desc": "Identify potential security vulnerabilities",
        "feature4": "♻️ Code Refactoring",
        "feature4_desc": "Generate improved, optimized code versions",
        "get_started": "Get Started",
        "username": "Username",
        "password": "Password",
        "login_button": "Login",
        "signup_button": "Create Account",
        "paste_code": "Paste Your Code",
        "upload_file": "Or Upload a File",
        "select_language": "Select Programming Language",
        "analyze_button": "🚀 Analyze Code",
        "analyzing": "Analyzing your code...",
        "results": "Analysis Results",
        "errors_warnings": "🐛 Errors & Warnings",
        "optimizations": "⚡ Optimization Suggestions",
        "security": "🔒 Security Vulnerabilities",
        "refactored": "♻️ Refactored Code",
        "no_history": "No analysis history yet.",
        "analysis_date": "Analysis Date",
        "view_details": "View Details",
    },
    "Spanish": {
        "app_title": "CodeRefine",
        "tagline": "Revisión y Optimización de Código con IA",
        "home": "Inicio",
        "login": "Iniciar Sesión",
        "signup": "Registrarse",
        "logout": "Cerrar Sesión",
        "dashboard": "Panel",
        "history": "Historial",
        "welcome": "Bienvenido a CodeRefine",
        "description": "Transforma tu código con análisis, optimización e información de seguridad impulsados por IA.",
        "feature1": "🔍 Revisión de Código",
        "feature1_desc": "Detecta errores, errores lógicos y malas prácticas",
        "feature2": "⚡ Optimización de Rendimiento",
        "feature2_desc": "Mejora el rendimiento, uso de memoria y complejidad temporal",
        "feature3": "🔒 Análisis de Seguridad",
        "feature3_desc": "Identifica posibles vulnerabilidades de seguridad",
        "feature4": "♻️ Refactorización de Código",
        "feature4_desc": "Genera versiones de código mejoradas y optimizadas",
        "get_started": "Comenzar",
        "username": "Usuario",
        "password": "Contraseña",
        "login_button": "Iniciar Sesión",
        "signup_button": "Crear Cuenta",
        "paste_code": "Pega tu Código",
        "upload_file": "O Sube un Archivo",
        "select_language": "Selecciona el Lenguaje de Programación",
        "analyze_button": "🚀 Analizar Código",
        "analyzing": "Analizando tu código...",
        "results": "Resultados del Análisis",
        "errors_warnings": "🐛 Errores y Advertencias",
        "optimizations": "⚡ Sugerencias de Optimización",
        "security": "🔒 Vulnerabilidades de Seguridad",
        "refactored": "♻️ Código Refactorizado",
        "no_history": "Aún no hay historial de análisis.",
        "analysis_date": "Fecha de Análisis",
        "view_details": "Ver Detalles",
    },
    "French": {
        "app_title": "CodeRefine",
        "tagline": "Révision et Optimisation de Code par IA",
        "home": "Accueil",
        "login": "Connexion",
        "signup": "S'inscrire",
        "logout": "Déconnexion",
        "dashboard": "Tableau de Bord",
        "history": "Historique",
        "welcome": "Bienvenue sur CodeRefine",
        "description": "Transformez votre code avec l'analyse, l'optimisation et les informations de sécurité alimentées par l'IA.",
        "feature1": "🔍 Révision de Code",
        "feature1_desc": "Détecte les bugs, erreurs logiques et mauvaises pratiques",
        "feature2": "⚡ Optimisation des Performances",
        "feature2_desc": "Améliore les performances, l'utilisation de la mémoire et la complexité temporelle",
        "feature3": "🔒 Analyse de Sécurité",
        "feature3_desc": "Identifie les vulnérabilités de sécurité potentielles",
        "feature4": "♻️ Refactorisation de Code",
        "feature4_desc": "Génère des versions de code améliorées et optimisées",
        "get_started": "Commencer",
        "username": "Nom d'utilisateur",
        "password": "Mot de passe",
        "login_button": "Connexion",
        "signup_button": "Créer un Compte",
        "paste_code": "Collez Votre Code",
        "upload_file": "Ou Téléchargez un Fichier",
        "select_language": "Sélectionnez le Langage de Programmation",
        "analyze_button": "🚀 Analyser le Code",
        "analyzing": "Analyse de votre code...",
        "results": "Résultats de l'Analyse",
        "errors_warnings": "🐛 Erreurs et Avertissements",
        "optimizations": "⚡ Suggestions d'Optimisation",
        "security": "🔒 Vulnérabilités de Sécurité",
        "refactored": "♻️ Code Refactorisé",
        "no_history": "Pas encore d'historique d'analyse.",
        "analysis_date": "Date d'Analyse",
        "view_details": "Voir les Détails",
    },
    "German": {
        "app_title": "CodeRefine",
        "tagline": "KI-gestützte Code-Überprüfung & Optimierung",
        "home": "Startseite",
        "login": "Anmelden",
        "signup": "Registrieren",
        "logout": "Abmelden",
        "dashboard": "Dashboard",
        "history": "Verlauf",
        "welcome": "Willkommen bei CodeRefine",
        "description": "Transformieren Sie Ihren Code mit KI-gestützter Analyse, Optimierung und Sicherheitseinblicken.",
        "feature1": "🔍 Code-Überprüfung",
        "feature1_desc": "Erkennt Bugs, Logikfehler und schlechte Praktiken",
        "feature2": "⚡ Leistungsoptimierung",
        "feature2_desc": "Verbessert Leistung, Speichernutzung und Zeitkomplexität",
        "feature3": "🔒 Sicherheitsanalyse",
        "feature3_desc": "Identifiziert potenzielle Sicherheitslücken",
        "feature4": "♻️ Code-Refactoring",
        "feature4_desc": "Generiert verbesserte, optimierte Code-Versionen",
        "get_started": "Loslegen",
        "username": "Benutzername",
        "password": "Passwort",
        "login_button": "Anmelden",
        "signup_button": "Konto Erstellen",
        "paste_code": "Code Einfügen",
        "upload_file": "Oder Datei Hochladen",
        "select_language": "Programmiersprache Auswählen",
        "analyze_button": "🚀 Code Analysieren",
        "analyzing": "Analysiere deinen Code...",
        "results": "Analyseergebnisse",
        "errors_warnings": "🐛 Fehler & Warnungen",
        "optimizations": "⚡ Optimierungsvorschläge",
        "security": "🔒 Sicherheitslücken",
        "refactored": "♻️ Refaktorierter Code",
        "no_history": "Noch kein Analyseverlauf.",
        "analysis_date": "Analysedatum",
        "view_details": "Details Anzeigen",
    },
    "Hindi": {
        "app_title": "CodeRefine",
        "tagline": "AI-संचालित कोड समीक्षा और अनुकूलन",
        "home": "होम",
        "login": "लॉगिन",
        "signup": "साइन अप",
        "logout": "लॉगआउट",
        "dashboard": "डैशबोर्ड",
        "history": "इतिहास",
        "welcome": "CodeRefine में आपका स्वागत है",
        "description": "AI-संचालित विश्लेषण, अनुकूलन और सुरक्षा अंतर्दृष्टि के साथ अपने कोड को बदलें।",
        "feature1": "🔍 कोड समीक्षा",
        "feature1_desc": "बग, तर्क त्रुटियों और खराब प्रथाओं का पता लगाएं",
        "feature2": "⚡ प्रदर्शन अनुकूलन",
        "feature2_desc": "प्रदर्शन, मेमोरी उपयोग और समय जटिलता में सुधार करें",
        "feature3": "🔒 सुरक्षा विश्लेषण",
        "feature3_desc": "संभावित सुरक्षा कमजोरियों की पहचान करें",
        "feature4": "♻️ कोड रीफैक्टरिंग",
        "feature4_desc": "सुधारित, अनुकूलित कोड संस्करण उत्पन्न करें",
        "get_started": "शुरू करें",
        "username": "उपयोगकर्ता नाम",
        "password": "पासवर्ड",
        "login_button": "लॉगिन करें",
        "signup_button": "खाता बनाएं",
        "paste_code": "अपना कोड पेस्ट करें",
        "upload_file": "या एक फ़ाइल अपलोड करें",
        "select_language": "प्रोग्रामिंग भाषा चुनें",
        "analyze_button": "🚀 कोड का विश्लेषण करें",
        "analyzing": "आपके कोड का विश्लेषण कर रहे हैं...",
        "results": "विश्लेषण परिणाम",
        "errors_warnings": "🐛 त्रुटियाँ और चेतावनियाँ",
        "optimizations": "⚡ अनुकूलन सुझाव",
        "security": "🔒 सुरक्षा कमजोरियाँ",
        "refactored": "♻️ रीफैक्टर किया गया कोड",
        "no_history": "अभी तक कोई विश्लेषण इतिहास नहीं।",
        "analysis_date": "विश्लेषण तिथि",
        "view_details": "विवरण देखें",
    }
}

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'ui_language' not in st.session_state:
    st.session_state.ui_language = 'English'
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None

# Helper functions for JSON storage
def load_json(filepath):
    """Load data from JSON file"""
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_json(filepath, data):
    """Save data to JSON file"""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def hash_password(password):
    """Simple password hashing"""
    return hashlib.sha256(password.encode()).hexdigest()

def create_user(username, password):
    """Create a new user"""
    users = load_json(USERS_FILE)
    if username in users:
        return False
    users[username] = {
        'password': hash_password(password),
        'created_at': datetime.now().isoformat()
    }
    save_json(USERS_FILE, users)
    return True

def verify_user(username, password):
    """Verify user credentials"""
    users = load_json(USERS_FILE)
    if username not in users:
        return False
    return users[username]['password'] == hash_password(password)

def save_analysis(username, code, language, result):
    """Save analysis to history"""
    history = load_json(HISTORY_FILE)
    if username not in history:
        history[username] = []
    
    history[username].append({
        'timestamp': datetime.now().isoformat(),
        'language': language,
        'code_snippet': code[:200] + '...' if len(code) > 200 else code,
        'result': result
    })
    save_json(HISTORY_FILE, history)

def get_user_history(username):
    """Get user's analysis history"""
    history = load_json(HISTORY_FILE)
    return history.get(username, [])

def analyze_code_with_ai(code, language):
    """Analyze code using Groq LLaMA 3.3 70B"""
    prompt = f"""You are an expert code reviewer and optimization specialist. Analyze the following {language} code and provide:

1. **Errors & Warnings**: Identify bugs, logic errors, and bad practices
2. **Optimization Suggestions**: Suggest improvements for performance, memory usage, and time complexity
3. **Security Vulnerabilities**: Detect potential security issues
4. **Refactored Code**: Provide an improved, optimized version of the code

Code to analyze:
```{language.lower()}
{code}
```

Please structure your response in the following format:

## Errors & Warnings
[List all bugs, logic errors, and bad practices]

## Optimization Suggestions
[List performance, memory, and complexity improvements]

## Security Vulnerabilities
[List security issues and vulnerabilities]

## Refactored Code
```{language.lower()}
[Provide the improved code here]
```
"""

    try:
        chat_completion = groq_client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert software engineer specializing in code review, optimization, and security analysis. Provide detailed, actionable feedback."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3,
            max_tokens=4000,
        )
        
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error analyzing code: {str(e)}\n\nPlease check your Groq API key in the .env file."

def parse_analysis_result(result):
    """Parse the AI analysis result into sections"""
    sections = {
        'errors': '',
        'optimizations': '',
        'security': '',
        'refactored': '',
        'raw_result': result  # Store raw result as fallback
    }
    
    # Try to split by markdown headers (##)
    if '##' in result:
        parts = result.split('##')
        
        for part in parts:
            part = part.strip()
            if not part:
                continue
                
            # Extract header and content
            if '\n' in part:
                header_line, content = part.split('\n', 1)
                header_lower = header_line.lower().strip()
                content = content.strip()
            else:
                header_lower = part.lower().strip()
                content = ''
            
            # Priority-based matching (most specific first)
            # Check for refactored code first (most specific)
            if 'refactor' in header_lower:
                sections['refactored'] = content
            # Check for errors and warnings
            elif 'error' in header_lower or 'warning' in header_lower:
                sections['errors'] = content
            # Check for optimizations
            elif 'optimiz' in header_lower or 'improvement' in header_lower or 'suggestion' in header_lower:
                sections['optimizations'] = content
            # Check for security
            elif 'security' in header_lower or 'vulnerabilit' in header_lower:
                sections['security'] = content
    
    # If no sections were parsed, put everything in errors as fallback
    if not any([sections['errors'], sections['optimizations'], sections['security'], sections['refactored']]):
        sections['errors'] = result
    
    return sections

def get_text(key):
    """Get translated text"""
    return TRANSLATIONS[st.session_state.ui_language].get(key, key)

# Custom CSS for professional dark theme
def load_css():
    st.markdown("""
    <style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main container */
    .main {
        background: linear-gradient(135deg, #0f1419 0%, #1a1f2e 100%);
        color: #e4e6eb;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1f2e 0%, #0f1419 100%);
        border-right: 1px solid #2d3748;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #e4e6eb;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #ffffff;
        font-weight: 600;
    }
    
    h1 {
        font-size: 2.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 500;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Input fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #1e2530;
        border: 1px solid #2d3748;
        border-radius: 8px;
        color: #e4e6eb;
        padding: 0.75rem;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
    }
    
    /* Select boxes */
    .stSelectbox > div > div {
        background-color: #1e2530;
        border: 1px solid #2d3748;
        border-radius: 8px;
    }
    
    /* Code blocks */
    .stCodeBlock {
        background-color: #1e2530;
        border: 1px solid #2d3748;
        border-radius: 8px;
    }
    
    /* Cards */
    .feature-card {
        background: linear-gradient(135deg, #1e2530 0%, #2d3748 100%);
        border: 1px solid #2d3748;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);
        border-color: #667eea;
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        background-color: #1e2530;
        border: 2px dashed #2d3748;
        border-radius: 8px;
        padding: 1rem;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: #1e2530;
        border: 1px solid #2d3748;
        border-radius: 8px;
        color: #e4e6eb;
    }
    
    /* Success/Error messages */
    .stSuccess {
        background-color: rgba(72, 187, 120, 0.1);
        border-left: 4px solid #48bb78;
        color: #48bb78;
    }
    
    .stError {
        background-color: rgba(245, 101, 101, 0.1);
        border-left: 4px solid #f56565;
        color: #f56565;
    }
    
    .stWarning {
        background-color: rgba(237, 137, 54, 0.1);
        border-left: 4px solid #ed8936;
        color: #ed8936;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #1e2530;
        border-radius: 8px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 6px;
        color: #a0aec0;
        padding: 0.5rem 1rem;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: #667eea;
        font-size: 2rem;
        font-weight: 600;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1a1f2e;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #2d3748;
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #4a5568;
    }
    </style>
    """, unsafe_allow_html=True)

# Page functions
def home_page():
    """Home page with project description"""
    st.markdown(f"<h1 style='text-align: center;'>{get_text('app_title')}</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align: center; font-size: 1.2rem; color: #a0aec0;'>{get_text('tagline')}</p>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Hero section
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div style='text-align: center; padding: 2rem;'>
            <h2>{get_text('welcome')}</h2>
            <p style='font-size: 1.1rem; color: #cbd5e0; line-height: 1.6;'>
                {get_text('description')}
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Features
    st.markdown("<h2 style='text-align: center;'>Core Features</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class='feature-card'>
            <h3>{get_text('feature1')}</h3>
            <p style='color: #cbd5e0;'>{get_text('feature1_desc')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class='feature-card'>
            <h3>{get_text('feature3')}</h3>
            <p style='color: #cbd5e0;'>{get_text('feature3_desc')}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class='feature-card'>
            <h3>{get_text('feature2')}</h3>
            <p style='color: #cbd5e0;'>{get_text('feature2_desc')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class='feature-card'>
            <h3>{get_text('feature4')}</h3>
            <p style='color: #cbd5e0;'>{get_text('feature4_desc')}</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # CTA
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button(get_text('get_started'), use_container_width=True):
            st.session_state.page = 'login'
            st.rerun()

def login_page():
    """Login page"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown(f"<h2 style='text-align: center;'>{get_text('login')}</h2>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        username = st.text_input(get_text('username'), key='login_username')
        password = st.text_input(get_text('password'), type='password', key='login_password')
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            if st.button(get_text('login_button'), use_container_width=True):
                if username and password:
                    if verify_user(username, password):
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.session_state.page = 'dashboard'
                        st.success(f"Welcome back, {username}!")
                        st.rerun()
                    else:
                        st.error("Invalid username or password")
                else:
                    st.warning("Please enter both username and password")
        
        with col_b:
            if st.button(get_text('signup_button'), use_container_width=True):
                st.session_state.page = 'signup'
                st.rerun()

def signup_page():
    """Signup page"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown(f"<h2 style='text-align: center;'>{get_text('signup')}</h2>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        username = st.text_input(get_text('username'), key='signup_username')
        password = st.text_input(get_text('password'), type='password', key='signup_password')
        confirm_password = st.text_input("Confirm Password", type='password', key='signup_confirm')
        
        if st.button(get_text('signup_button'), use_container_width=True):
            if username and password and confirm_password:
                if password != confirm_password:
                    st.error("Passwords do not match")
                elif len(password) < 6:
                    st.error("Password must be at least 6 characters")
                else:
                    if create_user(username, password):
                        st.success("Account created successfully! Please login.")
                        st.session_state.page = 'login'
                        st.rerun()
                    else:
                        st.error("Username already exists")
            else:
                st.warning("Please fill in all fields")
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("← Back to Login"):
            st.session_state.page = 'login'
            st.rerun()

def dashboard_page():
    """Dashboard for code analysis"""
    st.markdown(f"<h2>Welcome, {st.session_state.username}! 👋</h2>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Code input section
    st.markdown("### 📝 Submit Your Code")
    
    code_input = st.text_area(
        get_text('paste_code'),
        height=300,
        placeholder="# Paste your code here...\n\ndef example_function():\n    pass"
    )
    
    uploaded_file = st.file_uploader(
        get_text('upload_file'),
        type=['py', 'js', 'java', 'cpp', 'c', 'cs', 'go', 'rs', 'php', 'rb', 'swift', 'kt', 'ts', 'html', 'css', 'sql']
    )
    
    if uploaded_file is not None:
        code_input = uploaded_file.read().decode('utf-8')
        st.success(f"File '{uploaded_file.name}' loaded successfully!")
    
    language = st.selectbox(get_text('select_language'), LANGUAGES)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button(get_text('analyze_button'), use_container_width=True):
        if code_input.strip():
            with st.spinner(get_text('analyzing')):
                result = analyze_code_with_ai(code_input, language)
                st.session_state.analysis_result = {
                    'code': code_input,
                    'language': language,
                    'result': result
                }
                save_analysis(st.session_state.username, code_input, language, result)
            st.success("Analysis complete!")
            st.rerun()
        else:
            st.warning("Please paste or upload code to analyze")
    
    # Display results if available
    if st.session_state.analysis_result:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown(f"## {get_text('results')}")
        
        parsed = parse_analysis_result(st.session_state.analysis_result['result'])
        
        # Create tabs for different sections
        tab1, tab2, tab3, tab4 = st.tabs([
            get_text('errors_warnings'),
            get_text('optimizations'),
            get_text('security'),
            get_text('refactored')
        ])
        
        with tab1:
            if parsed['errors']:
                st.markdown(parsed['errors'])
            else:
                # Show raw result if parsing failed
                if parsed.get('raw_result') and not any([parsed['optimizations'], parsed['security'], parsed['refactored']]):
                    st.warning("Could not parse the analysis properly. Showing raw results:")
                    st.markdown(parsed['raw_result'])
                else:
                    st.info("No errors or warnings found!")
        
        with tab2:
            if parsed['optimizations']:
                st.markdown(parsed['optimizations'])
                
                # Also show the optimized code if available
                if parsed['refactored']:
                    st.markdown("---")
                    st.markdown("### ✨ Optimized Code")
                    st.code(parsed['refactored'], language=st.session_state.analysis_result['language'].lower())
            else:
                st.info("No optimization suggestions available.")
        
        with tab3:
            if parsed['security']:
                st.markdown(parsed['security'])
            else:
                st.success("No security vulnerabilities detected!")
        
        with tab4:
            if parsed['refactored']:
                st.code(parsed['refactored'], language=st.session_state.analysis_result['language'].lower())
            else:
                st.info("No refactored code available.")
        
        # Debug section - show raw AI response
        with st.expander("🔍 Debug: View Raw AI Response"):
            st.markdown("**Raw AI Analysis Output:**")
            st.text(st.session_state.analysis_result['result'])

def history_page():
    """Analysis history page"""
    st.markdown(f"<h2>📊 {get_text('history')}</h2>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    history = get_user_history(st.session_state.username)
    
    if not history:
        st.info(get_text('no_history'))
    else:
        for idx, item in enumerate(reversed(history)):
            with st.expander(f"{item['language']} - {item['timestamp'][:10]}"):
                st.markdown(f"**{get_text('analysis_date')}:** {item['timestamp']}")
                st.markdown(f"**Language:** {item['language']}")
                st.markdown("**Code Snippet:**")
                st.code(item['code_snippet'], language=item['language'].lower())
                
                if st.button(get_text('view_details'), key=f"view_{idx}"):
                    st.session_state.analysis_result = {
                        'code': item['code_snippet'],
                        'language': item['language'],
                        'result': item['result']
                    }
                    st.session_state.page = 'dashboard'
                    st.rerun()

# Main app
def main():
    st.set_page_config(
        page_title="CodeRefine - AI Code Review",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    load_css()
    
    # Sidebar
    with st.sidebar:
        st.markdown(f"<h2 style='text-align: center;'>🚀 {get_text('app_title')}</h2>", unsafe_allow_html=True)
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # Language selector
        st.markdown("### 🌍 Language")
        ui_lang = st.selectbox(
            "UI Language",
            list(TRANSLATIONS.keys()),
            index=list(TRANSLATIONS.keys()).index(st.session_state.ui_language),
            label_visibility="collapsed"
        )
        if ui_lang != st.session_state.ui_language:
            st.session_state.ui_language = ui_lang
            st.rerun()
        
        st.markdown("<hr>", unsafe_allow_html=True)
        
        # Navigation
        if not st.session_state.logged_in:
            if st.button(f"🏠 {get_text('home')}", use_container_width=True):
                st.session_state.page = 'home'
                st.rerun()
            if st.button(f"🔐 {get_text('login')}", use_container_width=True):
                st.session_state.page = 'login'
                st.rerun()
        else:
            st.markdown(f"**User:** {st.session_state.username}")
            st.markdown("<br>", unsafe_allow_html=True)
            
            if st.button(f"📊 {get_text('dashboard')}", use_container_width=True):
                st.session_state.page = 'dashboard'
                st.rerun()
            if st.button(f"📜 {get_text('history')}", use_container_width=True):
                st.session_state.page = 'history'
                st.rerun()
            
            st.markdown("<hr>", unsafe_allow_html=True)
            
            if st.button(f"🚪 {get_text('logout')}", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.username = None
                st.session_state.page = 'home'
                st.session_state.analysis_result = None
                st.rerun()
        
        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #718096; font-size: 0.8rem;'>Powered by LLaMA 3.3 70B</p>", unsafe_allow_html=True)
    
    # Main content
    if st.session_state.page == 'home':
        home_page()
    elif st.session_state.page == 'login':
        login_page()
    elif st.session_state.page == 'signup':
        signup_page()
    elif st.session_state.page == 'dashboard' and st.session_state.logged_in:
        dashboard_page()
    elif st.session_state.page == 'history' and st.session_state.logged_in:
        history_page()
    else:
        home_page()

if __name__ == "__main__":
    main()
