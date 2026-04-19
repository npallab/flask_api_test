import flask
from flask import request, render_template,jsonify
from src.logger import get_logger


logger = get_logger(__name__)

app = flask.Flask(__name__)

# Dynamic route for testing IDs
@app.route('/home/<int:user_id>', methods=['GET'])
def home(user_id):
    logger.info(f"Home page accessed for user {user_id}")
    return f"Welcome to the Home Page for user {user_id}"

# Main landing page with the form
@app.route('/', methods=['POST', 'GET'])
def index():
    if request.method == 'POST':
        try:
            # 1. Collect inputs
            # Using .to_dict() makes it easier for the HTML template to read
            inputs = request.form.to_dict()
            
            user_name = inputs.get('user_name')
            logger.info(f"Form submitted for user: {user_name}")
            
            # 2. Prediction Logic (Placeholder)
            # This is where your model_trainer.predict logic would go
            result = "Confirmed" 
            
            # 3. Render result
            return render_template('result.html', result=result, inputs=inputs)
            
        except Exception as e:
            logger.error(f"Error processing form: {str(e)}")
            return f"An error occurred: {e}", 500
    else:
        # GET request: Show the form
        return render_template('index.html')
    
@app.route('/api', methods=['GET', 'POST'])
def api_index():
    if request.method == 'POST':
        # Grab JSON data sent by JS
        data = request.get_json() 
        
        user_name = data.get('user_name')
        # ... perform your prediction logic here ...
        prediction = "Confirmed"
        
        # Return JSON back to JS, NOT a rendered template
        return jsonify({
            "status": [ "Confirmed", "Denied", "Pending"],
            "result": prediction,
            "user": user_name
        })
    
    return render_template('index_api.html')

if __name__ == "__main__":
    # If port 5000 is busy, you can use port=8080
    app.run(debug=True)