# PDF Generator for StuTrip AI
from fpdf import FPDF
from datetime import datetime
import re


class TripPDF(FPDF):
    """Custom PDF class for trip itinerary"""
    
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)
        
    def header(self):
        """PDF Header"""
        self.set_font('Helvetica', 'B', 20)
        self.set_text_color(99, 102, 241)  # Indigo color
        self.cell(0, 10, 'StuTrip AI', align='C', ln=True)
        self.set_font('Helvetica', '', 10)
        self.set_text_color(128, 128, 128)
        self.cell(0, 5, 'Student Travel Planner', align='C', ln=True)
        self.ln(5)
        self.set_draw_color(99, 102, 241)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(10)
    
    def footer(self):
        """PDF Footer"""
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Generated on {datetime.now().strftime("%d %b %Y at %H:%M")} | Page {self.page_no()}', align='C')
    
    def chapter_title(self, title):
        """Add chapter/section title"""
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(30, 41, 59)  # Dark blue-gray
        self.set_fill_color(241, 245, 249)  # Light gray background
        self.cell(0, 10, title, ln=True, fill=True)
        self.ln(4)
    
    def chapter_body(self, body):
        """Add chapter/section body text"""
        self.set_font('Helvetica', '', 10)
        self.set_text_color(51, 65, 85)
        self.multi_cell(0, 6, body)
        self.ln(4)
    
    def add_trip_info(self, trip_info):
        """Add trip information box"""
        self.set_fill_color(238, 242, 255)  # Light indigo
        self.set_draw_color(99, 102, 241)
        self.rect(10, self.get_y(), 190, 35, 'DF')
        
        self.set_xy(15, self.get_y() + 5)
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(67, 56, 202)
        self.cell(0, 6, 'Trip Overview', ln=True)
        
        self.set_x(15)
        self.set_font('Helvetica', '', 10)
        self.set_text_color(51, 65, 85)
        
        info_text = f"Destination: {trip_info.get('city', 'N/A')} | "
        info_text += f"Duration: {trip_info.get('days', 'N/A')} days | "
        info_text += f"Budget: Rs.{trip_info.get('budget', 'N/A')}"
        self.cell(0, 6, info_text, ln=True)
        
        self.set_x(15)
        info_text2 = f"Trip Type: {trip_info.get('trip_type', 'N/A')} | "
        info_text2 += f"Group Size: {trip_info.get('group_size', 1)} person(s)"
        self.cell(0, 6, info_text2, ln=True)
        
        self.ln(20)


def clean_markdown(text):
    """Remove markdown formatting and emojis for PDF compatibility"""
    # Remove headers
    text = re.sub(r'^#{1,6}\s*', '', text, flags=re.MULTILINE)
    # Remove bold/italic
    text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
    text = re.sub(r'\*([^*]+)\*', r'\1', text)
    # Remove emoji codes and actual emojis (which Helvetica doesn't support)
    text = re.sub(r':[\w]+:', '', text)
    # Strip emojis and non-Latin-1 characters
    text = text.encode('latin-1', 'ignore').decode('latin-1')
    # Remove table formatting
    text = re.sub(r'\|', ' | ', text)
    text = re.sub(r'-{3,}', '', text)
    # Clean up extra whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def extract_sections(itinerary_text):
    """Extract sections from itinerary"""
    sections = []
    current_section = {'title': 'Overview', 'content': ''}
    
    lines = itinerary_text.split('\n')
    
    for line in lines:
        # Check for section headers (## or ###)
        if line.startswith('## '):
            if current_section['content'].strip():
                sections.append(current_section)
            current_section = {
                'title': line.replace('## ', '').strip(),
                'content': ''
            }
        elif line.startswith('### '):
            current_section['content'] += '\n' + line.replace('### ', '> ') + '\n'
        else:
            current_section['content'] += line + '\n'
    
    # Add last section
    if current_section['content'].strip():
        sections.append(current_section)
    
    return sections


def generate_trip_pdf(itinerary_text, trip_info, safety_info=None):
    """Generate PDF from itinerary"""
    pdf = TripPDF()
    pdf.add_page()
    
    # Add trip information
    pdf.add_trip_info(trip_info)
    
    # Process itinerary
    cleaned_itinerary = clean_markdown(itinerary_text)
    sections = extract_sections(itinerary_text)
    
    for section in sections:
        pdf.chapter_title(clean_markdown(section['title']))
        content = clean_markdown(section['content'])
        if content:
            pdf.chapter_body(content)
    
    # Add safety information if available
    if safety_info:
        pdf.add_page()
        pdf.chapter_title('Safety Information')
        pdf.chapter_body(clean_markdown(safety_info))
    
    # Add emergency contacts
    pdf.add_page()
    pdf.chapter_title('Emergency Contacts')
    emergency_info = """
Police: 100
Ambulance: 102
Fire: 101
Women Helpline: 1091
Tourist Helpline: 1363
Student Helpline: 1800-599-0019
    """
    pdf.chapter_body(emergency_info)
    
    return bytes(pdf.output())


def get_pdf_download(itinerary_text, trip_info, safety_info=None):
    """Get PDF bytes for download"""
    try:
        pdf_bytes = generate_trip_pdf(itinerary_text, trip_info, safety_info)
        return pdf_bytes, None
    except Exception as e:
        return None, str(e)
