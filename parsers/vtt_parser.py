"""
VTT Parser Module
Extracts speaker, timestamp, and text from WebVTT (.vtt) files
"""

import re
import webvtt
from typing import List, Dict


def parse_vtt_file(file_content: str) -> List[Dict[str, str]]:
    """
    Parse VTT file content and extract structured data.
    
    Args:
        file_content: String content of the VTT file
        
    Returns:
        List of dictionaries with keys: speaker, timestamp, text
    """
    results = []
    
    try:
        # Save content to temporary file for webvtt-py to parse
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.vtt', delete=False, encoding='utf-8') as tmp_file:
            tmp_file.write(file_content)
            tmp_file_path = tmp_file.name
        
        try:
            # Parse VTT file
            vtt = webvtt.read(tmp_file_path)
            
            for caption in vtt:
                # Extract speaker from voice tag if present
                speaker = extract_speaker(caption.text)
                
                # Get timestamp (start time)
                timestamp = caption.start
                
                # Get clean text (remove speaker tags)
                text = clean_text(caption.text)
                
                if text.strip():  # Only add if there's actual text
                    results.append({
                        'speaker': speaker,
                        'timestamp': timestamp,
                        'text': text
                    })
        finally:
            # Clean up temporary file
            os.unlink(tmp_file_path)
            
    except Exception as e:
        raise ValueError(f"Error parsing VTT file: {str(e)}")
    
    return results


def extract_speaker(text: str) -> str:
    """
    Extract speaker name from VTT voice tags or text patterns.
    
    Supports formats:
    - <v Speaker Name>text
    - [Speaker Name]: text
    - Speaker Name: text
    """
    # Check for voice tag: <v Speaker Name>
    voice_match = re.match(r'<v\s+([^>]+)>', text)
    if voice_match:
        return voice_match.group(1).strip()
    
    # Check for [Speaker]: or Speaker: patterns
    speaker_match = re.match(r'\[?([^\]:\n]+)\]?\s*:\s*', text)
    if speaker_match:
        return speaker_match.group(1).strip()
    
    # Default to "Unknown Speaker" if no speaker found
    return "Unknown Speaker"


def clean_text(text: str) -> str:
    """
    Remove speaker tags and clean up the text.
    """
    # Remove voice tags
    text = re.sub(r'<v\s+[^>]+>', '', text)
    text = re.sub(r'</v>', '', text)
    
    # Remove speaker labels at the start
    text = re.sub(r'^\[?[^\]:\n]+\]?\s*:\s*', '', text)
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    return text.strip()


def format_timestamp(timestamp: str) -> str:
    """
    Format timestamp to HH:MM:SS format.
    """
    try:
        # VTT timestamps are already in HH:MM:SS.mmm format
        # Extract just HH:MM:SS
        if '.' in timestamp:
            return timestamp.split('.')[0]
        return timestamp
    except:
        return timestamp

# Made with Bob
