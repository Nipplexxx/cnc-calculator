from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    calc_type = request.form.get('calc_type')
    result = ""
    
    try:
        if calc_type == 'rpm':
            # Обороты шпинделя: n = (1000 * Vc) / (π * D)
            vc = float(request.form.get('vc', 0))
            diameter = float(request.form.get('diameter', 0))
            if diameter > 0:
                rpm = (1000 * vc) / (3.1416 * diameter)
                result = f"Обороты шпинделя: {rpm:.0f} об/мин"
            else:
                result = "Диаметр должен быть больше 0"
                
        elif calc_type == 'feed':
            # Подача: F = n * z * fz
            rpm = float(request.form.get('rpm', 0))
            teeth = float(request.form.get('teeth', 0))
            fz = float(request.form.get('fz', 0))
            feed = rpm * teeth * fz
            result = f"Подача: {feed:.1f} мм/мин"
            
        elif calc_type == 'chipload':
            # Подача на зуб
            feed = float(request.form.get('feed', 0))
            rpm = float(request.form.get('rpm2', 0))
            teeth = float(request.form.get('teeth2', 0))
            if rpm > 0 and teeth > 0:
                fz = feed / (rpm * teeth)
                result = f"Подача на зуб: {fz:.4f} мм/зуб"
            else:
                result = "RPM и число зубьев должны быть больше 0"
                
        elif calc_type == 'time':
            # Время обработки
            length = float(request.form.get('length', 0))
            feed = float(request.form.get('feed_time', 0))
            if feed > 0:
                time_min = length / feed
                result = f"Время прохода: {time_min:.2f} мин ({time_min*60:.0f} сек)"
            else:
                result = "Подача должна быть больше 0"
        else:
            result = "Выберите тип расчёта"
            
    except ValueError:
        result = "Ошибка: введите корректные числа"
    
    return render_template('result.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
