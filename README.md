Diabetes Prediction and Health Chatbot

About the Project

Diabetes Prediction and Health Chatbot is a Python-based healthcare application that combines machine learning and artificial intelligence to provide basic health-related support.

I developed this project to predict the risk of diabetes based on patient health parameters and provide an interactive chatbot for answering health-related questions.

The application uses a Random Forest machine learning model for diabetes prediction and integrates the Google Gemini API to power MediBot, an AI-based health assistant. Both features are available through a simple and interactive Streamlit web interface.

Project Features

1. Diabetes Prediction

- Predicts the likelihood of diabetes using a trained Random Forest classification model.
- Takes patient health details such as glucose level, blood pressure, BMI, age, insulin, and other parameters.
- Uses StandardScaler to preprocess input data before prediction.
- Displays the prediction result as High Risk or Low Risk.
- Provides the predicted probability of diabetes.

2. MediBot – AI Health Chatbot

- Integrated with the Google Gemini API.
- Allows users to ask health-related and diabetes-related questions.
- Generates conversational responses using AI.
- Provides a simple and interactive chat interface.

Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web application interface |
| Scikit-learn | Machine learning |
| Random Forest | Diabetes prediction |
| NumPy | Numerical operations |
| StandardScaler | Feature scaling |
| Pickle | Saving and loading trained models |
| Google Gemini API | AI chatbot integration |
| Python-dotenv | Environment variable management |

Project Structure

Diabetes-Prediction-and-Health-Chatbot/


├── app.py

├── best_threshold.pkl

├── random_forest_diabetes_model.pkl

├── standard_scaler.pkl

├── requirements.txt

├── chatbot/
  └── chatbot_engine.py

├── .env

├── .gitignore

└── README.md


Installation and Setup

Follow these steps to run the project on your local machine.

Step 1: Clone the Repository

git clone https://github.com/Saideepthi05/Diabetes-Prediction-and-Health-Chatbot.git


Step 2: Navigate to the Project Folder

cd Diabetes-Prediction-and-Health-Chatbot


Step 3: Create a Virtual Environment

python -m venv venv


Step 4: Activate the Virtual Environment

For Windows:

venv\Scripts\activate


Step 5: Install Required Libraries

pip install -r requirements.txt


Step 6: Configure the Gemini API Key

Create a `.env` file in the main project directory and add your Gemini API key.


GEMINI_API_KEY=your_gemini_api_key


Keep your API key private. Do not upload the `.env` file to GitHub.

Step 7: Run the Application

streamlit run app.py


The application will open in your default browser at:

http://localhost:8501

How the Application Works

The application provides two main options through its navigation sidebar.

Diabetes Prediction:Users enter their health details, and the trained Random Forest model processes the input to predict diabetes risk.

MediBot:Users can interact with the AI-powered chatbot by entering health-related questions and receiving responses through the Google Gemini API.

What I Learned

While developing this project, I gained practical experience in:

- Building and integrating machine learning models.
- Data preprocessing and feature scaling.
- Saving and loading trained models using Pickle.
- Developing interactive applications with Streamlit.
- Integrating third-party AI APIs.
- Managing API keys using environment variables.
- Organizing Python projects into reusable modules.

Future Improvements

- Add prediction history and downloadable health reports.
- Improve the chatbot interface and conversation management.
- Include additional health parameters for better risk assessment.
- Enhance the application with more healthcare-related features.

Developed By

Saideepthi

GitHub: [Saideepthi05](https://github.com/Saideepthi05)

Disclaimer

This project is developed for educational purposes. The predictions and chatbot responses are intended for informational support only and should not be considered a substitute for professional medical advice, diagnosis, or treatment.
