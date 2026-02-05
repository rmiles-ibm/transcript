"""
DOCX Parser Module
Extracts speaker, timestamp, and text from Word (.docx) transcript files
"""

import re
from docx import Document
from typing import List, Dict
import io


def parse_docx_file(file_bytes: bytes) -> List[Dict[str, str]]:
    """
    Parse DOCX file content and extract structured data.
    
    Expected format:
    - Speaker Name [HH:MM:SS]: Text
    - Speaker Name: Text
    - [HH:MM:SS] Speaker Name: Text
    
    Args:
        file_bytes: Bytes content of the DOCX file
        
    Returns:
        List of dictionaries with keys: speaker, timestamp, text
    """
    results = []
    
    try:
        # Load document from bytes
        doc = Document(io.BytesIO(file_bytes))
        
        # Process each paragraph
        for para in doc.paragraphs:
            text = para.text.strip()
            
            if not text:
                continue
            
            # Try to extract speaker, timestamp, and text
            parsed = parse_line(text)
            
            if parsed and parsed['text']:
                results.append(parsed)
                
    except Exception as e:
        raise ValueError(f"Error parsing DOCX file: {str(e)}")
    
    return results


def parse_line(line: str) -> Dict[str, str]:
    """
    Parse a single line to extract speaker, timestamp, and text.
    
    Supports multiple formats:
    1. Speaker [HH:MM:SS]: Text
    2. [HH:MM:SS] Speaker: Text
    3. Speaker (HH:MM:SS): Text
    4. Speaker: Text
    5. HH:MM:SS - Speaker: Text
    """
    speaker = "Unknown Speaker"
    timestamp = ""
    text = line
    
    # Pattern 1: Speaker [HH:MM:SS]: Text
    match = re.match(r'^([^[\]:]+)\s*\[([0-9:]+)\]\s*:\s*(.+)$', line)
    if match:
        speaker = match.group(1).strip()
        timestamp = format_timestamp(match.group(2))
        text = match.group(3).strip()
        return {'speaker': speaker, 'timestamp': timestamp, 'text': text}
    
    # Pattern 2: [HH:MM:SS] Speaker: Text
    match = re.match(r'^\[([0-9:]+)\]\s*([^:]+):\s*(.+)$', line)
    if match:
        timestamp = format_timestamp(match.group(1))
        speaker = match.group(2).strip()
        text = match.group(3).strip()
        return {'speaker': speaker, 'timestamp': timestamp, 'text': text}
    
    # Pattern 3: Speaker (HH:MM:SS): Text
    match = re.match(r'^([^(]+)\s*\(([0-9:]+)\)\s*:\s*(.+)$', line)
    if match:
        speaker = match.group(1).strip()
        timestamp = format_timestamp(match.group(2))
        text = match.group(3).strip()
        return {'speaker': speaker, 'timestamp': timestamp, 'text': text}
    
    # Pattern 4: HH:MM:SS - Speaker: Text
    match = re.match(r'^([0-9:]+)\s*[-–—]\s*([^:]+):\s*(.+)$', line)
    if match:
        timestamp = format_timestamp(match.group(1))
        speaker = match.group(2).strip()
        text = match.group(3).strip()
        return {'speaker': speaker, 'timestamp': timestamp, 'text': text}
    
    # Pattern 5: Speaker: Text (no timestamp)
    match = re.match(r'^([^:]+):\s*(.+)$', line)
    if match:
        speaker = match.group(1).strip()
        text = match.group(2).strip()
        return {'speaker': speaker, 'timestamp': timestamp, 'text': text}
    
    # If no pattern matches, treat entire line as text
    return {'speaker': speaker, 'timestamp': timestamp, 'text': text}


def format_timestamp(timestamp: str) -> str:
    """
    Format timestamp to HH:MM:SS format.
    Handles various input formats like MM:SS, H:MM:SS, HH:MM:SS
    """
    try:
        parts = timestamp.split(':')
        
        if len(parts) == 2:
            # MM:SS format - add 00 hours
            return f"00:{parts[0].zfill(2)}:{parts[1].zfill(2)}"
        elif len(parts) == 3:
            # HH:MM:SS format - ensure zero padding
            return f"{parts[0].zfill(2)}:{parts[1].zfill(2)}:{parts[2].zfill(2)}"
        else:
            return timestamp
    except:
        return timestamp


def extract_tables(file_bytes: bytes) -> List[Dict[str, str]]:
    """
    Extract data from tables in DOCX file if present.
    Useful for transcripts formatted as tables.
    """
    results = []
    
    try:
        doc = Document(io.BytesIO(file_bytes))
        
        for table in doc.tables:
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells]
                
                # Skip header rows or empty rows
                if not any(cells) or cells[0].lower() in ['speaker', 'timestamp', 'time']:
                    continue
                
                # Assume format: [Speaker, Timestamp, Text] or [Timestamp, Speaker, Text]
                if len(cells) >= 3:
                    # Try to determine which column is which
                    if re.match(r'[0-9:]+', cells[0]):
                        # First column is timestamp
                        timestamp = format_timestamp(cells[0])
                        speaker = cells[1]
                        text = ' '.join(cells[2:])
                    else:
                        # First column is speaker
                        speaker = cells[0]
                        timestamp = format_timestamp(cells[1]) if re.match(r'[0-9:]+', cells[1]) else ""
                        text = ' '.join(cells[2:]) if len(cells) > 2 else cells[1]
                    
                    if text:
                        results.append({
                            'speaker': speaker,
                            'timestamp': timestamp,
                            'text': text
                        })
                        
    except Exception as e:
        # If table extraction fails, return empty list
        pass
    
    return results

# Made with Bob
