⚽ Football Imposter Game
📖 Project Overview
Football Imposter is a fun, social deduction game developed in Python. In each round, players are given a specific football-related term (e.g., "Offside", "VAR", "Hat-trick"), but one randomly selected player—the Imposter—is kept in the dark and receives no term. The genuine players must figure out who the imposter is through subtle discussions, while the imposter tries to blend in and guess the hidden term without getting caught.

🚀 Features
Randomized Role Assignment: The algorithm securely and randomly selects the imposter for each round.

Dynamic Term Database: Uses a diverse collection of football terminologies to keep the game fresh and challenging.

Interactive Gameplay: Step-by-step game loop that guides players through the term assignment, discussion phase, and voting.

Scalable Architecture: Built with a clean Python foundation, making it easy to integrate with web frameworks like Streamlit for UI enhancements.

🛠️ Technologies Used
Language: Python 3.x

Data Handling: Python standard libraries (random, json or sqlite for term management)

🎮 How to Play
Enter the names of the players participating in the game.

The system will discreetly show the secret football term to everyone except the imposter.

Players take turns saying a single word associated with the secret term.

After everyone has spoken, the group discusses and votes on who they think the imposter is.

If the group catches the imposter, they win! If the imposter survives the vote or correctly guesses the term, the imposter wins.

💻 How to Run Locally
Clone this repository to your local machine:

Bash
git clone https://github.com/alperengl23/Football-Imposter.git
Navigate to the project directory:

Bash
cd Football-Imposter
Run the Python script:

Bash
python imposter.py