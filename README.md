 Industry-Oriented Generative AI Recommendation System Using Prompt Engineering

 Project Overview

The Industry-Oriented Generative AI Recommendation System is an AI-powered web application that provides personalized recommendations based on user requirements. It uses Google's Gemini API and prompt engineering techniques to analyze user preferences and generate intelligent recommendations with explanations.

This project demonstrates how Generative AI can be integrated into recommendation systems for real-world applications such as e-commerce, education, entertainment, and career guidance.


 Objectives

- Build a Generative AI-based recommendation system.
- Use Prompt Engineering to generate personalized recommendations.
- Understand context-aware AI reasoning.
- Develop an industry-ready AI portfolio project.
- Gain hands-on experience with AI-powered personalization.



Features

- User-friendly web interface built with Streamlit.
- Personalized recommendations based on user input.
- AI-generated explanations for each recommendation.
- Uses Prompt Engineering for better AI responses.
- Fast and interactive recommendation system.
- Simple and clean interface.


 Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- Prompt Engineering
- Python Dotenv


 Project Structure

AI-Recommendation-System/
│
├── app.py
├── recommender.py
├── prompts.py
├── data.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
└── assets/


1. Installation
 
Clone the repository

git clone https://github.com/YOUR_USERNAME/AI-Recommendation-System.git


 Navigate to the project

cd AI-Recommendation-System

 2. Create a virtual environment

Windows

python -m venv venv

3. Activate

venv\Scripts\activate

 4. Install dependencies

python -m pip install streamlit google-genai python-dotenv

 5. Configure API Key

Create a file named `.env`

GEMINI_API_KEY=YOUR_GEMINI_API_KEY

Generate your API key from Google AI Studio.

6. Run the Application

streamlit run app.py

 How It Works

1. The user enters their requirements.
2. The available product dataset is loaded.
3. Prompt engineering combines user requirements with product information.
4. Gemini AI analyzes the input.
5. The AI returns personalized recommendations.
6. The recommendations are displayed in the Streamlit interface.



 Example Input

I am a college student.

Budget: ₹60,000

Need a laptop for:
• Programming
• Artificial Intelligence
• Machine Learning

Battery life should be good.



Expected Output

- Top recommended products
- Ranking of recommendations
- AI-generated explanations
- Best overall recommendation



 Future Enhancements

- User login system
- Database integration
- Recommendation history
- Product images
- Search and filter options
- Export recommendations to PDF
- Voice input
- Multi-category recommendations
- Dark mode UI

 Learning Outcomes

- Prompt Engineering
- Context-aware AI applications
- Gemini API integration
- Streamlit development
- Recommendation system design
- Industry-ready AI project development



 Career Relevance

This project is relevant for roles such as:

- Prompt Engineer
- AI Engineer
- Machine Learning Engineer
- Recommendation Systems Developer
- Python Developer
- Generative AI Developer


 License

This project is developed for educational and portfolio purposes.


 Author

Krithika S