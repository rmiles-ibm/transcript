"""
Transcript Converter - Streamlit Application
Convert VTT and DOCX transcript files to CSV with keyword extraction
"""

import streamlit as st
import pandas as pd
import io
from parsers import parse_vtt_file, parse_docx_file, extract_tables
from keyword_extractor import KeywordExtractor


# Page configuration
st.set_page_config(
    page_title="Transcript Converter",
    page_icon="📝",
    layout="wide"
)

# Initialize keyword extractor
@st.cache_resource
def get_keyword_extractor():
    """Initialize and cache the keyword extractor"""
    return KeywordExtractor()


def process_vtt_file(uploaded_file):
    """Process VTT file and return structured data"""
    try:
        # Read file content as string
        content = uploaded_file.read().decode('utf-8')
        
        # Parse VTT file
        data = parse_vtt_file(content)
        
        if not data:
            st.error("No data found in VTT file. Please check the file format.")
            return None
        
        return data
    except Exception as e:
        st.error(f"Error processing VTT file: {str(e)}")
        return None


def process_docx_file(uploaded_file):
    """Process DOCX file and return structured data"""
    try:
        # Read file content as bytes
        content = uploaded_file.read()
        
        # Try parsing as regular paragraphs first
        data = parse_docx_file(content)
        
        # If no data found, try extracting from tables
        if not data:
            data = extract_tables(content)
        
        if not data:
            st.error("No transcript data found in DOCX file. Please check the file format.")
            return None
        
        return data
    except Exception as e:
        st.error(f"Error processing DOCX file: {str(e)}")
        return None


def add_keywords_to_data(data, extractor):
    """Add keyword column to transcript data"""
    try:
        # Extract keywords per segment
        for row in data:
            keywords = extractor.extract_per_segment(row['text'])
            row['keywords'] = keywords
        
        return data
    except Exception as e:
        st.warning(f"Keyword extraction failed: {str(e)}. Proceeding without keywords.")
        # Add empty keywords column
        for row in data:
            row['keywords'] = ''
        return data


def convert_to_csv(data):
    """Convert data to CSV format"""
    df = pd.DataFrame(data)
    
    # Ensure columns are in the right order
    columns = ['speaker', 'timestamp', 'text', 'keywords']
    df = df[[col for col in columns if col in df.columns]]
    
    # Rename columns for better readability
    df.columns = ['Speaker', 'Timestamp', 'Text', 'Keywords']
    
    return df


def main():
    """Main application"""
    
    # Header
    st.title("📝 Transcript Converter")
    st.markdown("""
    Convert your transcript files (.vtt or .docx) to CSV format with automatic keyword extraction.
    
    **Features:**
    - Support for VTT (WebVTT) and DOCX (Word) files
    - Extracts Speaker, Timestamp, and Text
    - Automatic keyword extraction (Tools, Companies, Technical Terms, Topics)
    - Download results as CSV
    """)
    
    st.divider()
    
    # File upload section
    st.subheader("📤 Upload Transcript File")
    
    uploaded_file = st.file_uploader(
        "Choose a VTT or DOCX file",
        type=['vtt', 'docx'],
        help="Upload a transcript file in VTT or DOCX format"
    )
    
    if uploaded_file is not None:
        # Display file info
        file_details = {
            "Filename": uploaded_file.name,
            "File Size": f"{uploaded_file.size / 1024:.2f} KB",
            "File Type": uploaded_file.type
        }
        
        with st.expander("📋 File Details", expanded=False):
            for key, value in file_details.items():
                st.text(f"{key}: {value}")
        
        # Process button
        if st.button("🔄 Process File", type="primary"):
            with st.spinner("Processing transcript..."):
                # Determine file type and process accordingly
                file_extension = uploaded_file.name.split('.')[-1].lower()
                
                if file_extension == 'vtt':
                    data = process_vtt_file(uploaded_file)
                elif file_extension == 'docx':
                    data = process_docx_file(uploaded_file)
                else:
                    st.error("Unsupported file type. Please upload a .vtt or .docx file.")
                    return
                
                if data:
                    # Extract keywords
                    st.info("Extracting keywords...")
                    extractor = get_keyword_extractor()
                    data = add_keywords_to_data(data, extractor)
                    
                    # Convert to DataFrame
                    df = convert_to_csv(data)
                    
                    # Store in session state
                    st.session_state['processed_data'] = df
                    st.session_state['original_filename'] = uploaded_file.name
                    
                    st.success(f"✅ Successfully processed {len(df)} transcript segments!")
    
    # Display results if available
    if 'processed_data' in st.session_state:
        st.divider()
        st.subheader("📊 Preview Results")
        
        df = st.session_state['processed_data']
        
        # Display statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Segments", len(df))
        with col2:
            unique_speakers = df['Speaker'].nunique()
            st.metric("Unique Speakers", unique_speakers)
        with col3:
            total_words = df['Text'].str.split().str.len().sum()
            st.metric("Total Words", f"{total_words:,}")
        
        # Display data table
        st.dataframe(
            df,
            use_container_width=True,
            height=400
        )
        
        # Download section
        st.divider()
        st.subheader("💾 Download CSV")
        
        # Convert DataFrame to CSV
        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)
        csv_data = csv_buffer.getvalue()
        
        # Generate filename
        original_name = st.session_state['original_filename']
        base_name = original_name.rsplit('.', 1)[0]
        csv_filename = f"{base_name}_converted.csv"
        
        # Download button
        st.download_button(
            label="📥 Download CSV File",
            data=csv_data,
            file_name=csv_filename,
            mime="text/csv",
            type="primary"
        )
        
        st.success(f"Ready to download: {csv_filename}")
    
    # Footer
    st.divider()
    st.markdown("""
    ### 📖 Supported File Formats
    
    **VTT (WebVTT):**
    ```
    WEBVTT
    
    00:00:01.000 --> 00:00:05.000
    <v Speaker 1>Hello, welcome to the meeting.
    ```
    
    **DOCX (Word):**
    - Format: `Speaker [HH:MM:SS]: Text`
    - Format: `Speaker: Text`
    - Tables with Speaker, Timestamp, Text columns
    
    ### 🏷️ Keyword Categories
    - **Tools/Software**: Programming languages, platforms, applications
    - **Companies/Brands**: Organization names, product brands
    - **Technical Terms**: Industry terminology, acronyms
    - **Topics**: Key themes and subjects discussed
    """)


if __name__ == "__main__":
    main()

# Made with Bob
