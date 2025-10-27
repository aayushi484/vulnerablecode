import os
import urllib
from flask import Flask, request, redirect # Added 'redirect' for open_redirect function
from django.db import connection, models
from django.db.models.expressions import RawSQL # Not strictly used, but part of original import

app = Flask(__name__)

# Assuming a function 'setname' exists in the application's scope for the exec to call
def setname(name):
    # This is a placeholder for a function the exec might call
    print(f"Name set to: {name}")

# Assuming 'a' is a defined variable or a string return.
# Since 'a' is not defined, we'll assume a placeholder return for a functional example.
a = "Code executed successfully." 


@app.route("/code-execution")
def code_execution():
    """
    VULNERABLE TO REMOTE CODE EXECUTION (RCE)
    The 'exec' function executes arbitrary code provided by the user via the 'code1' URL parameter.
    """
    code1 = request.args.get("code1")
    # Vulnerable line: Direct execution of user-controlled input
    exec("setname('%s')" % code1) 
    return a

# Note: The original code was missing the 'redirect' import and function call, 
# which is necessary for the open redirect to function as intended. 
# It is added here for a complete, working example of the vulnerability.
@app.route("/open-redirect")
def open_redirect():
    """
    VULNERABLE TO OPEN REDIRECT
    The application redirects the user to an arbitrary URL provided by the 'redirect' parameter.
    """
    redirect_loc = request.args.get('redirect')
    # Vulnerable line: Redirecting to unvalidated user-controlled input
    return redirect(redirect_loc)

@app.route("/sqli/<username>")
def show_user(username):
    """
    VULNERABLE TO SQL INJECTION (SQLi)
    The 'username' is directly concatenated into the SQL query without proper sanitization 
    or using parameterized queries.
    """
    with connection.cursor() as cursor:
        # Vulnerable line: String formatting to construct the SQL query
        cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
        
        # Placeholder to make the function complete
        user_data = cursor.fetchone() 
        return str(user_data) or "User not found"

if __name__ == '__main__':
    # Running the application exposes it to the internet on port 9000
    app.run(host='0.0.0.0', port=9000, debug=True)
