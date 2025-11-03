#!/usr/bin/env python3
"""
Enhanced HTML Converter for Medical RAG Notebook
Creates a professional-looking HTML report with custom styling
"""

import os
import subprocess
import sys
from pathlib import Path

def create_enhanced_html():
    """Create enhanced HTML versions of the notebook"""
    
    print("🔄 Converting Medical RAG Notebook to Enhanced HTML")
    print("=" * 55)
    
    # Base directory
    base_dir = Path("/Users/ggovvala/Development/Code/medical-diagnoses-rag-3.12")
    notebook_path = base_dir / "Full_Code_NLP_RAG_Local.ipynb"
    
    # Activate virtual environment command
    venv_activate = f"source {base_dir}/.venv/bin/activate"
    
    # HTML conversion options
    conversions = [
        {
            "name": "Complete Report (Full Code + Outputs)",
            "output": "Medical_RAG_Full_Report.html",
            "command": f"{venv_activate} && jupyter nbconvert --to html --embed-images --template classic {notebook_path} --output Medical_RAG_Full_Report.html"
        },
        {
            "name": "Clean Report (Outputs Only)", 
            "output": "Medical_RAG_Clean_Report.html",
            "command": f"{venv_activate} && jupyter nbconvert --to html --no-input --no-prompt --embed-images {notebook_path} --output Medical_RAG_Clean_Report.html"
        },
        {
            "name": "Presentation Version (Markdown + Key Outputs)",
            "output": "Medical_RAG_Presentation.html", 
            "command": f"{venv_activate} && jupyter nbconvert --to html --no-input --embed-images --template basic {notebook_path} --output Medical_RAG_Presentation.html"
        }
    ]
    
    # Create each version
    for conversion in conversions:
        print(f"\n📄 Creating: {conversion['name']}")
        print(f"   Output: {conversion['output']}")
        
        try:
            # Run conversion
            result = subprocess.run(
                conversion['command'],
                shell=True,
                cwd=base_dir,
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                print(f"   ✅ Successfully created {conversion['output']}")
                
                # Get file size
                output_path = base_dir / conversion['output']
                if output_path.exists():
                    size_kb = output_path.stat().st_size / 1024
                    print(f"   📊 File size: {size_kb:.1f} KB")
                    
            else:
                print(f"   ❌ Error creating {conversion['output']}")
                print(f"   Error: {result.stderr}")
                
        except Exception as e:
            print(f"   ❌ Exception: {e}")
    
    # Create custom CSS for better styling
    create_custom_css(base_dir)
    
    print(f"\n🎯 HTML Conversion Summary:")
    print(f"   📁 Location: {base_dir}")
    print(f"   📄 Files created: {len([f for f in base_dir.glob('*.html')])}")
    print(f"   🎨 Custom CSS: medical_rag_styles.css")
    
    # List all HTML files
    html_files = list(base_dir.glob("*.html"))
    if html_files:
        print(f"\n📋 Available HTML Reports:")
        for html_file in html_files:
            size_kb = html_file.stat().st_size / 1024
            print(f"   • {html_file.name} ({size_kb:.1f} KB)")

def create_custom_css(base_dir):
    """Create custom CSS for enhanced styling"""
    
    css_content = """
/* Medical RAG Report Custom Styles */
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
    max-width: 1200px;
    margin: 0 auto;
    padding: 20px;
    background-color: #f8f9fa;
}

/* Header Styling */
h1, h2, h3, h4, h5, h6 {
    color: #2c3e50;
    margin-top: 2em;
    margin-bottom: 1em;
    border-bottom: 2px solid #3498db;
    padding-bottom: 0.5em;
}

h1 {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 1em;
    border-radius: 8px;
    text-align: center;
    margin-bottom: 2em;
}

/* Code Block Styling */
.highlight pre {
    background-color: #f8f8f8;
    border: 1px solid #e1e4e8;
    border-radius: 6px;
    padding: 16px;
    overflow: auto;
    font-size: 14px;
    line-height: 1.45;
}

/* Output Styling */
.output_area {
    background-color: #ffffff;
    border: 1px solid #d1ecf1;
    border-radius: 4px;
    padding: 1em;
    margin: 1em 0;
}

/* Medical Content Highlighting */
.medical-highlight {
    background-color: #e8f5e8;
    border-left: 4px solid #28a745;
    padding: 1em;
    margin: 1em 0;
}

/* Performance Metrics */
.metrics-box {
    background-color: #fff3cd;
    border: 1px solid #ffeaa7;
    border-radius: 4px;
    padding: 1em;
    margin: 1em 0;
}

/* Responsive Design */
@media (max-width: 768px) {
    body {
        padding: 10px;
        font-size: 14px;
    }
    
    h1 {
        padding: 0.5em;
        font-size: 1.5em;
    }
}

/* Print Styles */
@media print {
    body {
        background-color: white;
        max-width: none;
    }
    
    .no-print {
        display: none;
    }
}
"""
    
    css_path = base_dir / "medical_rag_styles.css"
    with open(css_path, 'w') as f:
        f.write(css_content)
    
    print(f"   🎨 Created custom CSS: {css_path.name}")

if __name__ == "__main__":
    create_enhanced_html()