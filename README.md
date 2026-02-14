# CodeRefine 🚀

**AI-Powered Code Review and Optimization Engine**

CodeRefine is a professional developer tool that leverages LLaMA 3.3 70B (via Groq API) to automatically analyze, review, and optimize your code.

## Features ✨

- **🔍 Code Review**: Detects bugs, logic errors, and bad practices
- **⚡ Performance Optimization**: Suggests improvements for performance, memory usage, and time complexity
- **🔒 Security Analysis**: Identifies potential security vulnerabilities
- **♻️ Code Refactoring**: Generates improved, optimized versions of your code
- **🌍 Multi-language UI**: Support for English, Spanish, French, German, and Hindi
- **📊 Analysis History**: Track all your code reviews and improvements

## Tech Stack 🛠️

- **Frontend**: Streamlit
- **Backend**: Python
- **AI Model**: LLaMA 3.3 70B (Groq API)
- **Database**: JSON-based storage

## Setup Instructions 📋

### 1. Clone or Download the Project

```bash
cd "hackathon project"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Get Your Groq API Key

1. Visit [Groq Console](https://console.groq.com/keys)
2. Sign up or log in
3. Create a new API key
4. Copy the API key

### 4. Configure Environment Variables

Open the `.env` file and replace `your_groq_api_key_here` with your actual Groq API key:

```
GROQ_API_KEY=gsk_your_actual_api_key_here
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Usage 💡

1. **Home Page**: Read about CodeRefine's features
2. **Sign Up/Login**: Create an account or log in
3. **Dashboard**: 
   - Paste your code or upload a file
   - Select the programming language
   - Click "Analyze Code"
4. **View Results**: Review errors, optimizations, security issues, and refactored code
5. **History**: Access your previous analyses

## Supported Languages 💻

Python, JavaScript, Java, C++, C#, Go, Rust, PHP, Ruby, Swift, Kotlin, TypeScript, and more!

## Security Note 🔐

- Never commit your `.env` file to version control
- Keep your Groq API key private
- User passwords are hashed for security

## License 📄

This project is created for educational and demonstration purposes.

---

**Built with ❤️ using Streamlit and Groq AI**
