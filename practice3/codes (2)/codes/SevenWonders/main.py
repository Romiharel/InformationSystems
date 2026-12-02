from flask import Flask, render_template

app = Flask(__name__)


# Class for managing the data of a wonder
class WonderData():
    def __init__(self, name, construction_date, location):
        self.name = name
        self.construction_date = construction_date
        self.location = location

# list of wonders
list_of_wonders = [
    WonderData("Great Wall of China", "Since 7th century BC", "China"),
    WonderData("Petra", "100 BC", "Jordan"),
    WonderData("Christ the Redeemer", "October 12, 1931", "Brazil"),
    WonderData("Machu Picchu", "AD 1450", "Peru"),
    WonderData("Chichen Itza", "AD 600", "Mexico"),
    WonderData("Colosseum", "AD 80", "Italy"),
    WonderData("Taj Mahal", "AD 1648", "India")]


@app.route('/')
def ShowNewSevenWonders():
    return render_template("show_new_seven_wonders_data.html", list_of_wonders=list_of_wonders)


if __name__ == "__main__":
    app.run(debug=True)
