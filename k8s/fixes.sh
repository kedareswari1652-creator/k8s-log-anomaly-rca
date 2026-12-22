kubectl patch deployment session-db -n sock-shop --type=json -p='[{"op":"add","path":"/spec/template/spec/containers/0/args","value":["redis-server","--save",""]}]'
kubectl set image deployment/carts-db -n sock-shop '*=mongo:4.4'
kubectl set image deployment/orders-db -n sock-shop '*=mongo:4.4'
