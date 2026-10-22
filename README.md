# AI Consultant Bot

![AI Consultant Bot](https://github.com/cansuyil/ai_consultant_chatbot/blob/main/consultancy_chatbot.png)

AI Consultant Bot is an AI-powered consultancy assistant system. It enables users to search for consultants, gain information, and create profiles. It offers a user-friendly experience thanks to its voice command feature and natural language processing capabilities.

## Features

- **Voice Command Recognition**: Turkish speech recognition with the Whisper model
- **Smart Consultant Matching**: Recommending consultants based on subject, expertise area, or name
- **Profile Management**: Creating consultant and ordinary user profiles
- **Domain Expertise Knowledge**: Fetching data from the knowledge base using RAG (Retrieval Augmented Generation)
- **Category-Based Search**: Finding consultants across various fields
- **Company Profiles**: Profile management for companies and their employees

## Requirements

- Python 3.8+
- FFmpeg
- Firebase account
- Dialogflow account
- 8GB+ RAM
- Nvidia GPU (optional, enhances model performance)
- Internet connection (for downloading models)

## Installation

### 1. Clone or download the repository
```bash
git clone https://github.com/cansuyil/ai_consultant_bot.git
cd ai_consultant_bot
```

### 2. Create a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Install required libraries
```bash
pip install -r requirements.txt
```

### 4. FFmpeg Installation

#### Windows

If FFmpeg is missing:
```bash
# Download and install FFmpeg
curl -L https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip -o tools/ffmpeg.zip
powershell -Command "Expand-Archive -Path tools/ffmpeg.zip -DestinationPath tools"

# Find the exact folder name and move files
powershell -Command "Move-Item -Path 'tools/ffmpeg-*-essentials_build/bin/ffmpeg.exe' -Destination 'tools/'"
powershell -Command "Move-Item -Path 'tools/ffmpeg-*-essentials_build/bin/ffprobe.exe' -Destination 'tools/'"
```

#### Linux/Mac
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install ffmpeg

# macOS
brew install ffmpeg
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory:

```dotenv
GOOGLE_APPLICATION_CREDENTIALS=firebase-adminsdk.json
DIALOGFLOW_CREDENTIALS=dialogflow-credentials.json
DIALOGFLOW_PROJECT_ID=your-project-id
```

### 6. Firebase and Dialogflow Setup

1. Create a new project via the [Firebase Console](https://console.firebase.google.com/)
2. Enable the Firestore database
3. Download the JSON credentials file from the "Service Accounts" section in project settings and save it to the root directory as `firebase-adminsdk.json`
4. Create an agent from the [Dialogflow Console](https://dialogflow.cloud.google.com/)
5. Download the credentials from the agent's Google Cloud project and save them to the root directory as `dialogflow-credentials.json`

### 7. Download Models

```bash
# Download Whisper model
python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='openai/whisper-small', local_dir='./models/whisper-small')"

# Download Phi-3 Mini model
python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='microsoft/phi-3-mini-4k-instruct', local_dir='./models/phi3_mini')"

# Download Embedding model
python -c "from huggingface_hub import snapshot_download; snapshot_download(repo_id='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2', local_dir='./models/embedding-model')"
```

### 8. Create Knowledge Base

Prepare PDF files for consultancy information:

```bash
mkdir -p knowledge_base
# Copy your PDF files into the knowledge_base folder:
# - consultants_knowledge.pdf
# - general_knowledge.pdf
# - profession_guides.pdf
```

## Running the Application

```bash
python app.py
```

The application will run at http://localhost:5008.

## Project Structure

```
AI_CONSULTANT_BOT/
├── api/                    # API routes
│   ├── __init__.py
│   └── routes.py           # API endpoints
├── data/                   # Data processing
│   ├── __init__.py
│   └── firebase_client.py  # Firebase connection
├── models/                 # Model classes
│   ├── __init__.py
│   ├── chatbot.py          # Main chatbot class
│   ├── config.py           # Configuration
│   ├── consultant_finder.py # Consultant finder
│   ├── profile_manager.py  # Profile management
│   ├── rag_handler.py      # RAG system
│   └── text_processor.py   # Text processing
├── knowledge_base/         # Knowledge base PDFs
├── templates/              # HTML templates
│   └── index.html          # Main page
├── tools/                  # FFmpeg and other tools
│   ├── ffmpeg.exe
│   └── ffprobe.exe
├── app.py                  # Flask application
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
├── firebase-adminsdk.json  # Firebase credentials
├── dialogflow-credentials.json # Dialogflow credentials
└── README.md               # This file
```

## Configuration

You can change model settings in the `models/config.py` file:

```python
# LLM model settings
LLM_MODEL_PATH = "./models/phi3_mini"  # Model path

# Whisper model size 
WHISPER_MODEL_SIZE = "small"  # "tiny", "base", "small", "medium" or "large"

# Embedding model
EMBEDDING_MODEL = "./models/embedding-model"
```

## Dialogflow Configuration

You should add the following intents to Dialogflow:
- `Default Welcome Intent`: Welcome messages
- `FindConsultant`: Search for a consultant 
- `AskExpertise`: Ask for information
- `AskAvailableConsultants`: List available consultants
- `ListUnavailableConsultants`: List unavailable consultants
- `ShowCompanyProfiles`: View company profiles
- `CreateProfile`: Create a profile
- `BookConsultant`: Schedule an appointment with a consultant

## Firestore Database Structure

Create the following collections in Firestore:

1. `individual_profiles`: For individual consultant profiles
   - Fields: name, role, experience, status, rating, email, competence_docs, graduation_docs

2. `company_profiles`: For company profiles
   - Fields: company_name, status, employees, email, phone, company_code

3. `ordinary_user`: For regular user profiles
   - Fields: name, email, phone, user_type, status

4. `company_codes`: For company codes
   - Fields: code, company_name, email

## Usage Examples

### Finding a Consultant via Voice Command
1. Click the microphone button on the web interface
2. Say "I am looking for a software consultant"
3. The system will list consultants in the software field

### Finding a Consultant via Text Message
- "I am looking for a financial consultant"
- "Who are the legal consultants?"
- "Find the consultant named Fatma"

### Information Query
- "Give me information about software development"
- "What is financial consultancy?"

### Creating a Profile
- "I want to create a profile"
- "I want to open a consultant account"
- "Create a regular user account"

### Listing Consultants
- "Show available consultants"
- "List unavailable consultants"
- "Show company profiles"

## Troubleshooting

### Speech Recognition Issues
- Ensure microphone permissions are granted
- Check that FFmpeg is correctly installed (`ffmpeg -version` command should work)
- Try in a quieter environment
- Try scaling down the Whisper model (small → base → tiny)

### Model Loading Errors
- If GPU memory is insufficient, use `load_in_4bit: True` in `config.py`
- Try smaller model sizes (a smaller model instead of Phi-3 Mini)
- Increase RAM amount

### Firebase Connection Issues
- Check that credential files are in the correct location
- Ensure environment variables are set correctly
- Check Firestore rules

### Frontend Issues
- Check error messages in the browser console
- Try using a different browser (Chrome is recommended)
- Clear browser cache

## Exposing to the Outside World (Optional)

You can expose your application to the internet using Ngrok:

```bash
ngrok http 5008
```

After Ngrok runs, note the URL given to you and update the `serverUrl` variable in the `templates/index.html` file.

## Contributing

If you want to contribute:
1. Fork this repo
2. Create your feature branch (`git checkout -b new-feature`)
3. Commit your changes (`git commit -m 'New feature: xyz'`)
4. Push to the branch (`git push origin new-feature`)
5. Open a Pull Request

## Future Enhancements

- Text-to-speech response feature
- Mobile application integration
- Real-time consultant status tracking
- Appointment system integration
- Multi-language support
- Advanced analytics panel

---

© 2025 AI Consultant Bot. All rights reserved.
