# Bridge – ASL & English Communication

Bridge is a web application project focused on supporting everyday communication between American Sign Language (ASL) users and English speakers.

The goal is to develop an accessible, two-way communication tool that combines sign recognition, visual ASL demonstrations, and shared conversation features.

## Project Goals

- Explore ASL-to-English sign recognition using a webcam.
- Provide English-to-ASL visual demonstrations using recorded sign videos.
- Create a shared conversation interface showing original messages and suggested translations.
- Support personalized vocabulary for names, places, and everyday expressions.
- Prioritize privacy and user control over camera data and saved information.

## Planned Features

### 1. ASL to English
A webcam-based feature that will recognize a limited vocabulary of supported signs and suggest English meanings for user confirmation.

### 2. English to ASL
A visual guide that will match supported English words and phrases with recorded ASL demonstrations.

### 3. Conversation Mode
A shared interface that will display original messages alongside their suggested translations.

### 4. Personalized Vocabulary
A feature allowing users to add personal signs and expressions. User-added entries will be clearly distinguished from standard ASL vocabulary.

### 5. Privacy-First Design
The project aims to process camera data locally where practical, avoid saving video by default, and give users control over stored information.

## Current Progress

**Development status: Initial prototype**

- [x] Python environment configured
- [x] Django project created
- [x] Communication app created
- [x] Initial homepage developed
- [ ] Live webcam integration
- [ ] ASL sign recognition
- [ ] English-to-ASL demonstration library
- [ ] Conversation Mode
- [ ] Personalized vocabulary management
- [ ] Testing and evaluation

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Django | Web application framework |
| HTML | Page structure |
| CSS | User interface styling |
| JavaScript | Frontend interactions |
| SQLite | Planned application database |
| MediaPipe | Planned landmark detection |
| scikit-learn | Planned initial recognition model |

## Getting Started

### Requirements
- Python 3.13
- Git

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/mnasif3/bridge-asl.git
   cd bridge-asl
   ```

2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate the environment on Windows:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Run database migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

7. Open:

   http://127.0.0.1:8000/

## Project Structure

```text
bridge-asl/
├── bridge/
├── communication/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Project Principles

- Accessibility and inclusive design
- Human confirmation of AI-generated suggestions
- Transparency about recognition limitations
- Privacy and responsible data handling
- Respect for ASL as a natural language

Bridge is a developing prototype and is not intended to replace qualified ASL interpreters, especially in medical, legal, or emergency situations.

## Project Status

This project is under active development. Planned features are not yet implemented and will be documented as they are completed.
