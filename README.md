# Newtonian Physics Simulation

This is your typical simple, crude little planetary simulation in Python. The goal of this is not to look pretty or be impressive, but to demonstrate the application of simple newtonian physics in a fun demonstration!

This project is extremely simple so you can tinker around with it. In future I hope to add collisions and other cool stuff to this!

##  Running installations
Requirements:
- PyGame
- Python 3

1. Clone this repo
```
git clone https://github.com/SDSCodes/NewtonianPhysicsSimulation.git
```
2. Make a new virtual environment in the repository directory
```
python3 -m venv .venv
```
3. Download requirements
```
pip3 install -r requirements.txt
```
4. Run!
```
python3 main.py
```

## Usage Guide
- Left-click where you would like to spawn a planet. In the dialogue that opens, enter the mass of the planet (x10^6 works well!)
- Use space bar to pause/play the simulation
- Right click and drag to set the velocity of a planet.