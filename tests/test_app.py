import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'app')))

from vba_generator import generate_vba_code
from main import app

def test_generate_vba_code_hello_world():
    prompt = "create a hello world message box"
    code = generate_vba_code(prompt)
    assert "MsgBox \"Hello, World!\"" in code

def test_generate_vba_code_loop():
    prompt = "create a loop"
    code = generate_vba_code(prompt)
    assert "For i = 1 To 10" in code

def test_generate_vba_code_add_sheet():
    prompt = "add sheet"
    code = generate_vba_code(prompt)
    assert "Worksheets.Add" in code

def test_generate_vba_code_unknown():
    prompt = "unknown prompt"
    code = generate_vba_code(prompt)
    assert "I'm sorry, I don't understand" in code

def test_index_route():
    with app.test_client() as client:
        response = client.get('/')
        assert response.status_code == 200
        assert b"VBA Code Generator" in response.data

def test_generate_route():
    with app.test_client() as client:
        response = client.post('/generate', data={'prompt': 'hello world'})
        assert response.status_code == 200
        assert b"Generated VBA Code" in response.data
        assert b"MsgBox \"Hello, World!\"" in response.data
