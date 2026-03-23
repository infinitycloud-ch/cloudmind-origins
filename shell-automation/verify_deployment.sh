#!/bin/bash
# Usage: ./verify_deployment.sh

echo "Checking pod status..."
kubectl get pods -l app=atlas-google -n default

echo "Getting service details..."

# Manually specifying the correct URLs
EXTERNAL_IP=$(kubectl get services atlas-google -n default -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
JUPYTERLAB_PORT="80"
STREAMLIT_PORT="81"

JUPYTERLAB_URL="http://${EXTERNAL_IP}:${JUPYTERLAB_PORT}/lab?token=YOUR_JUPYTER_TOKEN"
STREAMLIT_URL="http://${EXTERNAL_IP}:${STREAMLIT_PORT}"

echo "JupyterLab URL: ${JUPYTERLAB_URL}"
echo "Streamlit URL: ${STREAMLIT_URL}"
