import os
import streamlit as st
import requests


# from app.config.settings import FASTAPI_URL


FASTAPI_URL = os.getenv(
    "FASTAPI_URL",
    "http://127.0.0.1:8000/ask"
)

if "messages" not in st.session_state:
    st.session_state.messages=[]
    
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files=set()
    
with st.sidebar:
    st.title("Menu")
    
    if st.button("Clear Chat"):
        st.session_state.messages=[]
        st.rerun()
        
uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"])

if uploaded_file:
    file_id=(
        uploaded_file.name,
        uploaded_file.size
    )
    
    if file_id not in st.session_state.uploaded_files:

        try:
        
            with st.spinner("uploading and processing PDF.."):
            
                response=requests.post(
                    "http://backend:8000/upload",
                    files={
                        "file":(
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                )
            }
        )   
        
                response.raise_for_status()
        
                data=response.json()
            if data ["status"]:
                st.success(data["message"])
                
                st.session_state.uploaded_files.add(file_id)
            else:
                st.error(data["message"])
        except requests.exceptions.ConnectionError:

            st.error(
                "Unable to connect to backend. "
                "Please make sure the FastAPI service is running."
            )

        except requests.exceptions.HTTPError:

            st.error(
                "The backend was unable to process the PDF."
            )

        except Exception as e:

            st.error(f"Upload failed: {e}")  
        
          
st.title("Enterprise Knowledge Assistant")

st.write("Ask any question about your documents.")

for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])
            
            if message["role"]== "assistant":
                sources= message.get("sources",[])
                
                if sources:
                    st.markdown("**Reference**")
                    
                    for source in sources:
                        st.write(
                            f"{source['file']}(Page{source['page']})"
                        )
            
question = st.chat_input("Ask a question...")

if question:
    with st.chat_message("user"):
            st.write(question)
            
    st.session_state.messages.append(
        {"role":"user",
         "content":question}
    )
    
    try:
        with st.spinner("Genrating response..."):
            #st.write("FASTAPI URL:",FASTAPI_URL)
            response=requests.post(
            FASTAPI_URL,json={"question":question})
            response.raise_for_status()
            data=response.json()
            
        assistant_message={
            "role": "assistant",
            "content":data["answer"],
            "sources": data.get("sources",[])
        }    
        
        with st.chat_message("assistant"):
            st.write(data["answer"])

            if data.get("sources"):
                
                st.markdown("**Reference**")
                
                for source in data["sources"]:
                    st.write(
                        f"{source['file']}(Page{source['page']})"
                    )
        st.session_state.messages.append(
            assistant_message
        )
     
            
    except requests.exceptions.ConnectionError:
        st.error(
            "unable to connect to backend."
            "Please make sure the FastAPI service is running. "
        )
        
    except requests.exceptions.HTTPError:
        st.error(
            "The backend was unable to process your request. "
            "Please try again. "
        )
        
    except Exception:
        st.error(
            "Something went wrong while processing your question. "
            "Please try again"
        )