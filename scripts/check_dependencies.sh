#!/bin/bash

echo "Checking dependencies..."
command -v kubectl >/dev/null 2>&1 || { echo >&2 "kubectl is required but it's not installed. Aborting."; exit 1; }
command -v az >/dev/null 2>&1 || { echo >&2 "az is required but it's not installed. Aborting."; exit 1; }
echo -e "${GREEN}All dependencies are installed.${NC}"
read -p "Press [Enter] key to continue..."
