#!/bin/bash

echo "Creating necessary files..."
cat <<EOF2 > jupyterlab-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: jupyterlab
  namespace: jupyterlab
spec:
  replicas: 1
  selector:
    matchLabels:
      app: jupyterlab
  template:
    metadata:
      labels:
        app: jupyterlab
    spec:
      containers:
        - name: jupyterlab
          image: jupyter/base-notebook:python-3.10
          command: ["sh", "-c", "pip install -r /data/requirements.txt && streamlit run /data/app.py --server.port=8501 & start.sh jupyter lab --LabApp.token=YOUR_JUPYTER_TOKEN"]
          args: ["--notebook-dir=/data"]
          ports:
            - containerPort: 8888
            - containerPort: 8501
          env:
            - name: LIVEKIT_API_KEY
              value: "YOUR_API_KEY"
            - name: LIVEKIT_API_SECRET
              value: "YOUR_API_KEY"
            - name: ELEVEN_API_KEY
              value: "YOUR_API_KEY"
            - name: DEEPGRAM_API_KEY
              value: "YOUR_API_KEY"
            - name: OPENAI_API_KEY
              value: "YOUR_API_KEY"
            - name: GROQ_API_KEY
              value: "YOUR_API_KEY"
          volumeMounts:
            - name: jupyterlab-config
              mountPath: /data
      volumes:
        - name: jupyterlab-config
          configMap:
            name: jupyterlab-config
EOF2

cat <<EOF2 > jupyterlab-service.yaml
apiVersion: v1
kind: Service
metadata:
  name: jupyterlab
  namespace: jupyterlab
spec:
  selector:
    app: jupyterlab
  ports:
  - protocol: TCP
    port: 8888
    targetPort: 8888
  - protocol: TCP
    port: 8501
    targetPort: 8501
  type: LoadBalancer
  loadBalancerIP: <PUBLIC_IP>
EOF2

echo -e "${GREEN}Necessary files created.${NC}"
read -p "Press [Enter] key to continue..."
