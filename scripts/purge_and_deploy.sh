#!/bin/bash

echo -e "${RED}Are you sure you want to purge and deploy? This action will recreate all resources. (y/n): ${NC}"
read confirm
if [ "$confirm" = "y" ]; then
    echo "Purging all resources except the Persistent Volume and ConfigMap..."
    kubectl delete deployment jupyterlab --namespace jupyterlab
    kubectl delete service jupyterlab --namespace jupyterlab
    echo -e "${GREEN}Resources deleted. Recreating Persistent Volume Claim and other resources...${NC}"

    echo "Updating ConfigMap with local files..."
    kubectl create configmap jupyterlab-config --from-file=/Users/panda/googleprod/milou --namespace jupyterlab --dry-run=client -o yaml | kubectl apply -f -

    echo "Recreating Deployment and Service..."
    kubectl apply -f jupyterlab-deployment.yaml
    kubectl apply -f jupyterlab-service.yaml
    echo -e "${GREEN}Purge and deploy completed.${NC}"
else
    echo -e "${YELLOW}Purge and deploy canceled.${NC}"
fi
read -p "Press [Enter] key to continue..."
