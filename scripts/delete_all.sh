#!/bin/bash

echo -e "${RED}Are you sure you want to delete all resources? This action cannot be undone. (y/n): ${NC}"
read confirm
if [ "$confirm" = "y" ]; then
    echo "Deleting all resources except ConfigMap..."
    kubectl delete deployment jupyterlab --namespace jupyterlab
    kubectl delete service jupyterlab --namespace jupyterlab
    echo -e "${GREEN}All resources deleted except ConfigMap and Persistent Volume.${NC}"
else
    echo -e "${YELLOW}Deletion canceled.${NC}"
fi
read -p "Press [Enter] key to continue..."
