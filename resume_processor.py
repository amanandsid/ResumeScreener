import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader,Docx2txtLoader,TextLoader
from langchain_core.prompts import PromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
load_dotenv(".env")
#LLM and Parser setup 
api_key=os.getenv("GOOGL_API_KEY")
model = ChatGoogleGenerativeAI(model=os.getenv("GOOGLE_MODEL"),
                               google_api_key=api_key,
                               temperature=0.3)
output_parser = StrOutputParser()

#Define Prompt
template = """You are a resume screener. You will be given a resume and a job description. 
Your task is to analyze the resume and determine if the candidate is a good fit for the job 
based on below criteria 

Job Description :
{job_description}

Resume_Text:
{resume_text}
 
Follow the given structure output no other addition aprt from this structure output.
*fit Score(0-100),Top_Skilles,Missing Important Skills,Verdict (Good Fit/Not a Good Fit)"""

prompt = PromptTemplate(template=template, input_variables=["job_description", "resume_text"])

chain = prompt|model|output_parser


#Upload and extract resume
# Ask user for resume path
resume_path = input("Enter the full path of the resume: ").strip()

# Check if file exists
if not os.path.exists(resume_path):
    raise FileNotFoundError(f"File not found: {resume_path}")

# Select appropriate loader
if resume_path.lower().endswith(".pdf"):
    loader = PyPDFLoader(resume_path)

elif resume_path.lower().endswith(".docx"):
    loader = Docx2txtLoader(resume_path)

elif resume_path.lower().endswith(".txt"):
    loader = TextLoader(resume_path)

else:
    raise ValueError("Unsupported file format. Please provide PDF, DOCX, or TXT.")

# Load the document
documents = loader.load()
#Split Large text into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = text_splitter.split_documents(documents)
resume_text = " ".join([chunk.page_content for chunk in chunks]).strip()

if not resume_text:
    raise ValueError("The resume text is empty after processing. Please check the file content.")

#Run Analysis
job_Description ="We are hiring a senior python developer with expereince in Python ,SQL,Cloud,Langchain,LLM Tools and Data analysis"

result = chain.invoke({"job_description": job_Description, "resume_text": resume_text})
print("Analysis Result:")
print(result)
