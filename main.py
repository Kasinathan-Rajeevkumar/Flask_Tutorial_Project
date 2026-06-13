from flask import Flask, render_template, request
from get import scatter

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    start_m = request.args.get('start_m', default=1, type=int)
    start_y = request.args.get('start_y', default=1949, type=int)
    end_m = request.args.get('end_m', default=12, type=int)
    end_y = request.args.get('end_y', default=2025, type=int)

    if request.args.get('reset'):
        start_m, start_y, end_m, end_y = 1, 1949, 12, 2025

    chart_image, (b, a, r_sq) = scatter(start_m, start_y, end_m, end_y)
    equation = f"y = {b:.4f}x + {a:.4f} (R² = {r_sq:.4f})"

    return render_template(
        'home.html',
        chart_image=chart_image,
        equation=equation,
        start_m=start_m,
        start_y=start_y,
        end_m=end_m,
        end_y=end_y,
    )

if __name__ == '__main__':
    import os

    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=os.environ.get('FLASK_DEBUG', '0') == '1'
    )
