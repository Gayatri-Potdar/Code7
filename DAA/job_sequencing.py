class Job:
    def __init__(self, job_id, deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit

def job_sequencing(jobs):
    jobs.sort(key=lambda x: x.profit, reverse=True)
    max_deadline = max(job.deadline for job in jobs)
    timeslot = [-1] * (max_deadline + 1)
    order, total_profit = [], 0

    for job in jobs:
        for slot in range(job.deadline, 0, -1):
            if timeslot[slot] == -1:
                timeslot[slot] = job.job_id
                order.append(job.job_id)
                total_profit += job.profit
                break

    return order, total_profit

jobs = []
n = int(input("How many jobs? "))

for i in range(n):
    print(f"\nEnter details for job {i+1}:")
    job_id = input("Job ID: ")
    deadline = int(input("Deadline: "))
    profit = int(input("Profit: "))
    jobs.append(Job(job_id, deadline, profit))

order, total_profit = job_sequencing(jobs)

print("\n✅ Job Order:", order)
print("✅ Total Profit:", total_profit)
