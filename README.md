# 🏥 Healthcare AI Assistant

An AI-powered Healthcare Assistant built using **Streamlit**, **LangChain**, **OpenAI GPT-4o-mini**, and **FAISS Vector Database**.

This project demonstrates how Large Language Models (LLMs) can be integrated with patient records, vector search, and healthcare workflows to provide intelligent assistance for hospitals and clinics.

---

## 🚀 Features

### 📋 Patient Medical History Lookup

* Search patient records by name.
* Retrieve disease history, assigned doctor, age, and treatment information.
* Supports vector-based memory search using FAISS.

### 📅 Doctor Appointment Booking

* Book appointments for registered patients.
* Automatically checks doctor availability.
* Assigns and reserves available time slots.

### 🩺 Disease Information Search

* Provides medical information using OpenAI's language model.
* Answers disease-related questions in a clear and professional manner.

### 🧠 AI Agent Architecture

* Built with LangChain Tool Calling Agent.
* Uses multiple tools for healthcare-specific tasks.
* Automatically selects the appropriate tool based on user queries.

---

## 🏗️ Tech Stack

* Python
* Streamlit
* LangChain
* OpenAI GPT-4o-mini
* FAISS Vector Database
* Git & GitHub
* Python Dotenv

---

## 📂 Project Structure

healthcare_ai_assistant/

├── app.py                 # Streamlit user interface

├── agent.py               # LangChain AI agent

├── patients.py            # Patient records and doctor schedules

├── vector_store.py        # FAISS vector database logic

├── .gitignore             # Git ignore rules

├── README.md              # Project documentation

└── .env                   # Environment variables (not uploaded)

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/theprakchanlab/healthcare-ai-assistant.git

cd healthcare-ai-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never upload your `.env` file to GitHub.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will start at:

```text
http://localhost:8501
```

---

## 💡 Example Queries

* What is the medical history of Ramesh Kumar?
* Book an appointment for Sunita Devi.
* What are the symptoms of diabetes?
* Explain chronic kidney disease.

---

## 🎯 Learning Objectives

This project was built to learn:

* AI Agent Development
* LangChain Tool Calling
* Vector Databases (FAISS)
* OpenAI API Integration
* Streamlit Application Development
* Git & GitHub Workflow
* Healthcare AI Use Cases

---

## 👨‍💻 Author

**Prakash Chandra**

GitHub: https://github.com/theprakchanlab

---

## 📜 License

This project is developed for educational and portfolio purposes.
