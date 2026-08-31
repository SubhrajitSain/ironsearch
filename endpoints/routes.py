from flask import Blueprint, jsonify, render_template_string, request, redirect
from ddgs import DDGS
import random

api_bp = Blueprint("api", __name__)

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

@api_bp.route("/")
def home():
    return render_template_string(HOME_TEMPLATE, random_search=random.choice(RANDOM_SEARCHES))

@api_bp.route("/search", methods=["GET", "POST"])
def search():
    if request.method.upper() == "GET":
        query = request.args.get("q", None)
        more = request.args.get("m", None)
        insta = request.args.get("i", None)
    else:
        query = request.form.get("query", None)
        more = request.form.get("more", None)
        insta = request.form.get("insta", None)

    results = dict()
    num_results = 0
    
    if query:
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=100 if more else 15))
                num_results = len(results)
        except Exception as e:
            return render_template_string(ERROR_TEMPLATE, title="Search Error", message=str(e))
    else:
        return render_template_string(ERROR_TEMPLATE, title="No Query", message="Please enter a search query before searching.")        

    if insta:
        if len(results) >= 1:
            return redirect(results[0]['href'])
        else:
            return render_template_string(SEARCH_TEMPLATE, query=query, num_results=0, results=None)
    else:
        return render_template_string(SEARCH_TEMPLATE, query=query, num_results=num_results, results=results)
