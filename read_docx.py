import zipfile
import xml.etree.ElementTree as ET
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

def read_docx(path):
    try:
        doc = zipfile.ZipFile(path)
        xml_content = doc.read('word/document.xml')
        doc.close()
        tree = ET.XML(xml_content)
        
        NAMESPACE = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
        text = []
        for paragraph in tree.iter(NAMESPACE + 'p'):
            para_text = []
            for run in paragraph.iter(NAMESPACE + 'r'):
                for t in run.iter(NAMESPACE + 't'):
                    if t.text:
                        para_text.append(t.text)
            text.append(''.join(para_text))
        return '\n'.join(text)
    except Exception as e:
        return str(e)

with open("docs_output.txt", "w", encoding="utf-8") as f:
    f.write("--- PathWise_PRD.docx ---\n")
    f.write(read_docx('PathWise_PRD.docx') + "\n")
    f.write("\n--- Problem Statement ---\n")
    f.write(read_docx('Problem Statement - Unified Student Engagement Platform.docx') + "\n")
