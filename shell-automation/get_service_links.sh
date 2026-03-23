#!/bin/bash

# Define variables
NAMESPACE="default"
JUPYTER_TOKEN="your_real_token_here"

# Get service details
echo "Getting service details..."
SERVICE_IP=$(kubectl get service atlas-google -n ${NAMESPACE} -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
JUPYTER_URL="http://${SERVICE_IP}:80/lab?token=${JUPYTER_TOKEN}"
STREAMLIT_URL="http://${SERVICE_IP}:81"

echo "JupyterLab URL: ${JUPYTER_URL}"
echo "Streamlit URL: ${STREAMLIT_URL}"
