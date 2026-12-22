#!/bin/bash
# usage: ./run_fault.sh <yaml-file> <fault-type> <target>
set -e
kubectl apply -f "$1"
S=$(date +%s); echo "START: $(date)"
sleep 150
echo "--- DURING FAULT ---"
kubectl get pods -n sock-shop | grep "$3"
kubectl logs -n load deploy/locust --tail=12
sleep 150
kubectl delete -f "$1"
echo "$2,$3,$S,$((S+300))" >> faults.csv
echo "--- RECOVERY (3 min) ---"
sleep 180
kubectl get pods -n sock-shop | grep "$3"
kubectl logs -n load deploy/locust --tail=12
cat faults.csv
