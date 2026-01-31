# Zara's AI Chatbot

A beautiful, draggable, always-on-top desktop chatbot application powered by Google's Gemini AI. **100% FREE to use!**

## Features

- **Always-on-Top Window**: Stays on top of all other windows
- **Draggable Interface**: Move the chatbot anywhere on your screen
- **Soft UI Design**: Modern, clean interface with neumorphism-inspired styling
- **Multiple FREE AI Models**: Support for Gemini 1.5 Flash (fastest), 1.5 Pro (most capable), and Gemini Pro
- **Generous Free Tier**: 15 requests/min, 1M tokens/min, 1,500 requests/day
- **Conversation History**: Maintains context throughout your chat session
- **Local API Key Storage**: Your Google AI Studio API key is stored securely in your local storage
- **Frameless Window**: Custom-designed window controls

## Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- Google AI Studio API Key ([Get one here](https://aistudio.google.com/app/apikey))

## Installation

### 1. Backend Setup (FastAPI Server)

```bash
cd server
pip install -r requirements.txt
```

### 2. Frontend Setup (Electron App)

```bash
cd application
npm install
```

## Running the Application

### Step 1: Start the Backend Server

Open a terminal in the `server` directory:

```bash
cd server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The server will start at `http://localhost:8000`

### Step 2: Start the Desktop Application

Open a new terminal in the `application` directory:

```bash
cd application
npm start
```

## First-Time Setup

1. Click the **Settings** (gear icon) button in the top-right corner
2. Enter your Google AI Studio API Key (starts with `AIzaSy...`)
3. Select your preferred AI model (Gemini Pro, 1.5 Pro, or 1.5 Flash)
4. Click **Save Settings**

Your API key will be stored locally on your device.

## Usage

### Window Controls

- **Pin Icon**: Toggle always-on-top behavior
- **Minimize Icon**: Minimize the window
- **Close Icon**: Close the application
- **Drag**: Click and drag the blue title bar to move the window

### Chatting

1. Type your message in the input field at the bottom
2. Press **Enter** or click the **Send** button
3. Wait for the AI to respond
4. Continue the conversation (context is maintained)

### Keyboard Shortcuts

- **Enter**: Send message
- **Shift + Enter**: New line in message input

## Architecture

### Backend (FastAPI)

- **Framework**: FastAPI
- **AI Integration**: Google Generative AI (Gemini)
- **Port**: 8000
- **API Endpoint**: `POST /api/v1/qa/chat`

### Frontend (Electron)

- **Framework**: Electron
- **UI**: Pure HTML/CSS/JavaScript
- **Design System**: Soft UI (Neumorphism-inspired)
- **Window**: Frameless, transparent, always-on-top

## API Configuration

The chatbot communicates with the local FastAPI server at `http://localhost:8000/api/v1`.

If you need to change the port or host, update:

1. **Backend**: `server/app/main.py` (bottom of file)
2. **Frontend**: `application/renderer.js` (API_BASE_URL constant)

## Troubleshooting

### "Please set your Google AI Studio API key in settings"

Make sure you've entered a valid Google AI Studio API key in the settings panel.

### "Failed to get response" or Connection Errors

1. Ensure the backend server is running at `http://localhost:8000`
2. Check the terminal running the server for error messages
3. Verify your Google AI Studio API key is valid and working

### Window Not Always-on-Top

Click the pin icon in the title bar to toggle always-on-top behavior.

## Development

### Backend Development

The backend uses FastAPI with hot-reload enabled. Any changes to Python files will automatically restart the server.

### Frontend Development

To enable DevTools for debugging, uncomment this line in `application/main.js`:

```javascript
mainWindow.webContents.openDevTools();
```

## Tech Stack

**Backend:**
- FastAPI
- Google Generative AI SDK
- Uvicorn
- Pydantic

**Frontend:**
- Electron
- Vanilla JavaScript
- HTML5/CSS3
- Inter Font

## License

MIT

## Support

For issues or questions, please check:
- Google AI Studio: https://aistudio.google.com/
- Gemini API Documentation: https://ai.google.dev/docs
