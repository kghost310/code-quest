import subprocess
import sys
import re

def execute_code(code: str, timeout: int = 5):
    """
    Safely execute Python code in a sandboxed environment.
    Returns the output or error message.
    
    Security features:
    - Blocks dangerous imports
    - Blocks input() function  
    - Runs with timeout
    - Captures stdout
    """
    
    # Security: Block dangerous operations
    dangerous_patterns = [
        r'\bimport\s+os\b',
        r'\bimport\s+subprocess\b',
        r'\bimport\s+sys\b',
        r'\b__import__\b',
        r'\beval\b',
        r'\bexec\b',
        r'\bopen\b',
        r'\bfile\b',
        r'\binput\b',  # Blocked for kids' safety in sandbox
    ]
    
    for pattern in dangerous_patterns:
        if re.search(pattern, code, re.IGNORECASE):
            return {
                "success": False,
                "output": "",
                "error": f"🚫 Oops! That code uses something not allowed in Code Quest. Try a different approach!"
            }
    
    try:
        # Run code in subprocess
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=timeout
        )
        
        if result.returncode == 0:
            return {
                "success": True,
                "output": result.stdout.strip(),
                "error": ""
            }
        else:
            # Kid-friendly error messages
            error_msg = result.stderr.strip()
            friendly_error = make_kid_friendly_error(error_msg)
            return {
                "success": False,
                "output": result.stdout.strip(),
                "error": friendly_error
            }
    
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "output": "",
            "error": "⏰ Your code took too long to run! Maybe there's an infinite loop?"
        }
    except Exception as e:
        return {
            "success": False,
            "output": "",
            "error": f"❌ Something went wrong: {str(e)}"
        }


def make_kid_friendly_error(error_msg: str) -> str:
    """Convert Python errors to kid-friendly messages"""
    
    if "SyntaxError" in error_msg:
        return "🔤 Syntax Error: Check your spelling and punctuation. Did you forget a quote or colon?"
    
    if "NameError" in error_msg:
        return "📛 Name Error: You're using a variable that doesn't exist yet. Did you spell it correctly?"
    
    if "IndentationError" in error_msg:
        return "↔️ Indentation Error: Your code needs to be lined up correctly. Check your spaces!"
    
    if "TypeError" in error_msg:
        return "🔢 Type Error: You're trying to mix different types of data. Check your numbers and text!"
    
    if "ZeroDivisionError" in error_msg:
        return "➗ You can't divide by zero! Try a different number."
    
    if "IndexError" in error_msg:
        return "📋 List Error: You're trying to access an item that doesn't exist in your list."
    
    # Default: show simplified error
    return f"❌ Error: {error_msg[:200]}"


def check_output(user_output: str, expected_output: str) -> bool:
    """Check if user's output matches expected output"""
    # Strip whitespace and compare
    return user_output.strip() == expected_output.strip()
