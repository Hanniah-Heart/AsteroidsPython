# Asteroids Python
## Introduction
This is a guided project instructed by [Boot.dev](https://www.boot.dev).
The python based guided version of the project instructed at
[this course](https://www.boot.dev/courses/build-asteroids-python).
See the more guided and python based version at [this link](https://github.com/Hanniah-Heart/AsteroidsGo)

## Functionality at Present:
Opens a pygame window where the player can fly around a little triangle spaceship and shoot at asteroids unless they crash. The
shots split large asteroids into medium asteroids into small asteroids and destroy small asteroids. The game crashes and prints
Game Over if the play crashes into an asteroid. Also there's a logger tracking data about the gamestate for boot.dev.

## Commit History
### Commit 7: Boot.Dev Complete
Now the shots are rate limited, destroy small asteroids, and split large asteroids into smaller faster asteroids.
- Added a cooldown to player shots
- Added a split and kill functionality to shots colliding with asteroids
- Modified asteroid.py to add above functionality
- Modified main.py to add above functionality
- Modified player.py to add above functionality


### Commit 6: Tickle Blasters!!
We now can shoot little shots at a severly fast rate. These balls zoom and phase through everything in their path without
affecting anything. It's amusing to watch. I wouldn't be surprised if one of my friends reverts to this commit just to see it.
- Added constant SHOT_RADIUS of 5
- Added constant PLAYER SHOOT SPEED of 500
- Added shot.py and its class
- Modified player.py and its class to spawn shots when using the space button
- Modified main.py to track shots
- Added newlines to main.py for better readability


### Commit 5: Asteroids and Collisions
There are now randomly spawning asteroids of 3 different sizes that the player can run into. Running into them is game over.
- Updated this README.md
- Added game_events.jsonl to .gitignore as part of the lesson checks
- Added a collides with method to the CircleShape class
- Added more constants
- Added asteroid.py and asteroidfield.py
- Added initialization and group of the asteroidfield to main function
- Added a check every tick for all asteroids to see if they collided with the player and end the game if so


### Commit 4: Groups and Moving
We now can move the player thanks to a look of keypress detection. Also, in preparation for further features, all player instances
are now part of pygame.Group s that are updated or drawn respectively together.
- Updated this README.md
- Added turn and forward/backward speeds to constants.py
- Added movement related methods to the player class
- Modified main.py to update two pygame.Group 's rather than just the player


### Commit 3: Draw Player
We're going to hold off on updating the go version every lesson until we get through this course because I clearly need to know
more about what I'm doing before trying to automatically translate everything from pygame to gen2brain. That said, this commit
here on the python version, we've established classes and used them to draw a triangle on the screen that will soon be updated
to be the player's controllable "spaceship".
- Updated this README.md
- Added new constants to constants.py
- Added circleshape.py to define the basic object of the game
- Added player.py to define the shape and actions of the player
- Modified main.py to initialize and continually draw the player



### Commit 2: Empty Closable Window
So ironically this actually makes us par with the go version besides having a logger. Maybe a little be behind. We now create a
blank black window that can be closed. That's it. Still, this is a step that I have been dying for every time I've started
programming.
- Updated this README.md
- Modified main.py to create a pygame window that closes rather than printing debug lines


### Commit 1: Initial Files
We're off to a normal start. Right now we're just testing that I can do the basics and get
everything ready. I am a little bit further than the go version with the logger.py file, but that's
likely missing some details as I decided to try and commit the moment git was mentioned in the
guided project course. If it wasn't mentioned I might have waited for something more substantial
this time, but the course asks us to add a generated file called "game_state.jsonl" to the .gitignore
and that seemed an appropriate enough time to start commits.
- Started this README.md
- Added constants.py per instructions
- Added test code per the python lesson instructions
- Added logger.py with instructedly copied code
- Created virtual environment for this project
- Added pygame 2.6.1 and required python 3.13.15
