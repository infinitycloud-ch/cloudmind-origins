#!/bin/bash

# Color definitions
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
MAGENTA='\033[0;35m'
BOLD='\033[1m'
UNDERLINE='\033[4m'
NC='\033[0m' # No Color

# Log file
LOG_FILE="toolbox.log"

# Hardcoded Jupyter Token
HARDCODED_TOKEN="YOUR_JUPYTER_TOKEN"

# Function to print a styled header
print_header() {
    printf "${CYAN}${BOLD}"
    printf "########################################\n"
    printf "#                                      #\n"
    printf "#      Welcome to Kubernetes Toolbox   #\n"
    printf "#                                      #\n"
    printf "########################################\n"
    printf "${NC}"
}

# Logging function
log() {
    printf "${BLUE}[$(date '+%Y-%m-%d %H:%M:%S')] $1${NC}\n" | tee -a $LOG_FILE
}

# Check if namespace exists
namespace_exists() {
    kubectl get namespace "$1" >/dev/null 2>&1
}

# Create namespace if it does not exist
create_namespace() {
    if ! namespace_exists "$1"; then
        log "Namespace $1 does not exist. Creating it..."
        kubectl create namespace "$1"
    fi
}

# Delete existing resources
delete_existing_resources() {
    local POD_NAME=$1
    log "Checking for existing resources with name $POD_NAME..."

    if kubectl get deployment "$POD_NAME" -n jupyterlab >/dev/null 2>&1; then
        log "Deleting existing deployment $POD_NAME..."
        kubectl delete deployment "$POD_NAME" -n jupyterlab --grace-period=0 --force >> $LOG_FILE 2>&1
    fi

    if kubectl get svc "$POD_NAME-service" -n jupyterlab >/dev/null 2>&1; then
        log "Deleting existing service $POD_NAME-service..."
        kubectl delete svc "$POD_NAME-service" -n jupyterlab --grace-period=0 --force >> $LOG_FILE 2>&1
    fi
}

# Create deployment and service
create_deployment() {
    printf "${CYAN}Enter the new pod name: ${NC}"
    read POD_NAME
    printf "${CYAN}Enter the folder name: ${NC}"
    read FOLDER_NAME

    printf "${YELLOW}Select IP assignment for the service:${NC}\n"
    printf "${GREEN}1. Dynamic IP${NC}\n"
    printf "${GREEN}2. Fixed IP (<PUBLIC_IP>)${NC}\n"
    printf "${YELLOW}Choose an option [1-2]: ${NC}"
    read IP_OPTION

    if [[ $IP_OPTION == "1" ]]; then
        IP_ASSIGNMENT="# loadBalancerIP: <PUBLIC_IP>"
    elif [[ $IP_OPTION == "2" ]]; then
        IP_ASSIGNMENT="loadBalancerIP: <PUBLIC_IP>"
    else
        printf "${RED}Invalid option. Defaulting to dynamic IP.${NC}\n"
        IP_ASSIGNMENT="# loadBalancerIP: <PUBLIC_IP>"
    fi

    mkdir -p "$FOLDER_NAME"
    cd "$FOLDER_NAME" || exit

    delete_existing_resources "$POD_NAME"

    # Get existing deployment as template
    EXISTING_DEPLOYMENT=$(kubectl get deployment jupyterlab -n jupyterlab -o yaml 2>/dev/null)
    
    if [ -z "$EXISTING_DEPLOYMENT" ]; then
        log "${RED}No existing deployment found to use as template. Using default configuration.${NC}"
        # Here you would put your default deployment YAML
        MODIFIED_DEPLOYMENT=$(cat <<EOF
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ${POD_NAME}
  namespace: jupyterlab
spec:
  replicas: 1
  selector:
    matchLabels:
      app: ${POD_NAME}
  template:
    metadata:
      labels:
        app: ${POD_NAME}
    spec:
      securityContext:
        runAsUser: 0
        runAsGroup: 0
      containers:
        - name: ${POD_NAME}
          image: jupyter/base-notebook:python-3.10
          command: 
            - "sh"
            - "-c"
            - |
              apt-get update && apt-get install -y git sudo ffmpeg libsndfile1 portaudio19-dev python3-pyaudio && \
              pip install --upgrade pip && \
              pip install --no-cache-dir numpy pandas seaborn scikit-learn streamlit librosa pydub scipy && \
              jupyter lab --allow-root --notebook-dir=/data --LabApp.token=${HARDCODED_TOKEN} --port=80
          ports:
            - containerPort: 80
            - containerPort: 8501
            - containerPort: 8502
            - containerPort: 8503
          volumeMounts:
            - name: ${POD_NAME}-storage
              mountPath: /data
          resources:
            requests:
              cpu: 500m
              memory: 1Gi
            limits:
              cpu: 2000m
              memory: 4Gi
      volumes:
        - name: ${POD_NAME}-storage
          persistentVolumeClaim:
            claimName: jupyterlab-pvc
EOF
)
    else
        MODIFIED_DEPLOYMENT=$(echo "$EXISTING_DEPLOYMENT" | sed "s/name: jupyterlab/name: $POD_NAME/g" | \
                             sed "s/app: jupyterlab/app: $POD_NAME/g")
    fi

    # Create service YAML
    SERVICE_YAML=$(cat <<EOF
apiVersion: v1
kind: Service
metadata:
  name: ${POD_NAME}-service
  namespace: jupyterlab
spec:
  type: LoadBalancer
  selector:
    app: ${POD_NAME}
  ${IP_ASSIGNMENT}
  ports:
    - name: http
      protocol: TCP
      port: 80
      targetPort: 80
    - name: streamlit-8501
      protocol: TCP
      port: 8501
      targetPort: 8501
    - name: streamlit-8502
      protocol: TCP
      port: 8502
      targetPort: 8502
    - name: streamlit-8503
      protocol: TCP
      port: 8503
      targetPort: 8503
EOF
)

    echo "$MODIFIED_DEPLOYMENT" > ${POD_NAME}_deployment.yaml
    echo "$SERVICE_YAML" > ${POD_NAME}_service.yaml

    create_namespace "jupyterlab"

    log "Applying deployment and service..."
    kubectl apply -f ${POD_NAME}_deployment.yaml >> $LOG_FILE 2>&1
    kubectl apply -f ${POD_NAME}_service.yaml >> $LOG_FILE 2>&1

    log "Waiting for external IP..."
    EXTERNAL_IP=""
    COUNTER=0
    while [ -z "$EXTERNAL_IP" ] && [ $COUNTER -lt 30 ]; do
        EXTERNAL_IP=$(kubectl get svc ${POD_NAME}-service -n jupyterlab -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
        if [ -z "$EXTERNAL_IP" ]; then
            printf "."
            sleep 2
            COUNTER=$((COUNTER + 1))
        fi
    done
    printf "\n"

    if [ -n "$EXTERNAL_IP" ]; then
        log "External IP assigned: $EXTERNAL_IP"
        log "Access JupyterLab: http://$EXTERNAL_IP:80/?token=${HARDCODED_TOKEN}"
        log "Access Streamlit: http://$EXTERNAL_IP:8501"
    else
        log "${RED}Timeout waiting for external IP. Check service status manually.${NC}"
    fi

    printf "\n${YELLOW}Press [Enter] to return to the menu...${NC}"
    read
}

# Apply existing YAML files
apply_yaml() {
    printf "${CYAN}Enter the pod name: ${NC}"
    read POD_NAME
    printf "${CYAN}Enter the folder name containing the YAML files: ${NC}"
    read FOLDER_NAME

    if [ -d "$FOLDER_NAME" ]; then
        log "Navigating to folder $FOLDER_NAME"
        cd "$FOLDER_NAME" || exit

        if [ -f "${POD_NAME}_deployment.yaml" ] && [ -f "${POD_NAME}_service.yaml" ]; then
            kubectl apply -f ${POD_NAME}_deployment.yaml >> $LOG_FILE 2>&1
            kubectl apply -f ${POD_NAME}_service.yaml >> $LOG_FILE 2>&1
            log "YAML files applied for pod ${POD_NAME}."
        else
            log "${RED}YAML files not found in the specified folder.${NC}"
        fi
    else
        log "${RED}Folder does not exist.${NC}"
    fi

    printf "\n${YELLOW}Press [Enter] to return to the menu...${NC}"
    read
}

# Check deployment status
check_status() {
    printf "${CYAN}Enter the pod name to check: ${NC}"
    read POD_NAME

    log "Checking status of pod ${POD_NAME}..."
    
    # Get pod status
    printf "\n${CYAN}Pod Status:${NC}\n"
    kubectl get pods -n jupyterlab -o wide | grep "${POD_NAME}"
    
    # Get service status
    printf "\n${CYAN}Service Status:${NC}\n"
    kubectl get svc -n jupyterlab -o wide | grep "${POD_NAME}"

    printf "\n${YELLOW}Press [Enter] to return to the menu...${NC}"
    read
}

# Display access information
display_access_info() {
    printf "${CYAN}Enter the pod name: ${NC}"
    read POD_NAME

    log "Fetching access information for pod ${POD_NAME}..."

    EXTERNAL_IP=$(kubectl get svc ${POD_NAME}-service -n jupyterlab -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
    
    if [ -z "$EXTERNAL_IP" ]; then
        log "${RED}External IP not available yet.${NC}"
    else
        log "Access URLs for ${POD_NAME}:"
        log "JupyterLab: http://$EXTERNAL_IP:80/?token=${HARDCODED_TOKEN}"
        log "Streamlit: http://$EXTERNAL_IP:8501"
    fi

    printf "\n${YELLOW}Press [Enter] to return to the menu...${NC}"
    read
}

# Delete environment
delete_environment() {
    printf "${CYAN}Enter the pod name to delete: ${NC}"
    read POD_NAME

    printf "${RED}Are you sure you want to delete ${POD_NAME}? [y/N]: ${NC}"
    read CONFIRM

    if [[ $CONFIRM =~ ^[Yy]$ ]]; then
        log "Deleting deployment and service for pod ${POD_NAME}..."
        delete_existing_resources "$POD_NAME"
        log "Deleted deployment and service for pod ${POD_NAME}."
    else
        log "Deletion cancelled."
    fi

    printf "\n${YELLOW}Press [Enter] to return to the menu...${NC}"
    read
}

# View pod logs
view_pod_logs() {
    printf "${CYAN}Enter the pod name to view logs: ${NC}"
    read POD_NAME
    
    log "Fetching logs for pod ${POD_NAME}..."
    
    POD_FULL_NAME=$(kubectl get pods -n jupyterlab | grep "$POD_NAME" | awk '{print $1}')
    
    if [ -z "$POD_FULL_NAME" ]; then
        printf "${RED}Pod $POD_NAME not found.${NC}\n"
    else
        log "Showing logs for $POD_FULL_NAME. Press Ctrl+C to exit."
        kubectl logs -f -n jupyterlab "$POD_FULL_NAME"
    fi
    
    printf "\n${YELLOW}Press [Enter] to return to the menu...${NC}"
    read
}

# Display menu
display_menu() {
    clear
    print_header
    printf "\n${MAGENTA}${BOLD}Kubernetes Toolbox Menu:${NC}\n\n"
    printf "${CYAN}1. Create new deployment with IP choice (dynamic or fixed)${NC}\n"
    printf "${CYAN}2. Apply existing YAML files (use this to reapply changes)${NC}\n"
    printf "${CYAN}3. Check deployment status (see current status and IP)${NC}\n"
    printf "${CYAN}4. Display current IP and access information (view URLs)${NC}\n"
    printf "${CYAN}5. Delete an environment${NC}\n"
    printf "${CYAN}6. View pod logs${NC}\n"
    printf "${CYAN}7. Exit (close the toolbox)${NC}\n\n"
    printf "${YELLOW}Select an option: ${NC}"
}

# Main script logic
while true; do
    display_menu
    read option

    case $option in
        1)
            create_deployment
            ;;
        2)
            apply_yaml
            ;;
        3)
            check_status
            ;;
        4)
            display_access_info
            ;;
        5)
            delete_environment
            ;;
        6)
            view_pod_logs
            ;;
        7)
            printf "${GREEN}Exiting Kubernetes Toolbox. Goodbye!${NC}\n"
            exit 0
            ;;
        *)
            printf "${RED}Invalid option. Please select again.${NC}\n"
            sleep 2
            ;;
    esac
done