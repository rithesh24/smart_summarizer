import requests

class APICallError(Exception):
    pass


def call_summarizer_api(doc_type:str,text:str) -> str:
    url = "http://127.0.0.1:8000/summarize"
    payload = {
        "doc_type":doc_type.lower(),
        "text":text
    }
    
    try:
        response = requests.post(url,json=payload,timeout=60)
        if response.status_code != 200:
            raise APICallError(
                f"API Error {response.status_code}: {response.text}"
            )
        return response.json()
    
    except requests.RequestException as e:
        raise APICallError(f"Failed to connect to API: {str(e)}")
    
    
    
    
# utils/api_client.py

def call_summarizer_api_with_file(doc_type: str, file) -> dict:
    url = "http://127.0.0.1:8000/summarize/file"

    files = {
        "file": (file.name, file, "application/pdf")
    }

    data = {
        "doc_type": doc_type.lower()
    }

    try:
        response = requests.post(
            url,
            files=files,
            data=data,
            timeout=120
        )

        if response.status_code != 200:
            raise APICallError(
                f"API Error {response.status_code}: {response.text}"
            )

        return response.json()

    except requests.RequestException as e:
        raise APICallError(f"Failed to connect to API: {str(e)}")
