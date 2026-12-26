#!/bin/bash

python main.py --help

python main.py -i data/habits.json -o data/output.json --mode process

python main.py -i data/habits.json -o data/output.json --mode analyze --category здоровье

python main.py -i data/habits.json -o data/output.json --mode stats

python main.py -i data/habits.json -o data/output.json --mode process --verbose