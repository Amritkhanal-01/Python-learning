import shelve
with shelve.open("data.db") as db:
    db["x"] = 10