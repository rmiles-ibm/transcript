# 📝 Transcript Converter

A web-based tool that converts transcript files (.vtt and .docx) to CSV format with automatic keyword extraction.

## ✨ Features

- **Multiple Format Support**: Upload VTT (WebVTT) or DOCX (Word) transcript files
- **Automatic Parsing**: Extracts Speaker, Timestamp, and Text from transcripts
- **Keyword Extraction**: AI-powered extraction of:
  - Tools/Software names (Python, Docker, AWS, etc.)
  - Company/Brand names
  - Technical terms and acronyms
  - General topics and themes
- **CSV Export**: Download processed transcripts as CSV files
- **User-Friendly Interface**: Simple drag-and-drop file upload
- **Preview Results**: View parsed data before downloading

## 🚀 Quick Start

### Option 1: Use the Hosted Version (Recommended)

Simply visit the deployed application URL (will be provided after deployment to Streamlit Cloud).

### Option 2: Run Locally

#### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

#### Installation Steps

1. **Clone or download this repository**

```bash
cd transcript-converter
```

2. **Create a virtual environment** (recommended)

```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

Note: The spaCy language model will be installed automatically. If it fails, run:

```bash
python -m spacy download en_core_web_sm
```

4. **Run the application**

```bash
streamlit run app.py
```

5. **Open your browser**

The app will automatically open at `http://localhost:8501`

## 📖 How to Use

### Step 1: Upload Your File

- Click the "Browse files" button or drag and drop your transcript file
- Supported formats: `.vtt` or `.docx`

### Step 2: Process the File

- Click the "Process File" button
- Wait for the parsing and keyword extraction to complete

### Step 3: Review Results

- View the preview table showing all extracted data
- Check the statistics (total segments, unique speakers, word count)

### Step 4: Download CSV

- Click the "Download CSV File" button
- Save the converted file to your computer

## 📄 Supported File Formats

### VTT (WebVTT) Format

```
WEBVTT

00:00:01.000 --> 00:00:05.000
<v Speaker Name>This is what they said.

00:00:05.500 --> 00:00:10.000
<v Another Speaker>This is their response.
```

### DOCX (Word) Format

The tool supports multiple DOCX formats:

**Format 1: Speaker with timestamp in brackets**
```
John Smith [00:01:23]: This is what I said.
Sarah Johnson [00:02:45]: This is my response.
```

**Format 2: Speaker with timestamp in parentheses**
```
John Smith (00:01:23): This is what I said.
Sarah Johnson (00:02:45): This is my response.
```

**Format 3: Timestamp first**
```
00:01:23 - John Smith: This is what I said.
00:02:45 - Sarah Johnson: This is my response.
```

**Format 4: Simple speaker labels (no timestamp)**
```
John Smith: This is what I said.
Sarah Johnson: This is my response.
```

**Format 5: Tables**

Tables with columns: Speaker | Timestamp | Text

## 🏷️ Keyword Extraction

The tool automatically extracts and categorizes keywords:

### Tools/Software
- Programming languages (Python, JavaScript, Java, etc.)
- Frameworks (React, Django, Flask, etc.)
- Platforms (AWS, Azure, Docker, Kubernetes, etc.)
- Development tools (Git, GitHub, VS Code, etc.)

### Companies/Brands
- Organization names
- Product brands
- Service providers

### Technical Terms
- Acronyms (API, SDK, UI/UX, etc.)
- Industry terminology
- Technical patterns

### Topics
- Key themes discussed
- Important concepts
- Subject matter

## 📊 Output Format

The CSV file contains the following columns:

| Column | Description |
|--------|-------------|
| Speaker | Name or identifier of the speaker |
| Timestamp | Time when the segment occurred (HH:MM:SS) |
| Text | The actual transcript text |
| Keywords | Extracted keywords with categories |

Example output:
```csv
Speaker,Timestamp,Text,Keywords
John Smith,00:00:01,"Hello everyone, welcome to the meeting","Python (Tools), AWS (Tools), Meeting (Topics)"
Sarah Johnson,00:00:05,"Let's discuss the project timeline","Project (Topics), Timeline (Topics)"
```

## 🌐 Deploying to Streamlit Cloud (Free Hosting)

### Prerequisites

1. A GitHub account
2. Your code pushed to a GitHub repository

### Deployment Steps

1. **Push your code to GitHub**

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/transcript-converter.git
git push -u origin main
```

2. **Sign up for Streamlit Cloud**

- Go to [share.streamlit.io](https://share.streamlit.io)
- Sign in with your GitHub account

3. **Deploy your app**

- Click "New app"
- Select your repository: `yourusername/transcript-converter`
- Set the main file path: `app.py`
- Click "Deploy"

4. **Share with your team**

- Once deployed, you'll get a URL like: `https://yourusername-transcript-converter.streamlit.app`
- Share this URL with your teammates
- No installation required for them!

### Updating the App

Any changes you push to GitHub will automatically update the deployed app.

## 🔧 Troubleshooting

### Issue: "spaCy model not found"

**Solution:**
```bash
python -m spacy download en_core_web_sm
```

### Issue: "Module not found" errors

**Solution:**
```bash
pip install -r requirements.txt --upgrade
```

### Issue: VTT file not parsing correctly

**Solution:**
- Ensure the file starts with "WEBVTT"
- Check that timestamps are in the format HH:MM:SS.mmm
- Verify speaker tags use `<v Speaker Name>` format

### Issue: DOCX file not parsing correctly

**Solution:**
- Ensure speakers are followed by a colon `:`
- Check that the format matches one of the supported formats
- Try using a table format if paragraph format doesn't work

## 📁 Project Structure

```
transcript-converter/
├── app.py                      # Main Streamlit application
├── parsers/
│   ├── __init__.py
│   ├── vtt_parser.py          # VTT file parsing
│   └── docx_parser.py         # DOCX file parsing
├── keyword_extractor.py        # Keyword extraction logic
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore rules
├── README.md                   # This file
└── sample_files/
    ├── sample.vtt             # Example VTT file
    └── sample.docx            # Example DOCX file
```

## 🤝 Contributing

Feel free to submit issues or pull requests to improve the tool!

## 📝 License

This project is open source and available for use by your team.

## 💡 Tips

- **Batch Processing**: Upload and process multiple files one at a time
- **Large Files**: The tool can handle transcripts of any length
- **Keyword Accuracy**: The more context in the transcript, the better the keyword extraction
- **Custom Keywords**: Edit the `KNOWN_TOOLS` list in `keyword_extractor.py` to add domain-specific terms

## 🆘 Support

If you encounter any issues:

1. Check the troubleshooting section above
2. Review the sample files for format examples
3. Ensure your Python version is 3.9 or higher
4. Verify all dependencies are installed correctly

## 🔄 Version History

- **v1.0.0** - Initial release
  - VTT and DOCX parsing
  - Keyword extraction
  - CSV export
  - Streamlit web interface

---

Made with ❤️ for easy transcript processing