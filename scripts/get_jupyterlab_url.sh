#!/bin/bash

get_static_ip
echo "JupyterLab URL: http://<PUBLIC_IP>:8888/?token=YOUR_JUPYTER_TOKEN"
echo "Streamlit URL: http://<PUBLIC_IP>:8501"
read -p "Press [Enter] key to continue..."
