from flask import Flask, redirect, render_template
import logging
from datetime import date

app = Flask(__name__)

logging.basicConfig(level=logging.DEBUG)


@app.errorhandler(404)
def invalid_route(e):
    return redirect("http://127.0.0.1:5000/")


@app.route('/')
def homepage():
    return render_template("main_page.html")


@app.route('/<string:name>/<int:year_of_birth>/<string:gender>')
def MainPageShowReport(name, year_of_birth, gender):
    year_now = date.today().year
    begin_work_age = 21
    if gender == "m":
        gender = "Male"
        retirement_age = 67
    elif gender == "f":
        gender = "Female"
        retirement_age = 62
    else:
        return 'You entered a wrong gender'
    start_work_year = year_of_birth + begin_work_age
    end_work_year = year_of_birth + retirement_age
    years_left = max((end_work_year - year_now), 0)

    return render_template('report_page.html',
                           name=name,
                           year_of_birth=year_of_birth,
                           gender=gender,
                           year_now=year_now,
                           start_work_year=start_work_year,
                           begin_work_age=begin_work_age,
                           retirement_age=retirement_age,
                           end_work_year=end_work_year,
                           years_left=years_left)


if __name__ == "__main__":
    app.run(debug=True)
