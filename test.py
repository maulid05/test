import datetime

users = {
 'alice': {'quota': 3, 'executed': 0},
 'bob': {'quota': 5, 'executed': 0}
}

tasks = [
 {'user': 'alice', 'time': '14.15', 'action': 'sync', 'target': '/data/x'},
 {'user': 'bob', 'time': '14.15', 'action': 'backup', 'target': '/srv/y'},
 {'user': 'alice', 'time': '12:00', 'action': 'delete', 'target': '/tmp/z'},
]

def run():
 now = datetime.datetime.now().strftime('%H:%M')
 print(f"Current time: {now}")
 for task in tasks:
     if task['time'] == now:
         user = task['user']
         if users[user]['executed'] >= users[user]['quota']:
             print(f"{user} has exceeded quota.")
             continue
         print(f"Executing {task['action']} on {task['target']} for {user}")
         users[user]['executed'] += 1

run()

class userManager:
    def __init__(self, user_data):
        self.users = user_data

    def reset_quotas(self):
        for user in self.users:
            self.users[user]['executed'] = 0

    def get_user_status(self, username):
        return self.users.get(username, "User not found")

class Task:
    def __init__(self, user, action, target, schedule_time, params=None):
        self.user = user
        self.action = action
        self.target = target
        self.schedule_time = schedule_time
        self.params = params or {}

    def execute(self):
        print(f"Executing {self.action} on {self.target} for {self.user}")

class TaskExecutor:

    def execute(self, task):
        print(f"Executing {task.action}")
    

