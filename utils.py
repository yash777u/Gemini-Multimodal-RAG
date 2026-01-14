import os
from typing import Tuple, Optional, Any
import pandas as pd
import PyPDF2
from PIL import Image


def read_text(path: str) -> str:
    """Reads plain text file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"[Error reading {os.path.basename(path)}: {e}]"


def read_pdf(path: str) -> str:
    """Reads PDF content."""
    try:
        text = ""
        with open(path, "rb") as f:
            for page in PyPDF2.PdfReader(f).pages:
                text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return f"[Error reading PDF {os.path.basename(path)}: {e}]"


def read_excel(path: str) -> str:
    """Reads Excel/CSV as string."""
    try:
        df = pd.read_csv(path) if path.endswith(".csv") else pd.read_excel(path)
        return df.to_string()
    except Exception as e:
        return f"[Error reading Excel {os.path.basename(path)}: {e}]"


def load_image(path: str) -> Optional[Image.Image]:
    """Loads an image."""
    try:
        return Image.open(path)
    except:
        return None


def get_file_content(path: str) -> Tuple[str, Any]:
    """Returns (type, content). type is 'text' | 'image' | 'unknown'."""
    ext = os.path.splitext(path)[1].lower()
    if ext in {".txt", ".md", ".py", ".json"}:
        return "text", read_text(path)
    if ext == ".pdf":
        return "text", read_pdf(path)
    if ext in {".xlsx", ".xls", ".csv"}:
        return "text", read_excel(path)
    if ext in {".png", ".jpg", ".jpeg", ".webp"}:
        return "image", load_image(path)
    return "unknown", None
