from flask import Flask, render_template, request
import math

app = Flask(__name__)


def clean_num(n):
    if n == int(n):
        return int(n)
    return round(n, 2)


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    form_data = {'a': '', 'b': '', 'c': ''}

    if request.method == 'POST':
        a_raw = request.form.get('a', '').replace(',', '.')
        b_raw = request.form.get('b', '').replace(',', '.')
        c_raw = request.form.get('c', '').replace(',', '.')
        form_data = {'a': a_raw, 'b': b_raw, 'c': c_raw}

        try:
            if not a_raw or not b_raw or not c_raw:
                raise ValueError("Wszystkie pola muszą być wypełnione!")

            a = float(a_raw)
            b = float(b_raw)
            c = float(c_raw)

            if a == 0:
                raise ValueError("To nie jest równanie kwadratowe (a nie może być 0)!")

            delta = b ** 2 - 4 * a * c

            # Dodatek edukacyjny: Interpretacja geometryczna
            direction = "góry (parabola jest 'uśmiechnięta')" if a > 0 else "dołu (parabola jest 'smutna')"

            calc_steps = {
                'a': clean_num(a), 'b': clean_num(b), 'c': clean_num(c),
                'delta_formula': f"({clean_num(b)})^2 - 4 \\cdot {clean_num(a)} \\cdot {clean_num(c)}",
                'delta': clean_num(delta),
                'direction': direction
            }

            if delta > 0:
                calc_steps['type'] = 'two'
                root_delta = math.sqrt(delta)
                if root_delta == int(root_delta):
                    rd_val = int(root_delta)
                    calc_steps['x1_val'] = clean_num((-b - rd_val) / (2 * a))
                    calc_steps['x2_val'] = clean_num((-b + rd_val) / (2 * a))
                    calc_steps['is_irrational'] = False
                else:
                    # Formatowanie LaTeX dla ułamków
                    calc_steps[
                        'x1_text'] = f"\\frac{{ {-clean_num(b)} - \\sqrt{{ {clean_num(delta)} }} }}{{ {clean_num(2 * a)} }}"
                    calc_steps[
                        'x2_text'] = f"\\frac{{ {-clean_num(b)} + \\sqrt{{ {clean_num(delta)} }} }}{{ {clean_num(2 * a)} }}"
                    calc_steps['is_irrational'] = True
            elif delta == 0:
                calc_steps['type'] = 'one'
                calc_steps['x0_val'] = clean_num(-b / (2 * a))
            else:
                calc_steps['type'] = 'none'

            result = calc_steps
        except ValueError as e:
            error = "Wprowadzone dane muszą być liczbami!" if "could not convert" in str(e) else str(e)

    return render_template('index.html', result=result, error=error, form=form_data)


if __name__ == '__main__':
    import os

    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host='0.0.0.0', port=port)