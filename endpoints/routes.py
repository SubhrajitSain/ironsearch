from flask import Blueprint, jsonify, render_template_string


api_bp = Blueprint("api", __name__)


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
