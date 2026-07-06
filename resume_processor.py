import os
import google.generativeai as genai
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader,TextLoader
from langchain.prompts import PromptTemplate

load_dotenv(".env")
genai.configure(api_key=os.getenv("GOOGL_API_KEY"))
model = genai.GenerativeModel(os.getenv("GOOGLE_MODEL"))
