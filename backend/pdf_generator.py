from fpdf import FPDF
import io
import re

class AutopsyPDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(180, 20, 50) # Crimson red
        self.cell(0, 10, "IDEA AUTOPSY REPORT", border=0, ln=1, align="L")
        
        # Subtitle
        self.set_font("Helvetica", "I", 10)
        self.set_text_color(100, 110, 120)
        self.cell(0, 5, "Confidential assumption-busting analysis powered by LangGraph AI", border=0, ln=1, align="L")
        
        # Horizontal rule
        self.set_draw_color(200, 200, 200)
        self.line(10, 28, 200, 28)
        self.ln(12)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}} | IdeaAutopsy Diagnostic Engine", align="C")

def clean_pdf_text(text: str) -> str:
    if not text:
        return ""
    
    # 1. Clean markdown headings (e.g. ### Heading -> Heading)
    text = re.sub(r'(?m)^#+\s*', '', text)
    
    # 2. Clean markdown list markers (replace '* ' bullets with '- ')
    text = re.sub(r'(?m)^\s*\*\s+', '- ', text)
    
    # 3. Clean markdown bold/italic/underline/backtick formatting
    text = text.replace("**", "")
    text = text.replace("__", "")
    text = text.replace("*", "")
    text = text.replace("_", "")
    text = text.replace("`", "")
    
    # Standard character replacements for PDF Helvetica compatibility
    text = text.replace("₹", "INR ")
    text = text.replace("Rs.", "INR ")
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("‘", "'").replace("’", "'")
    text = text.replace("•", "-")
    text = text.replace("–", "-")
    text = text.replace("—", "-")
    
    # Standard unicode replacements to keep typography clean
    text = text.replace("\u20b9", "INR ")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2018", "'").replace("\u2019", "'")
    text = text.replace("\u2022", "-")
    text = text.replace("\u2013", "-")
    text = text.replace("\u2014", "-")
    
    # Safe encoding-decoding to eliminate any remaining unsupported chars
    try:
        encoded = text.encode("latin-1", errors="replace")
        return encoded.decode("latin-1")
    except Exception:
        # Fallback to ascii representation
        encoded = text.encode("ascii", errors="replace")
        return encoded.decode("ascii")

def generate_autopsy_pdf(data: dict) -> bytes:
    pdf = AutopsyPDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    
    # Clean all fields
    idea_text = clean_pdf_text(data.get("idea", "No idea text provided."))
    verdict = clean_pdf_text(data.get("judge_verdict", "No verdict provided."))
    logic_attack = clean_pdf_text(data.get("logic_attack", "No report compiled."))
    numbers_attack = clean_pdf_text(data.get("numbers_attack", "No report compiled."))
    blindspot_attack = clean_pdf_text(data.get("blindspot_attack", "No report compiled."))
    reality_attack = clean_pdf_text(data.get("reality_attack", "No report compiled."))
    
    # 1. Main Idea Section
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 8, "SUBJECT IDEA:", ln=1)
    
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(0, 6, idea_text, border=1, fill=False)
    pdf.ln(6)
    
    # 2. Survivability Score
    score = data.get("survivability_score", 0)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(55, 8, "SURVIVABILITY SCORE:", ln=0)
    
    # Color coding score
    if score >= 75:
        pdf.set_text_color(16, 185, 129) # Emerald Green
        status = "HEALTHY"
    elif score >= 40:
        pdf.set_text_color(245, 158, 11) # Amber
        status = "FRAGILE"
    else:
        pdf.set_text_color(239, 68, 68) # Crimson Red
        status = "DOOMED"
        
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(30, 8, f"{score} / 100", ln=0)
    
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(0, 8, f"({status})", ln=1)
    pdf.ln(4)
    
    # 3. Judge Verdict Section
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 8, "JUDGE VERDICT SUMMARY:", ln=1)
    
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(60, 60, 60)
    
    # Replace the survivability score line in verdict text if present to avoid duplication
    verdict_clean = verdict.split("SURVIVABILITY SCORE:")[0].strip()
    pdf.multi_cell(0, 5, verdict_clean, border=0)
    pdf.ln(8)
    
    # Divider line
    pdf.set_draw_color(230, 230, 230)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(4)
    
    # 4. Detailed Agent Dissection Reports
    sections = [
        ("LOGIC ATTACKER REPORT", logic_attack, (180, 20, 50)),
        ("NUMBERS DESTROYER REPORT", numbers_attack, (30, 120, 200)),
        ("BLIND SPOT HUNTER REPORT", blindspot_attack, (200, 120, 10)),
        ("REALITY CHECK REPORT", reality_attack, (100, 40, 160))
    ]
    
    for title, content, color in sections:
        # Check if we need a page break (so section doesn't start at bottom page)
        if pdf.get_y() > 220:
            pdf.add_page()
            
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(*color)
        pdf.cell(0, 8, f"// {title}", ln=1)
        
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(70, 70, 70)
        pdf.multi_cell(0, 5, content, border=0)
        pdf.ln(6)
        
    # Output PDF as raw bytes
    pdf_bytes = pdf.output()
    return bytes(pdf_bytes)
