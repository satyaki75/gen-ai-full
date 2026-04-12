from engine.ai_engine import extract_contact_info


def extract_contact_service(text: str):
    
    result = extract_contact_info(text)

    return result