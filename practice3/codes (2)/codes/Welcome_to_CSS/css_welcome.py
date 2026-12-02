from flask import Flask, render_template

app = Flask(__name__)


# Associate the view function with two different URL patterns
@app.route('/')
def home():
    return render_template('main_page.html')


@app.route('/designed_homepage')
def designed_home():
    return render_template('designed_homepage.html')

# Run the application
if __name__ == '__main__':
    app.run(debug=True)
