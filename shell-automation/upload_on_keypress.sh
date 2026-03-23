#!/bin/bash

# Colors for better UI experience
BLUE='\033[1;34m'
GREEN='\033[1;32m'
RED='\033[1;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

NAMESPACE="jupyterlab"
POD_NAME=$(kubectl get pods -n $NAMESPACE -l app=jupyterlab -o jsonpath='{.items[0].metadata.name}')
SOURCE_FILE="/Users/panda/download_code/test.py"
TARGET_PATH="/data/pages/1 TEST_AI_Architect.py"

function check_pod_ready() {
    if [ -z "$POD_NAME" ]; then
        echo -e "${RED}Error: No running JupyterLab pod found in namespace '$NAMESPACE'.${NC}"
        exit 1
    fi
}

function upload_test_py() {
    check_pod_ready

    echo -e "${BLUE}Uploading $SOURCE_FILE to $POD_NAME:$TARGET_PATH...${NC}"
    kubectl cp "$SOURCE_FILE" "$NAMESPACE/$POD_NAME:$TARGET_PATH"

    if [ $? -eq 0 ]; then
        echo -e "${GREEN}File uploaded successfully!${NC}"
    else
        echo -e "${RED}Failed to upload file.${NC}"
    fi
}

# Main script logic
echo -e "${YELLOW}Press '9' to upload test.py to /data/pages. Press 'q' to quit.${NC}"

while true; do
    read -n 1 -s key
    if [ "$key" == "9" ]; then
        upload_test_py
    elif [ "$key" == "q" ]; then
        echo -e "${YELLOW}Exiting...${NC}"
        exit 0
    fi
done