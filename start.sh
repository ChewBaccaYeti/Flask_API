#!/bin/bash

@REM  set -e

.venv/bin/python -m flask --app src.app:create_app run --debug