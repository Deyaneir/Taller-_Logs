#!/bin/bash
mkdir -p split
split -l 3 -d entrada.txt split/splits_ --additional-suffix=.txt
