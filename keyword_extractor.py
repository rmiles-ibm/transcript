"""
Keyword Extraction Module
Uses NLP to extract categorized keywords from transcript text
"""

import re
from typing import List, Dict, Set
from collections import Counter


# Common tools and software names to look for
KNOWN_TOOLS = {
    'python', 'java', 'javascript', 'typescript', 'react', 'angular', 'vue',
    'node', 'nodejs', 'django', 'flask', 'fastapi', 'express',
    'docker', 'kubernetes', 'aws', 'azure', 'gcp', 'google cloud',
    'github', 'gitlab', 'bitbucket', 'jira', 'confluence',
    'slack', 'teams', 'zoom', 'figma', 'sketch',
    'postgresql', 'mysql', 'mongodb', 'redis', 'elasticsearch',
    'jenkins', 'circleci', 'travis', 'terraform', 'ansible',
    'vscode', 'visual studio', 'intellij', 'pycharm', 'webstorm',
    'git', 'svn', 'mercurial', 'npm', 'yarn', 'pip', 'maven', 'gradle',
    'linux', 'windows', 'macos', 'ubuntu', 'centos', 'debian',
    'api', 'rest', 'graphql', 'grpc', 'soap', 'json', 'xml',
    'html', 'css', 'sass', 'less', 'webpack', 'babel', 'eslint',
    'jupyter', 'pandas', 'numpy', 'tensorflow', 'pytorch', 'scikit-learn',
    'tableau', 'powerbi', 'looker', 'metabase', 'grafana',
    'salesforce', 'hubspot', 'marketo', 'mailchimp', 'sendgrid',
    'stripe', 'paypal', 'square', 'shopify', 'woocommerce',
    'wordpress', 'drupal', 'joomla', 'magento', 'prestashop'
}

# Common company/brand indicators
COMPANY_INDICATORS = {
    'inc', 'corp', 'corporation', 'llc', 'ltd', 'limited', 'co',
    'technologies', 'systems', 'solutions', 'software', 'labs'
}


class KeywordExtractor:
    """Extract and categorize keywords from text"""
    
    def __init__(self):
        self.nlp = None
        self._load_spacy_model()
    
    def _load_spacy_model(self):
        """Load spaCy model for NLP processing"""
        try:
            import spacy
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except OSError:
                # Model not installed, use basic extraction
                print("Warning: spaCy model not found. Using basic keyword extraction.")
                self.nlp = None
        except ImportError:
            print("Warning: spaCy not installed. Using basic keyword extraction.")
            self.nlp = None
    
    def extract_keywords(self, text: str) -> Dict[str, List[str]]:
        """
        Extract categorized keywords from text.
        
        Returns:
            Dictionary with categories: tools, companies, technical_terms, topics
        """
        if self.nlp:
            return self._extract_with_nlp(text)
        else:
            return self._extract_basic(text)
    
    def _extract_with_nlp(self, text: str) -> Dict[str, List[str]]:
        """Extract keywords using spaCy NLP"""
        doc = self.nlp(text)
        
        tools = set()
        companies = set()
        technical_terms = set()
        topics = set()
        
        # Extract named entities
        for ent in doc.ents:
            entity_text = ent.text.lower()
            
            if ent.label_ == "ORG":
                companies.add(ent.text)
            elif ent.label_ == "PRODUCT":
                tools.add(ent.text)
            elif ent.label_ in ["WORK_OF_ART", "EVENT", "LAW"]:
                topics.add(ent.text)
        
        # Extract noun chunks for topics
        for chunk in doc.noun_chunks:
            if len(chunk.text.split()) <= 3:  # Keep phrases short
                topics.add(chunk.text)
        
        # Check for known tools
        text_lower = text.lower()
        for tool in KNOWN_TOOLS:
            if re.search(r'\b' + re.escape(tool) + r'\b', text_lower):
                tools.add(tool.title())
        
        # Extract technical terms (capitalized words, acronyms)
        technical_terms.update(self._extract_technical_terms(text))
        
        # Extract potential company names
        companies.update(self._extract_company_names(text))
        
        return {
            'tools': sorted(list(tools))[:10],  # Limit to top 10
            'companies': sorted(list(companies))[:10],
            'technical_terms': sorted(list(technical_terms))[:10],
            'topics': sorted(list(topics))[:10]
        }
    
    def _extract_basic(self, text: str) -> Dict[str, List[str]]:
        """Basic keyword extraction without NLP"""
        tools = set()
        companies = set()
        technical_terms = set()
        topics = set()
        
        # Check for known tools
        text_lower = text.lower()
        for tool in KNOWN_TOOLS:
            if re.search(r'\b' + re.escape(tool) + r'\b', text_lower):
                tools.add(tool.title())
        
        # Extract technical terms
        technical_terms.update(self._extract_technical_terms(text))
        
        # Extract potential company names
        companies.update(self._extract_company_names(text))
        
        # Extract important words as topics (nouns, proper nouns)
        words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        topics.update(words[:10])
        
        return {
            'tools': sorted(list(tools))[:10],
            'companies': sorted(list(companies))[:10],
            'technical_terms': sorted(list(technical_terms))[:10],
            'topics': sorted(list(topics))[:10]
        }
    
    def _extract_technical_terms(self, text: str) -> Set[str]:
        """Extract technical terms (acronyms, camelCase, etc.)"""
        terms = set()
        
        # Find acronyms (2+ uppercase letters)
        acronyms = re.findall(r'\b[A-Z]{2,}\b', text)
        terms.update(acronyms)
        
        # Find camelCase words
        camel_case = re.findall(r'\b[a-z]+[A-Z][a-zA-Z]*\b', text)
        terms.update(camel_case)
        
        # Find technical patterns (e.g., "API", "SDK", "UI/UX")
        technical_patterns = re.findall(r'\b[A-Z]+/[A-Z]+\b', text)
        terms.update(technical_patterns)
        
        return terms
    
    def _extract_company_names(self, text: str) -> Set[str]:
        """Extract potential company/brand names"""
        companies = set()
        
        # Find capitalized words followed by company indicators
        pattern = r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s+(?:' + '|'.join(COMPANY_INDICATORS) + r')\b'
        matches = re.findall(pattern, text, re.IGNORECASE)
        companies.update(matches)
        
        # Find sequences of capitalized words (potential brand names)
        brand_pattern = r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2}\b'
        brands = re.findall(brand_pattern, text)
        # Filter out common phrases
        common_phrases = {'The Company', 'This Week', 'Next Month', 'Last Year'}
        companies.update([b for b in brands if b not in common_phrases])
        
        return companies
    
    def extract_from_transcript(self, transcript_data: List[Dict[str, str]]) -> List[str]:
        """
        Extract keywords from entire transcript and return as comma-separated string per row.
        
        Args:
            transcript_data: List of dicts with 'text' key
            
        Returns:
            List of keyword strings (one per transcript row)
        """
        # Combine all text for global keyword extraction
        all_text = ' '.join([row['text'] for row in transcript_data])
        global_keywords = self.extract_keywords(all_text)
        
        # Create a flat list of all keywords
        all_keywords = []
        for category, keywords in global_keywords.items():
            all_keywords.extend([f"{kw} ({category})" for kw in keywords])
        
        # For now, return the same keywords for each row
        # In a more advanced version, we could extract keywords per segment
        keyword_string = ', '.join(all_keywords) if all_keywords else ''
        
        return [keyword_string] * len(transcript_data)
    
    def extract_per_segment(self, text: str) -> str:
        """
        Extract keywords from a single text segment.
        
        Returns:
            Comma-separated string of keywords with categories
        """
        keywords = self.extract_keywords(text)
        
        all_keywords = []
        for category, kw_list in keywords.items():
            if kw_list:
                # Add category label to each keyword
                category_label = category.replace('_', ' ').title()
                all_keywords.extend([f"{kw} ({category_label})" for kw in kw_list[:3]])  # Top 3 per category
        
        return ', '.join(all_keywords) if all_keywords else ''

# Made with Bob
