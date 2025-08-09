def generate_vba_code(prompt: str) -> str:
    """
    Generates VBA code based on a user's prompt using a simple rule-based approach.
    """
    prompt = prompt.lower()
    if "hello world" in prompt:
        return """
Sub HelloWorld()
    MsgBox "Hello, World!"
End Sub
"""
    elif "loop" in prompt:
        return """
Sub LoopExample()
    Dim i As Integer
    For i = 1 To 10
        Debug.Print i
    Next i
End Sub
"""
    elif "add sheet" in prompt:
        return """
Sub AddSheet()
    Worksheets.Add
End Sub
"""
    else:
        return "' I'm sorry, I don't understand that prompt. Please try a different one."
