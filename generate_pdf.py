
import os
import re
from fpdf import FPDF

# --------------------------
# Configuration & Helpers
# --------------------------

COLORS = {
    'primary': (0, 70, 140),     # Professional Blue
    'secondary': (0, 100, 180),  # Lighter Blue
    'text': (0, 0, 0),       # Black
    'gray': (100, 100, 100),   # Gray
    'code_bg': (245, 245, 245) # Light Gray
}

def sanitize_text(text):
    """Clean text for Latin-1 encoding."""
    replacements = {
        '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
        '\u2022': '-', '\u2013': '-', '\u2014': '-'
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text.encode('latin-1', 'replace').decode('latin-1')

class ProfessionalPDF(FPDF):
    def __init__(self, toc_data=None):
        super().__init__()
        self.toc_data = toc_data if toc_data else []
        self.collecting_toc = (toc_data is None)
        self.current_toc = [] # To store (Title, Page) during this run
        
    def header(self):
        if self.page_no() == 1:
            return # No header on cover page
        self.set_font('Arial', 'B', 10)
        self.set_text_color(*COLORS['gray'])
        self.cell(0, 10, 'Agent Tina - Project Documentation', 0, 0, 'R')
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(*COLORS['gray'])
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def add_section_title(self, title, level=1):
        """Adds a section title and records it for TOC"""
        original_title = title
        
        if level == 1:
            self.add_page() # H1 always starts new page
            self.set_font("Arial", 'B', 22)
            self.set_text_color(*COLORS['primary'])
            self.cell(0, 10, title, 0, 1, 'L')
            self.set_line_width(0.5)
            self.set_draw_color(*COLORS['primary'])
            self.line(self.get_x(), self.get_y(), 190, self.get_y())
            self.ln(10)
            
            # Record for TOC (Only H1s and maybe H2s)
            self.current_toc.append((title, self.page_no()))
            
        elif level == 2:
            self.ln(5)
            self.set_font("Arial", 'B', 16)
            self.set_text_color(*COLORS['secondary'])
            self.cell(0, 8, title, 0, 1, 'L')
            self.ln(2)
            
            # Optional: Add H2 to TOC? User said "Table of content... with table format".
            # Let's include H2 indented
            self.current_toc.append(("  " + title, self.page_no()))
            
        elif level == 3:
            self.ln(3)
            self.set_font("Arial", 'B', 12)
            self.set_text_color(50, 50, 50)
            self.cell(0, 6, title, 0, 1, 'L')
            self.ln(1)

    def render_toc_page(self):
        """Renders the Table of Contents page."""
        self.add_page()
        self.set_font("Arial", 'B', 24)
        self.set_text_color(*COLORS['primary'])
        self.cell(0, 15, "Table of Contents", 0, 1, 'C')
        self.ln(10)
        
        self.set_font("Arial", 'B', 12)
        self.set_fill_color(240, 240, 240)
        self.set_text_color(0, 0, 0)
        
        # Table Header
        self.cell(150, 10, "Section", 1, 0, 'L', True)
        self.cell(30, 10, "Page", 1, 1, 'C', True)
        
        self.set_font("Arial", '', 11)
        
        for title, page in self.toc_data:
            # Skip Cover Letter from TOC if desired, or keep it.
            # Indentation handling
            if title.startswith("  "):
                display_title = "    " + title.strip()
                is_bold = False
            else:
                display_title = title
                is_bold = True
                
            if is_bold:
                self.set_font("Arial", 'B', 11)
            else:
                self.set_font("Arial", '', 11)
                
            self.cell(150, 8, display_title, 1, 0, 'L')
            self.cell(30, 8, str(page), 1, 1, 'C')


def parse_markdown_to_pdf(pdf_obj, md_file):
    """Parses markdown and calls usage methods on pdf_obj."""
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    in_code_block = False
    
    for line in lines:
        line = line.strip()
        line = sanitize_text(line)
        
        # Skip horizontal rules for cleanliness
        if line.startswith('---'):
            continue
            
        # Code Blocks
        if line.startswith('```'):
            in_code_block = not in_code_block
            if in_code_block:
                pdf_obj.ln(2)
                pdf_obj.set_font("Courier", '', 9)
                pdf_obj.set_fill_color(*COLORS['code_bg'])
            else:
                pdf_obj.set_font("Arial", '', 11) # Reset
                pdf_obj.ln(2)
            continue
            
        if in_code_block:
            pdf_obj.cell(0, 5, line, 0, 1, 'L', True)
            continue

        # Page Breaks
        if '<div style="page-break-after: always;"></div>' in line:
            # Handled by H1 logic mostly, but if manual break needed:
            # We rely on H1 adding page, but let's respect this too if not near H1
            pass 

        # Headers
        if line.startswith('# '):
            pdf_obj.add_section_title(line.replace('# ', '').strip(), 1)
        elif line.startswith('## '):
            pdf_obj.add_section_title(line.replace('## ', '').strip(), 2)
        elif line.startswith('### '):
            pdf_obj.add_section_title(line.replace('### ', '').strip(), 3)
            
        # Images
        elif line.startswith('![') and '](' in line:
            try:
                img_path = line.split('](')[1].rstrip(')')
                # Resolve Path
                if not os.path.exists(img_path):
                     basename = os.path.basename(img_path)
                     # Try common artifact location
                     artifact_path = r"C:\Users\thele\.gemini\antigravity\brain\e8e3fa6d-8962-4492-bf73-febe6e8da72f\\" + basename
                     if os.path.exists(basename): img_path = basename
                     elif os.path.exists(artifact_path): img_path = artifact_path
                
                if os.path.exists(img_path):
                    pdf_obj.ln(5)
                    # Limit width
                    pdf_obj.image(img_path, w=170, x=20)
                    pdf_obj.ln(5)
            except:
                pass

        # Lists
        elif line.startswith('* ') or line.startswith('- '):
            pdf_obj.set_font("Arial", '', 11)
            pdf_obj.set_text_color(0,0,0)
            pdf_obj.set_x(15) 
            # Use a nice bullet char, sanitize converts unicode bullet to hyphen, 
            # let's map back to a visual bullet or use simple hyphen
            pdf_obj.multi_cell(0, 6, chr(149) + " " + line[2:].strip())
            
        elif re.match(r'^\d+\.', line):
            pdf_obj.set_font("Arial", '', 11)
            pdf_obj.set_text_color(0,0,0)
            pdf_obj.set_x(15)
            pdf_obj.multi_cell(0, 6, line)
            
        # Tables (Basic)
        elif line.startswith('|'):
            pdf_obj.set_font("Courier", '', 10)
            pdf_obj.multi_cell(0, 5, line)
            
        # Standard Text
        elif line:
            pdf_obj.set_font("Arial", '', 11)
            pdf_obj.set_text_color(0,0,0)
            clean_line = line.replace('**', '') # Strip bold logic for simplicity
            pdf_obj.multi_cell(0, 6, clean_line)
        
        else:
            pdf_obj.ln(2)

def generate_documentation():
    md_file = "Final_Project_Documentation.md"
    pdf_file = "Final_Project_Documentation.pdf"
    
    # --------------------------
    # Pass 1: Calculate Page Numbers
    # --------------------------
    print("Running Pass 1 (Layout Calculation)...")
    dummy = ProfessionalPDF()
    dummy.add_page() # Start page
    parse_markdown_to_pdf(dummy, md_file)
    toc_data = dummy.current_toc
    
    # Check if we have cover letter "Cover Letter", it usually starts at page 1.
    # But now we will INSERT a TOC page at Page 2.
    # So all pages after Page 1 will shift by +1. 
    # Except "Cover Letter" usually is page 1.
    # Let's adjust: Anything > 1 gets + 1.
    
    adjusted_toc = []
    for title, page in toc_data:
        if page > 1:
            adjusted_toc.append((title, page + 1))
        else:
            adjusted_toc.append((title, page))
            
    # --------------------------
    # Pass 2: Render Final
    # --------------------------
    print("Running Pass 2 (Final Render)...")
    final = ProfessionalPDF(toc_data=adjusted_toc)
    final.add_page() # Page 1 (Cover Letter)
    
    # Parse again, but this time we need to handle the TOC injection
    # We will manually parse the file again.
    # The Parse function adds pages for H1. 
    # Valid Hack: We need to inject render_toc_page() right after the first H1 section (Cover Letter) ends? 
    # Or just put TOC as Page 2 explicitly.
    
    # Easier flow:
    # 1. Manually add Page 1
    # 2. Parse Markdown.
    # 3. BUT logic inside parse: When we hit the SECOND H1 (Executive Summary), Insert TOC Page before it.
    
    # Refined logic for Pass 2 inside parse loop:
    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    in_code_block = False
    h1_count = 0 
    
    # Manual Parse Loop for Final to control flow
    for line in lines:
        line = line.strip()
        line = sanitize_text(line)
        
        # Detect H1 (First is Cover Letter, Second is Exec Summary)
        if line.startswith('# '):
            h1_count += 1
            if h1_count == 2:
                # Before starting Executive Summary, insert TOC
                final.render_toc_page()
                # Now add page for Exec Summary
                final.add_section_title(line.replace('# ', '').strip(), 1)
                continue
            else:
                final.add_section_title(line.replace('# ', '').strip(), 1)
                continue
                
        # ... (Duplicate logic from parse_markdown_to_pdf for the rest)
        # To avoid code duplication in this script, we'd refactor, but for this tool execution:
        
        # Horizontal Rule
        if line.startswith('---'): continue
            
        # Code
        if line.startswith('```'):
            in_code_block = not in_code_block
            if in_code_block:
                final.ln(2)
                final.set_font("Courier", '', 9)
                final.set_fill_color(*COLORS['code_bg'])
            else:
                final.set_font("Arial", '', 11)
                final.ln(2)
            continue
        if in_code_block:
            final.cell(0, 5, line, 0, 1, 'L', True)
            continue
            
        if '<div style' in line: pass
        
        if line.startswith('## '): final.add_section_title(line.replace('## ', '').strip(), 2)
        elif line.startswith('### '): final.add_section_title(line.replace('### ', '').strip(), 3)
        elif line.startswith('![') and '](' in line:
            # Image logic
            try:
                img_path = line.split('](')[1].rstrip(')')
                if not os.path.exists(img_path):
                     basename = os.path.basename(img_path)
                     artifact_path = r"C:\Users\thele\.gemini\antigravity\brain\e8e3fa6d-8962-4492-bf73-febe6e8da72f\\" + basename
                     if os.path.exists(basename): img_path = basename
                     elif os.path.exists(artifact_path): img_path = artifact_path
                if os.path.exists(img_path):
                    final.ln(5)
                    final.image(img_path, w=170, x=20)
                    final.ln(5)
            except: pass
            
        elif line.startswith('* ') or line.startswith('- '):
            final.set_font("Arial", '', 11)
            final.set_text_color(0,0,0)
            final.set_x(15) 
            final.multi_cell(0, 6, chr(149) + " " + line[2:].strip())
        elif re.match(r'^\d+\.', line):
            final.set_font("Arial", '', 11)
            final.set_text_color(0,0,0)
            final.set_x(15)
            final.multi_cell(0, 6, line)
        elif line.startswith('|'):
            final.set_font("Courier", '', 10)
            final.multi_cell(0, 5, line)
        elif line:
            final.set_font("Arial", '', 11)
            final.set_text_color(0,0,0)
            clean_line = line.replace('**', '')
            final.multi_cell(0, 6, clean_line)
        else:
            final.ln(2)

    final.output(pdf_file)
    print("PDF Generated Successfully.")

if __name__ == "__main__":
    generate_documentation()
