import requests, sys
# syntax: python lb_stats.py <username> <load|update|gen> <time>

with open("auth", "r") as file:
    text = file.read().strip("\n").split(":")
    TOKEN = text[1]
    USERNAME = text[0]

AUTH_HEADER = {"Authorization": f"Token {TOKEN}"}


def authenticate(username, token):
    with open("auth", "w") as file:
        file.write(username + ":" + token)


def get_history(time):
    # time is 1m, 1w, 1d etc. Count here

    if time == "full":
        requests.get()

    # get all listen history to db
    # save last date and time to last_date file
    return


def update_local_stats():
    get_history()
    # get history from date and time from last_date file to now
    # save new date and time to last_date
    return


def get_stats():
    # get stats for timestamp from db
    return


def output_stats_cli():
    get_stats()
    # parse and format stats
    return


def genenerate_image():
    get_stats()
    # generate a stats image from peek
    return


action = sys.argv[1]

if action == "auth":
    username = sys.argv[2]
    token = sys.argv[3]
    authenticate(username, token)
if action == "load":
    get_history("full")
elif action == "update":
    update_local_stats()
elif action == "peek":
    time = sys.argv[2]
    get_stats()
elif action == "gen":
    time = sys.argv[2]
    genenerate_image()
