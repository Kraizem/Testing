# DentAI - AI-Powered Dental Booking System

DentAI is a modern, AI-powered dental booking application designed to streamline the appointment process for patients. It combines a sleek, responsive frontend with an intelligent backend powered by Large Language Models (LLMs) to handle user queries and facilitate bookings seamlessly.

## 🚀 Features

- **AI Assistant**: An intelligent chat interface that acts as a virtual receptionist to answer questions and help book appointments.
- **Modern UI/UX**: A clean, aesthetically pleasing, and responsive design built with vanilla CSS and JavaScript, featuring glassmorphism effects and smooth animations.
- **Service Showcase**: Detailed and visually appealing presentation of dental services.
- **Real-time Interaction**: Fast and responsive communication between the client and the FastAPI backend.

## 🛠️ Tech Stack

### Frontend
- **HTML5**: Semantic markup for structure.
- **CSS3**: Custom styling with modern features like Flexbox, Grid, and CSS Variables (no external CSS frameworks).
- **JavaScript**: Vanilla JS for DOM manipulation and API integration.
- **Fonts**: Google Fonts (Inter, Outfit).

### Backend
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - high performance, easy to learn, fast to code, ready for production.
- **Server**: Uvicorn - an ASGI web server implementation.
- **AI/ML Integration**: [LangChain](https://www.langchain.com/) & OpenAI - for powering the conversational agent.
- **Data Validation**: Pydantic - for data validation and settings management using Python type hints.

## 🔧 Installation & Setup

Follow these steps to get the project running on your local machine.

### Prerequisites
- Python 3.8 or higher
- An OpenAI API Key

### 1. Backend Setup

The backend handles the API requests and the AI logic.

1.  Navigate to the `Backend` directory:
    ```bash
    cd Backend
    ```

2.  Create a virtual environment (recommended):
    ```bash
    # Windows
    python -m venv .venv
    .venv\Scripts\activate

    # macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4.  Configure Environment Variables:
    - Create a `.env` file in the `Backend` directory (you can copy `.env.example`).
    - Add your OpenAI API key:
      ```env
      OPENAI_API_KEY=your_api_key_here
      ```

5.  Run the Server:
    ```bash
    python main.py
    # OR
    uvicorn main:app --reload --port 8001
    ```
    The Backend API will be available at `http://localhost:8001`.
    You can view the interactive API docs at `http://localhost:8001/docs`.

### 2. Frontend Setup

The frontend is a static web application that connects to the backend.

1.  Navigate to the `Frontend` directory:
    ```bash
    cd ../Frontend
    ```

2.  Serve the Application:
    You can use any static file server. Since you have Python installed, a simple way is:
    ```bash
    python -m http.server 8000
    ```

3.  Access the App:
    Open your web browser and go to `http://localhost:8000`.

## 📁 Project Structure

```
Testing/
├── Backend/             # FastAPI Backend Application
│   ├── main.py          # API Entry point and route definitions
│   ├── chain.py         # LangChain logic for AI responses
│   ├── requirements.txt # Python dependencies
│   └── .env             # Environment variables (not in git)
│
└── Frontend/            # Static Frontend Application
    ├── index.html       # Main HTML file
    ├── style.css        # Main stylesheet
    └── script.js        # Frontend logic and API calls
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request
