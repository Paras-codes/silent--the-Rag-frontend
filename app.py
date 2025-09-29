import streamlit as st
import requests
import json
from datetime import datetime
from typing import List, Dict, Any
import time

# Page configuration
st.set_page_config(
    page_title="RAG Document Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Configuration
API_BASE_URL = "http://3.27.217.91:8000"

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #2E86AB;
        margin-bottom: 2rem;
    }
    .success-message {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 0.75rem;
        margin-bottom: 1rem;
        border-radius: 0.25rem;
    }
    .error-message {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 0.75rem;
        margin-bottom: 1rem;
        border-radius: 0.25rem;
    }
    .info-box {
        background-color: #f8f9fa;
        border-left: 4px solid #007bff;
        padding: 1rem;
        margin: 1rem 0;
    }
    .chat-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0.5rem;
        border-left: 4px solid #007bff;
        background-color: #f8f9fa;
    }
    .stButton > button {
        width: 100%;
        border-radius: 0.5rem;
        border: none;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .select-all-info {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
        padding: 0.75rem;
        margin: 0.5rem 0;
        border-radius: 0.25rem;
    }
    .selected-count {
        background-color: #f0f8ff;
        border: 1px solid #4caf50;
        color: #2e7d32;
        padding: 0.5rem;
        margin: 0.5rem 0;
        border-radius: 0.25rem;
        text-align: center;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def display_success_message(message: str):
    """Display success message with custom styling"""
    st.markdown(f'<div class="success-message">✅ {message}</div>', unsafe_allow_html=True)

def display_error_message(message: str):
    """Display error message with custom styling"""
    st.markdown(f'<div class="error-message">❌ {message}</div>', unsafe_allow_html=True)

def display_info_message(message: str):
    """Display info message with custom styling"""
    st.markdown(f'<div class="info-box">ℹ️ {message}</div>', unsafe_allow_html=True)

def make_api_request(method: str, endpoint: str, data=None, files=None) -> tuple[bool, dict]:
    """
    Make API request with error handling
    
    Args:
        method: HTTP method (GET, POST, DELETE)
        endpoint: API endpoint
        data: JSON data for request body
        files: Files for multipart upload
    
    Returns:
        tuple: (success: bool, response_data: dict)
    """
    try:
        url = f"{API_BASE_URL}{endpoint}"
        
        if method == "GET":
            response = requests.get(url)
        elif method == "POST":
            if files:
                response = requests.post(url, files=files)
            else:
                response = requests.post(url, json=data)
        elif method == "DELETE":
            if data:
                response = requests.delete(url, json=data)
            else:
                response = requests.delete(url)
        else:
            return False, {"error": f"Unsupported method: {method}"}
        
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, {"error": f"HTTP {response.status_code}: {response.text}"}
            
    except requests.exceptions.RequestException as e:
        return False, {"error": f"Request failed: {str(e)}"}
    except json.JSONDecodeError:
        return False, {"error": "Invalid JSON response"}
    except Exception as e:
        return False, {"error": f"Unexpected error: {str(e)}"}

def main():
    """Main application function"""
    
    # Header
    st.markdown('<h1 class="main-header">📚 RAG Document Assistant</h1>', unsafe_allow_html=True)
    
    # Initialize session state
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'documents' not in st.session_state:
        st.session_state.documents = []
    if 'documents_deleted' not in st.session_state:
        st.session_state.documents_deleted = False
    if 'select_all_docs' not in st.session_state:
        st.session_state.select_all_docs = False
    
    # Sidebar for navigation
    with st.sidebar:
        st.header("🔧 Navigation")
        page = st.radio("Select a feature:", [
            "📄 Upload Documents", 
            "💬 Ask Questions", 
            "📋 Manage Documents"
        ])
        
        st.markdown("---")
        st.markdown("### 📊 Quick Stats")
        
        # Get document count - check session state first for immediate updates
        if st.session_state.get('documents_deleted', False):
            doc_count = 0
        else:
            success, response = make_api_request("GET", "/list_docs")
            if success:
                doc_count = response.get("count", 0)
            else:
                doc_count = "Error"
        
        st.metric("Total Documents", doc_count)
    
    # Main content area
    if page == "📄 Upload Documents":
        upload_documents_page()
    elif page == "💬 Ask Questions":
        ask_questions_page()
    elif page == "📋 Manage Documents":
        manage_documents_page()

def upload_documents_page():
    """Document upload page"""
    st.header("📤 Upload PDF Documents")
    
    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=['pdf'],
        accept_multiple_files=True,
        help="Select one or more PDF files to upload"
    )
    
    if uploaded_files:
        st.write(f"Selected {len(uploaded_files)} file(s):")
        for file in uploaded_files:
            st.write(f"- {file.name} ({file.size} bytes)")
    
    if st.button("🚀 Upload Files", disabled=not uploaded_files):
        if uploaded_files:
            with st.spinner("Uploading and processing files..."):
                # Prepare files for upload
                files = [("files", (file.name, file.read(), "application/pdf")) for file in uploaded_files]
                
                success, response = make_api_request("POST", "/upload_pdfs", files=files)
                
                if success:
                    message = response.get("message", "Files uploaded successfully")
                    display_success_message(message)
                    
                    # Reset deletion flag since we have new documents
                    st.session_state.documents_deleted = False
                    # Reset select all state
                    st.session_state.select_all_docs = False
                    
                    # Display processing details
                    if "details" in response:
                        details = response["details"]
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Total Chunks", details.get("total_chunks", 0))
                        with col2:
                            st.metric("Processed Files", details.get("processed_files", 0))
                        with col3:
                            st.metric("Failed Files", details.get("failed_files", 0))
                        
                        # Show successful files
                        if details.get("successes"):
                            st.subheader("✅ Successfully Processed:")
                            for success_item in details["successes"]:
                                st.write(f"- **{success_item['file']}**: {success_item['chunks']} chunks")
                else:
                    error_msg = response.get("error", "Upload failed")
                    display_error_message(f"Upload failed: {error_msg}")

def ask_questions_page():
    """Question and answer page"""
    st.header("💬 Ask Questions")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("sources"):
                with st.expander("📖 View Sources"):
                    for i, source in enumerate(message["sources"], 1):
                        st.write(f"**Source {i}:** {source.get('source_file', 'Unknown')}")
                        st.write(f"Page: {source.get('page_label', 'N/A')}")
                        if source.get('chunk_index') is not None:
                            st.write(f"Chunk: {source.get('chunk_index')}")
                        st.markdown("---")
    
    # Chat input
    if question := st.chat_input("Type your question here..."):
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": question})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(question)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                success, response = make_api_request("POST", "/ask", {"question": question})
                
                if success:
                    answer = response.get("answer", "No answer provided")
                    sources = response.get("sources", [])
                    
                    st.markdown(answer)
                    
                    # Add assistant message to chat
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": answer,
                        "sources": sources
                    })
                    
                    # Display sources
                    if sources:
                        with st.expander("📖 View Sources"):
                            for i, source in enumerate(sources, 1):
                                st.write(f"**Source {i}:** {source.get('source_file', 'Unknown')}")
                                st.write(f"Page: {source.get('page_label', 'N/A')}")
                                if source.get('chunk_index') is not None:
                                    st.write(f"Chunk: {source.get('chunk_index')}")
                                st.markdown("---")
                else:
                    error_msg = response.get("error", "Failed to get answer")
                    st.error(f"Error: {error_msg}")
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": f"Sorry, I encountered an error: {error_msg}"
                    })
    
    # Clear chat button
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

def manage_documents_page():
    """Document management page"""
    st.header("📋 Manage Documents")
    
    # Refresh documents button
    if st.button("🔄 Refresh Document List"):
        st.rerun()
    
    # Get document list
    success, response = make_api_request("GET", "/list_docs")
    
    if success:
        # Check if documents were just deleted via session state
        if st.session_state.get('documents_deleted', False):
            document_ids = []
            doc_count = 0
            # Clear the flag
            st.session_state['documents_deleted'] = False
        else:
            document_ids = response.get("ids", [])
            doc_count = response.get("count", 0)
        
        st.subheader(f"📊 Total Documents: {doc_count}")
        
        if document_ids:
            # Display documents with selection checkboxes
            st.subheader("📄 Document List:")
            
            # Initialize select_all session state
            if 'select_all_docs' not in st.session_state:
                st.session_state.select_all_docs = False
            
            # Select All / Deselect All button
            col_select, col_info = st.columns([2, 3])
            with col_select:
                select_all_label = "☑️ Deselect All" if st.session_state.select_all_docs else "☐️ Select All"
                if st.button(select_all_label, key="select_all_btn"):
                    st.session_state.select_all_docs = not st.session_state.select_all_docs
                    st.rerun()
            
            with col_info:
                if st.session_state.select_all_docs:
                    st.info(f"📁 All {len(document_ids)} documents selected")
                else:
                    st.info("📁 Select documents individually or use Select All")
            
            st.markdown("---")
            
            selected_docs = []
            
            for i, doc_id in enumerate(document_ids):
                col1, col2 = st.columns([1, 4])
                with col1:
                    # Checkbox is checked if select_all is True OR if individually selected
                    checkbox_key = f"doc_{i}"
                    if st.session_state.select_all_docs:
                        is_checked = st.checkbox("", value=True, key=checkbox_key, disabled=True)
                        selected_docs.append(doc_id)
                    else:
                        if st.checkbox("", key=checkbox_key):
                            selected_docs.append(doc_id)
                with col2:
                    st.write(f"**Document ID:** `{doc_id}`")
            
            st.markdown("---")
            
            # Display selection summary
            if selected_docs:
                if st.session_state.select_all_docs:
                    st.success(f"✅ All {len(selected_docs)} documents are selected for deletion")
                else:
                    st.success(f"✅ {len(selected_docs)} document(s) selected for deletion")
            
            # Bulk actions
            col1, col2, col3 = st.columns(3)
            
            with col1:
                delete_button_label = "🗑️ Delete All Selected" if st.session_state.select_all_docs else "🗑️ Delete Selected"
                if st.button(delete_button_label, disabled=not selected_docs):
                    if selected_docs:
                        action_text = "Deleting all documents..." if len(selected_docs) == len(document_ids) else f"Deleting {len(selected_docs)} selected documents..."
                        with st.spinner(action_text):
                            success, response = make_api_request("POST", "/delete_docs", {"ids": selected_docs})
                            
                            if success:
                                message = response.get("message", "Documents deleted successfully")
                                display_success_message(message)
                                # Reset select all state
                                st.session_state.select_all_docs = False
                                # Update session state to reflect partial deletion
                                remaining_count = doc_count - len(selected_docs)
                                if remaining_count <= 0:
                                    st.session_state['documents_deleted'] = True
                                    st.session_state['doc_count'] = 0
                                    st.session_state['document_ids'] = []
                                time.sleep(1)
                                st.rerun()
                            else:
                                error_msg = response.get("error", "Failed to delete documents")
                                display_error_message(f"Delete failed: {error_msg}")
            
    #         with col2:
    #             if st.button("⚠️ Delete All Documents"):
    #                 if st.button("⚠️ Confirm Delete All", key="confirm_delete_all"):
    #                     with st.spinner("Deleting all documents..."):
    #                         success, response = make_api_request("DELETE", "/delete_docs")
                            
    #                         if success:
    #                             message = response.get("message", "All documents deleted successfully")
    #                             display_success_message(message)
    #                             # Reset select all state
    #                             st.session_state.select_all_docs = False
    #                             # Update session state to immediately reflect changes
    #                             st.session_state['documents_deleted'] = True
    #                             st.session_state['doc_count'] = 0
    #                             st.session_state['document_ids'] = []
    #                             time.sleep(1)
    #                             st.rerun()
    #                         else:
    #                             error_msg = response.get("error", "Failed to delete all documents")
    #                             display_error_message(f"Delete failed: {error_msg}")
    #                 st.warning("⚠️ This will delete ALL documents permanently!")
    #     else:
    #         st.info("📭 No documents found. Upload some PDF files to get started!")
            
    # else:
    #     error_msg = response.get("error", "Failed to load documents")
    #     display_error_message(f"Failed to load documents: {error_msg}")

if __name__ == "__main__":
    main()