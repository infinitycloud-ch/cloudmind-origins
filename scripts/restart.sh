#!/bin/bash

echo "Restarting deployment..."
kubectl rollout restart deployment jupyterlab --namespace jupyterlab
echo -e "${GREEN}Restart initiated.${NC}"
read -p "Press [Enter] key to continue..."
