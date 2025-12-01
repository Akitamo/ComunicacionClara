import json
import base64
import anthropic
from src import config
from src.evaluator.prompt_template import SYSTEM_PROMPT

class ClaudeClient:
    def __init__(self, api_key):
        if not api_key:
            raise ValueError("API Key is required")
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = config.DEFAULT_MODEL

    def audit_document(self, content, file_type):
        """
        Audits a document using Claude.
        
        Args:
            content: str (text) or bytes (pdf)
            file_type: 'text', 'docx' (passed as text), or 'pdf'
            
        Returns:
            dict: Parsed JSON response from Claude
        """
        messages = []
        
        if file_type == 'pdf':
            # Encode PDF to base64
            pdf_base64 = base64.b64encode(content).decode('utf-8')
            messages.append({
                "role": "user",
                "content": [
                    {
                        "type": "document",
                        "source": {
                            "type": "base64",
                            "media_type": "application/pdf",
                            "data": pdf_base64
                        }
                    },
                    {
                        "type": "text",
                        "text": "Por favor, audita este documento siguiendo tus instrucciones."
                    }
                ]
            })
        else:
            # Text content (plain text or extracted from docx)
            messages.append({
                "role": "user",
                "content": f"Por favor, audita el siguiente texto siguiendo tus instrucciones:\n\n{content}"
            })

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=4000,
                temperature=0,
                system=SYSTEM_PROMPT,
                messages=messages
            )
            
            # Extract JSON from response
            response_text = response.content[0].text
            # Basic cleanup if model adds markdown blocks despite instructions
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0]
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0]
                
            return json.loads(response_text.strip())
            
        except Exception as e:
            raise Exception(f"Error calling Claude API: {str(e)}")
