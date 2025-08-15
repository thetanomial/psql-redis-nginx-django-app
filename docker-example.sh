#!/bin/bash

echo "My running containers..."
docker ps

echo ""
echo "Container names:"
docker ps --format "{{.Command}}"

echo ""
echo "Total running services : $(docker ps -q | wc -l)"