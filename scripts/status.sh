#!/bin/bash

kubectl get pods --namespace jupyterlab
kubectl get services --namespace jupyterlab
read -p "Press [Enter] key to continue..."
