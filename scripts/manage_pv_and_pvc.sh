#!/bin/bash

# Define colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[1;34m'
NC='\033[0m' # No Color

# Clear the terminal
clear

# Display header
echo -e "${BLUE}*****************************"
echo -e "Manage PV and PVC for JupyterLab"
echo -e "*****************************${NC}"

# Function to create PV
create_pv() {
    echo -e "${YELLOW}Creating Persistent Volume (PV)...${NC}"
    cat <<EOF2 > jupyterlab-pv.yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: jupyterlab-pv
spec:
  capacity:
    storage: 10Gi
  accessModes:
    - ReadWriteOnce
  azureDisk:
    kind: Managed
    diskName: myAKSDisk
    diskURI: /subscriptions/0f463f7d-ba4f-44f6-8b32-34d2837b5fab/resourceGroups/AzureGroup/providers/Microsoft.Compute/disks/myAKSDisk
EOF2
    kubectl apply -f jupyterlab-pv.yaml
}

# Function to create PVC
create_pvc() {
    echo -e "${YELLOW}Creating Persistent Volume Claim (PVC)...${NC}"
    cat <<EOF2 > jupyterlab-pvc.yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: jupyterlab-pvc
  namespace: jupyterlab
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
  storageClassName: ""
  volumeName: jupyterlab-pv
EOF2
    kubectl apply -f jupyterlab-pvc.yaml
}

# Function to verify resources
verify_resources() {
    echo -e "${YELLOW}Verifying PV and PVC...${NC}"
    PV_STATUS=$(kubectl get pv jupyterlab-pv -o jsonpath='{.status.phase}')
    PVC_STATUS=$(kubectl get pvc -n jupyterlab jupyterlab-pvc -o jsonpath='{.status.phase}')

    if [ "$PV_STATUS" = "Bound" ] && [ "$PVC_STATUS" = "Bound" ]; then
        echo -e "${GREEN}PV and PVC are successfully bound.${NC}"
    else
        echo -e "${RED}PV and PVC are not bound. Please check the resources.${NC}"
        echo "PV Status: $PV_STATUS"
        echo "PVC Status: $PVC_STATUS"
    fi
}

# Main menu
while true; do
    clear
    echo -e "${BLUE}*****************************"
    echo -e "Manage PV and PVC for JupyterLab"
    echo -e "*****************************${NC}"
    echo -e "${YELLOW}============================="
    echo -e "Please Select an Option"
    echo -e "=============================${NC}"
    echo -e "1) Create PV"
    echo -e "2) Create PVC"
    echo -e "3) Verify PV and PVC"
    echo -e "4) Exit"
    echo -n "Option: "
    read option

    case $option in
        1)
            create_pv
            echo -e "${GREEN}Persistent Volume (PV) created.${NC}"
            read -p "Press [Enter] key to continue..."
            ;;
        2)
            create_pvc
            echo -e "${GREEN}Persistent Volume Claim (PVC) created.${NC}"
            read -p "Press [Enter] key to continue..."
            ;;
        3)
            verify_resources
            read -p "Press [Enter] key to continue..."
            ;;
        4)
            echo "Exiting..."
            exit 0
            ;;
        *)
            echo -e "${RED}Invalid option!${NC}"
            read -p "Press [Enter] key to continue..."
            ;;
    esac
done
