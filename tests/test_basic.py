import sys
import os
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

def test_imports():
    try:
        from src import config
        print("[OK] src.config imported")
        
        from src.extractors import docx_extractor
        print("[OK] src.extractors.docx_extractor imported")
        
        from src.evaluator import claude_client
        print("[OK] src.evaluator.claude_client imported")
        
        from src.ui import styles, components, report_renderer
        print("[OK] src.ui modules imported")
        
        print("All imports successful!")
    except Exception as e:
        print(f"[FAIL] Import failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_imports()
