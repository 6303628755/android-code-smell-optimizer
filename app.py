from flask import Flask, request, render_template_string
import ast

app = Flask(__name__)

# HTML Page
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Code Smell Detection</title>
    <style>
        body {
            font-family: Arial;
            margin: 40px;
            background-color: #f4f4f4;
        }

        h2 {
            color: #333;
        }

        .box {
            background: white;
            padding: 20px;
            border-radius: 10px;
            width: 70%;
        }

        ul {
            color: red;
        }

        .success {
            color: green;
        }
    </style>
</head>

<body>

<div class="box">

<h2>Upload Python File for Code Smell Detection</h2>

<form method="POST" action="/analyze" enctype="multipart/form-data">
    <input type="file" name="file" required>
    <br><br>
    <input type="submit" value="Analyze Code">
</form>

{% if smells %}

<hr>

<h3>Detected Code Smells</h3>
<ul>
{% for smell in smells %}
    <li>{{ smell }}</li>
{% endfor %}
</ul>

<h3>Refactoring Suggestions</h3>
<ul>
{% for suggestion in suggestions %}
    <li>{{ suggestion }}</li>
{% endfor %}
</ul>

<h3>Result</h3>

{% if "No major code smells detected." in smells %}
<p class="success">
Code Quality is Good. No major issues found.
</p>
{% else %}
<p>
Code Smells Detected Successfully. Refactoring is Recommended.
</p>
{% endif %}

{% endif %}

</div>

</body>
</html>
"""

# Detect code smells
def detect_code_smell(code):

    smells = []
    suggestions = []

    try:
        tree = ast.parse(code)

    except SyntaxError:
        smells.append("Invalid Python syntax in uploaded file.")
        suggestions.append("Fix syntax errors in the code.")
        return smells, suggestions

    # Check for large functions
    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            if len(node.body) > 10:
                smells.append(
                    "Large function detected: {}".format(node.name)
                )

                suggestions.append(
                    "Reduce function size by splitting '{}' into smaller functions.".format(node.name)
                )

    # Check for too many variables
    variables = set()

    for node in ast.walk(tree):

        if isinstance(node, ast.Name):
            variables.add(node.id)

    if len(variables) > 15:

        smells.append("Too many variables used in the code.")

        suggestions.append(
            "Reduce unnecessary variables and reuse existing variables."
        )

    # Check for nested loops
    for node in ast.walk(tree):

        if isinstance(node, ast.For):

            for child in ast.walk(node):

                if isinstance(child, ast.For) and child != node:

                    smells.append("Nested loop detected.")

                    suggestions.append(
                        "Avoid nested loops to improve performance."
                    )

    # If no smells found
    if not smells:

        smells.append("No major code smells detected.")

        suggestions.append(
            "Code structure looks clean and maintainable."
        )

    return smells, suggestions


@app.route('/')
def home():

    return render_template_string(
        HTML_PAGE
    )


@app.route('/analyze', methods=['POST'])
def analyze():

    file = request.files['file']

    code = file.read().decode('utf-8')

    smells, suggestions = detect_code_smell(code)

    return render_template_string(
        HTML_PAGE,
        smells=smells,
        suggestions=suggestions
    )


if __name__ == '__main__':
    app.run(debug=True)