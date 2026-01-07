from flask import Blueprint, render_template, request
from src.fetch import fetch_summary
from src.summarize import shorten

main_bp = Blueprint('main', __name__)

@main_bp.route('/', methods=['GET', 'POST'])
def index():
    summary = None
    query = ''
    if request.method == 'POST':
        query = request.form.get('query', '').strip()
        if query:
            result = fetch_summary(query)
            if result:
                summary = shorten(result)
            else:
                summary = "No information found or term is ambiguous."
    return render_template('index.html', summary=summary, query=query)
