import pypdf
from sentence_transformers import SentenceTransformer
import chromadb
import os
from google import genai

#setting api
envir=os.environ["GOOGLE API KEY"]="Add your api key here"
genai_client = genai.Client(api_key=envir)



def text_extractor():
   reader=pypdf.PdfReader("data.pdf")

   #extract text
   text=""
   for page in reader.pages:
      text +=page.extract_text()
   return text


def chunking(extracted_text):
   chunk_size=500
   single_chunk=""
   chunks=[]

   for i, char in enumerate(extracted_text):
       single_chunk+=char
       if len(single_chunk) >=chunk_size:
          chunks.append(single_chunk)
          single_chunk=""   
   if single_chunk:
      chunks.append(single_chunk)
   return chunks

#text extracted from documents
text_from_doc=text_extractor()

chunks_from_text=chunking(text_from_doc)

#embedings/vectorizing text
model=SentenceTransformer("all-MiniLM-L6-v2")

vectorized_text=model.encode(chunks_from_text)


#storing values in chroma db
client=chromadb.Client()

collection=client.create_collection(name="myrag.db")

#chunks  and unique ids
id_for_chunks=[]
for uid in range(len(chunks_from_text)):
   id_for_chunks.append(str(uid))

#adding chunks, embedings, ids in chromdb
collection.add(
   documents=chunks_from_text,
   embeddings=vectorized_text,
   ids=id_for_chunks
)

#print a line
print("-" * 50)
#start convo
print("Converstation Started")



#generate answer using llm
def generate_answer(context_text, user_question):
   
   prompt = f"""
      You are a helpful assistant. Answer the question based ONLY on the following context, if something asked out of context deny to give information about topic other than documents you are trained on:
    
      Context:
      {context_text}
    
      Question: 
      {user_question}
      """
   model = genai_client.models.generate_content(
      model='gemini-3-flash-preview',
      contents=prompt
   )

   return model.text


while True:
   #getting querry
   question=input("\n Ask Anything: ")

   if question.lower()=="exit":
      break
   #vectorizing question
   query_vector=model.encode([question])
   result=collection.query(
      query_embeddings=query_vector,
      n_results=1
   )

   best_content=result["documents"][0][0]

   final_answer=generate_answer(best_content, question)
   #question
   print(f"Question: {question}")
   # final answer
   print(f"AI Answer: {final_answer}")


print("-" * 50)


