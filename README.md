# Boot.dev Guided Projects

Small projects I build while working through the [Boot.dev](https://www.boot.dev)
curriculum. Each one lives in its own folder with its own README.

| Project | Course | What it does |
| --- | --- | --- |
| [bookbot](bookbot/) | Build a BookBot in Python | Counts words and letter frequencies in a text file and prints a report |
| [asteroids](asteroids/) | Build Asteroids | Pygame clone of the arcade game: thrust, shoot, and split asteroids |

## Running a project

Most folders are self-contained Python 3 with no third-party dependencies:

```sh
cd bookbot
python3 main.py books/frankenstein.txt
```

`asteroids` depends on Pygame, so it runs through [uv](https://docs.astral.sh/uv/):

```sh
cd asteroids
uv run main.py
```

## Certificates

Course certificates live on my [profile README](https://github.com/reeseroyster/reeseroyster#certifications--courses).
