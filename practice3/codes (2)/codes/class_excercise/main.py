from flask import Flask, redirect, render_template, request

app = Flask(__name__)


class User:
    def __init__(self, user_id, nickname, password):
        self.user_id = user_id
        self.nickname = nickname
        self.password = password
        self.friends = []


users = {

}


@app.errorhandler(404)
def error(e):
    return redirect('/')


@app.route('/')
def homepage():
    return render_template('home_page.html')


@app.route('/signup')
def signup():
    user_id = request.args.get('id')
    nickname = request.args.get('nickname')
    password = request.args.get('password')
    if not user_id or not password:
        return render_template('home_page.html', error='You have to enter your ID and password')
    if user_id in users.keys():
        return render_template('home_page.html', error='This ID is already registered')
    if any(user.nickname == nickname for user in users.values()):
        return render_template('home_page.html', error='This nickname is already taken, please try another nickname')
    new_user = User(user_id, nickname, password)
    users[user_id] = new_user
    url = f'/{user_id}/{password}'
    return redirect(url)


@app.route('/<string:user_id>/<string:password>')
def login(user_id, password):
    add_friend = request.args.get('add')
    remove_friend = request.args.get('remove')
    if user_id in users.keys():
        if users[user_id].password == password:
            if add_friend:
                if add_friend == users[user_id].nickname:
                    return render_template('user_page.html', user=users[user_id],
                                           error='You can’t add yourself as a friend')
                if not any(user.nickname == add_friend for user in users.values()):
                    return render_template('user_page.html', user=users[user_id],
                                           error='This user does not exist')
                if add_friend in users[user_id].friends:
                    return render_template('user_page.html', user=users[user_id],
                                           error='This friend is already in your list')
                users[user_id].friends.append(add_friend)
            if remove_friend:
                users[user_id].friends.remove(remove_friend)
            return render_template('user_page.html', user=users[user_id])

        else:
            return render_template('home_page.html',
                                   error='incorrect details')
    else:
        return render_template('home_page.html',
                               error='incorrect details')


if __name__ == "__main__":
    app.run(debug=True)
