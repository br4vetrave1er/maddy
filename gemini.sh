#!/bin/bash

# Helper script to run the Gemini Agent in Docker

if [ "$1" == "bash" ] || [ "$1" == "shell" ]; then
    # Start an interactive shell
    docker compose run --rm --entrypoint /bin/bash agent
else
    # Run the agent CLI
    docker compose run --rm agent "$@"
fi
