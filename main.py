from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/budget', methods=['GET', 'POST'])
def budget():
    if request.method == 'POST':
        try:
            income = float(request.form.get('income', 0))
            needs = float(request.form.get('needs', 0))
            wants = float(request.form.get('wants', 0))
            savings = float(request.form.get('savings', 0))
            custom_goals = request.form.get('goals', '')

            suggestions = generate_ai_suggestions(income, needs, wants, savings)

            response = {
                "income": income,
                "allocation": {
                    "needs": needs,
                    "wants": wants,
                    "savings": savings
                },
                "goals": custom_goals,
                "suggestions": suggestions
            }

            if not os.path.exists('budgets.json'):
                with open('budgets.json', 'w') as f:
                    json.dump([], f)

            with open('budgets.json', 'r+') as f:
                data = json.load(f)
                data.append(response)
                f.seek(0)
                json.dump(data, f, indent=2)

            return jsonify({"status": "success", "data": response})

        except ValueError:
            return jsonify({"status": "error", "message": "Invalid input format."}), 400

    return render_template('budget.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/budgets')
def get_budgets():
    if not os.path.exists('budgets.json'):
        return jsonify([])
    with open('budgets.json', 'r') as f:
        data = json.load(f)
    return jsonify(data)

def generate_ai_suggestions(income, needs, wants, savings):
    suggestions = []
    target_needs = 0.5 * income
    target_wants = 0.3 * income
    target_savings = 0.2 * income

    if needs > target_needs:
        suggestions.append(f"Your spending on needs (${needs}) exceeds the recommended 50% (${target_needs:.2f}). Consider reducing fixed expenses.")
    else:
        suggestions.append("Your needs spending is within a healthy range.")

    if wants > target_wants:
        suggestions.append(f"Your wants (${wants}) are over the recommended 30% (${target_wants:.2f}). Try cutting back on non-essentials.")
    else:
        suggestions.append("Great control on discretionary spending!")

    if savings < target_savings:
        suggestions.append(f"You're saving less than 20% of your income. Consider increasing your savings to at least ${target_savings:.2f}.")
    else:
        suggestions.append("Solid savings plan! You're meeting or exceeding the 20% rule.")

    return suggestions

if __name__ == '__main__':
    # Use port from environment variable or default to 5000 for development
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
