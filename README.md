# RAG Document Assistant Frontend

A modern Streamlit-based frontend for your RAG (Retrieval-Augmented Generation) application that allows users to upload PDF documents, ask questions, and manage their document collection.

## � Related Repositories

**Backend API**: This frontend requires the RAG backend server to function. You can find the backend implementation at:
📡 **[RAG Backend Repository](https://github.com/Paras-codes/AskPdf.git)**

> **Note**: Make sure to set up and run the backend server first before using this frontend application.

## �🚀 Features

- **📄 Document Upload**: Upload multiple PDF files with real-time processing feedback
- **💬 Interactive Chat**: Ask questions about your documents with AI-powered responses
- **📋 Document Management**: View, select, and delete documents from your knowledge base
- **🎨 Modern UI**: Clean, responsive interface with custom styling
- **⚡ Real-time Updates**: Live document counts and processing status
- **🔍 Source Attribution**: View source documents for each answer

## 🛠️ Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd Ragfrontend
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Access the application**
   Open your browser and navigate to `http://localhost:8501`

## 📋 API Endpoints

The application integrates with the following API endpoints:

### 1. Upload PDFs
- **Endpoint**: `POST http://3.27.217.91:8000/upload_pdfs`
- **Purpose**: Upload and process PDF documents
- **Request**: Multipart form with PDF files
- **Response**: Processing results with chunk counts

### 2. Ask Questions
- **Endpoint**: `POST http://3.27.217.91:8000/ask`
- **Purpose**: Ask questions about uploaded documents
- **Request**: JSON with question string
- **Response**: AI-generated answer with source documents

### 3. List Documents
- **Endpoint**: `GET http://3.27.217.91:8000/list_docs`
- **Purpose**: Get list of all uploaded documents
- **Response**: Document IDs and count

### 4. Delete Specific Documents
- **Endpoint**: `POST http://3.27.217.91:8000/delete_docs`
- **Purpose**: Delete selected documents by ID
- **Request**: JSON with array of document IDs
- **Response**: Deletion confirmation

### 5. Delete All Documents
- **Endpoint**: `DELETE http://3.27.217.91:8000/delete_docs`
- **Purpose**: Delete all documents from the knowledge base
- **Response**: Deletion confirmation with count

## 🎯 Usage Guide

### Uploading Documents
1. Navigate to the "📄 Upload Documents" page
2. Select one or more PDF files using the file uploader
3. Click "🚀 Upload Files" to process the documents
4. View processing results including chunk counts and success status

### Asking Questions
1. Go to the "💬 Ask Questions" page
2. Type your question in the chat input
3. View the AI-generated answer
4. Expand the "📖 View Sources" section to see source documents
5. Continue the conversation with follow-up questions

### Managing Documents
1. Visit the "📋 Manage Documents" page
2. View all uploaded documents with their IDs
3. Select specific documents using checkboxes
4. Use "🗑️ Delete Selected" to remove chosen documents
5. Use "⚠️ Delete All Documents" to clear the entire knowledge base (with confirmation)

## 🏗️ Architecture

### File Structure
```
Ragfrontend/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Key Components

#### `app.py`
- **Main Application**: Entry point with page routing and navigation
- **API Integration**: Helper functions for making HTTP requests
- **UI Components**: Custom styled components for better user experience
- **State Management**: Session state handling for chat history and documents
- **Error Handling**: Comprehensive error handling with user-friendly messages

#### Key Functions
- `make_api_request()`: Generic API request handler with error handling
- `upload_documents_page()`: File upload interface and processing
- `ask_questions_page()`: Chat interface with conversation history
- `manage_documents_page()`: Document listing and deletion interface
- `display_*_message()`: Custom styled message components

## 🎨 UI Features

- **Responsive Design**: Works on desktop and mobile devices
- **Custom Styling**: Professional appearance with branded colors
- **Interactive Elements**: Hover effects, loading spinners, and animations
- **Status Indicators**: Real-time feedback for all operations
- **Sidebar Navigation**: Easy access to all features
- **Error Handling**: User-friendly error messages and recovery options

## 🔧 Configuration

### API Base URL
The application is pre-configured to use:
```python
API_BASE_URL = "http://3.27.217.91:8000"
```

To change the API endpoint, modify the `API_BASE_URL` variable in `app.py`.

### Customization
- **Styling**: Modify the CSS in the `st.markdown()` section
- **Colors**: Update the color scheme in the custom CSS
- **Layout**: Adjust column ratios and component spacing
- **Features**: Add new pages by extending the navigation radio button options

## 🚨 Error Handling

The application includes comprehensive error handling for:
- Network connectivity issues
- API endpoint failures
- Invalid file uploads
- JSON parsing errors
- User input validation

All errors are displayed with user-friendly messages and suggested actions.

## 📊 Monitoring

The sidebar displays real-time statistics:
- Total document count
- Processing status
- Quick access navigation

## 🔐 Security Considerations

- File type validation (PDF only)
- Request timeout handling
- Input sanitization
- Error message filtering (no sensitive data exposure)

## 🐛 Troubleshooting

### Common Issues

1. **Connection Error**: Verify the API server is running and accessible
2. **File Upload Fails**: Check file size limits and PDF format
3. **No Response**: Ensure documents are uploaded before asking questions
4. **Styling Issues**: Clear browser cache and refresh the page

### Debug Mode
To enable debug information, add this to the top of `app.py`:
```python
import streamlit as st
st.set_option('client.showErrorDetails', True)
```

## 📈 Performance Tips

- Upload smaller PDF files for faster processing
- Use specific questions for better answers
- Regularly clean up unused documents
- Monitor document count in the sidebar

## 🤝 Contributing

Feel free to contribute by:
- Adding new features
- Improving the UI/UX
- Enhancing error handling
- Adding tests
- Improving documentation

## 📄 License

This project is open source and available under the MIT License.