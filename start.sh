#!/bin/bash
gunicorn scraper:app --bind 0.0.0.0:$PORT