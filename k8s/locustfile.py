import random
from locust import HttpUser, task, between

class Shopper(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.client.get("/login", auth=("user", "password"))
        self.items = [i for i in self.client.get("/catalogue").json() if i["price"] < 90]

    @task(5)
    def browse(self):
        item = random.choice(self.items)
        self.client.get("/")
        self.client.get("/detail.html?id=" + item["id"], name="/detail")

    @task(2)
    def buy(self):
        self.client.get("/login", auth=("user", "password"))
        self.client.delete("/cart")
        self.client.post("/cart", json={"id": random.choice(self.items)["id"]})
        self.client.post("/orders")
