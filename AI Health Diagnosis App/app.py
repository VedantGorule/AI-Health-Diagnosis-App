from website import create_app
from flask import request, render_template

app = create_app()

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'GET':
        return render_template('predict_form.html')
        
    if request.method == 'POST':
        gender = request.form.get('gender')
        if not gender:
            return render_template('predict_form.html', 
                                 error="Please select a gender")
        
        try:
            if gender == 'female':
                # Your existing female prediction code
                pass
            else:
                return render_template('predict_form.html', 
                                     error="Male predictions coming soon!")
                
        except Exception as e:
            return render_template('predict_form.html', 
                                 error="An error occurred during prediction")

if __name__ == '__main__':
	app.run()
