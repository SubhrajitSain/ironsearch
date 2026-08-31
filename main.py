from flask import Flask, request, render_template_string, redirect
from endpoints import api_bp
from ddgs import DDGS
import random

app = Flask(__name__)
app.register_blueprint(api_bp)


CSS_STYLE = "background-color: #111111; color: #ffffff;"
LINK_COLOR = "#bb86fc"
ERROR_COLOR = "#a92929"

HOME_TEMPLATE = f"""
<html>
<head>
    <title>IronSearch</title>
</head>
<body style="{CSS_STYLE}">
    <center>
        <br><br><br>
        <h1 style="color: {LINK_COLOR}; font-size: 48px;">IronSearch</h1>
        <p style="font-size: 16px; color: #cccccc;">A simple search engine for a simple browser.</p>
        <br>
        <form action="/search" method="post">
            <p><input name="query" value="{{{{ random_search }}}}"><input type="checkbox" style="margin-left: 10px;" name="more"> More results<input type="checkbox" style="margin-left: 10px" name="insta"> Feelin' lucky?<button style="color: #fff; margin-left: 10px;">Go</button></p>
        </form>
    </center>

    <br><br>
    <center>
        <hr style="color: #5b3a80;">
        <p style="font-size: 12px; color: #666666;">&copy; 2026 IronSearch by ANW</p>
    </center>
</body>
</html>
"""

SEARCH_TEMPLATE = f"""
<html>
<head>
    <title>{{{{ query }}}}</title>
</head>
<body style="{CSS_STYLE}">
    <center>
        <h1 style="color: {LINK_COLOR};"><a href="/" style="color: {LINK_COLOR}; text-decoration: none;">IronSearch</a></h1>
        <p>{{{{ num_results }}}} results for: <b>{{{{ query }}}}</b></p>
        <hr style="color: #5b3a80;">
    </center>
    
    <div style="margin-left: 20px; margin-right: 20px;">
        {{% if results %}}
            {{% for res in results %}}
                <div style="margin-bottom: 15px;">
                    <a href="{{{{ res.href }}}}" style="color: {LINK_COLOR}; font-size: 18px;">{{{{ res.title }}}}</a><br>
                    <p style="font-size: 14px; color: #aaaaaa;">{{{{ res.body }}}}</p>
                </div>
            {{% endfor %}}
        {{% else %}}
            <center><p>No results found or an internal error occurred.</p></center>
        {{% endif %}}
    </div>

    <br><br>
    <center>
        <hr style="color: #5b3a80;">
        <p style="font-size: 12px; color: #666666;">&copy; 2026 IronSearch by ANW</p>
    </center>
</body>
</html>
"""

ERROR_TEMPLATE = f"""
<html>
<head>
    <title>{{{{ title }}}}</title>
</head>
<body style="{CSS_STYLE}">
    <center>
        <h1 style="color: {ERROR_COLOR};">{{{{ title }}}}</h1>
        <p>{{{{ message }}}}</p>
        <p><a href="/" style="color: {LINK_COLOR}">Back Home</a></p>
    </center>

    <br><br>
    <center>
        <hr style="color: #5b3a80;">
        <p style="font-size: 12px; color: #666666;">&copy; 2026 IronSearch by ANW</p>
    </center>
</body>
</html>
"""

RANDOM_SEARCHES = [
    "bake a cake...",
    "value of pi...",
    "meaning of life...",
    "sigma rules...",
    "catgirls...",
    "waifus...",
    "how to install...",
    "learn...",
    "computers...",
    "what if..."
]
