#!/bin/bash

cd $(dirname "$0")
coverage run -m pytest
coverage report
coverage annotate
