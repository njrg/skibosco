from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Initialize game state
game_state = {
        'players': 2,
        'scores': [0, 0],
        'history': []
        }

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        winner = int(request.form['winner'])
        loser_cards = int(request.form['loser_cards'])
        points = 25 + (5 * loser_cards)
        game_state['scores'][winner] += points
        game_state['history'].append({
            'winner': winner,
            'loser_cards': loser_cards,
            'points': points
            })
        return redirect(url_for('index'))
    return render_template('index.html', **game_state)

@app.route('/reset')
def reset():
    game_state['scores'] = [0, 0]
    game_state['history'] = []
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
