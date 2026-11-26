# Advent of Code - Day 7: The Sum of Its Parts

from collections import Set


def moveTask(t, source: Set, dest: Set):
    source.remove(t)
    dest.add(t)

# load data from puzzle input file

with open("data/day07.txt", "r") as data_file:
    data = data_file.read().splitlines()

def backlog_from_data(backlog):
    for line in data:
        t = line.split()[7] # id of *requiring* task
        r = line.split()[1] # id of required task
        # add r to list of tasks required by t
        if t in requires:
            requires[t] += [r]
        else:
            requires[t] = [r]
        # add any task showing up in input to the set of all tasks
        backlog.add(t)
        backlog.add(r)

def isAvailable(t):
    if t not in requires:
        return True
    if t in completed:
        return True
    for req in requires[t]:
        if not req in completed:
            return False
    return True


def day07step1():
    solution = ''
    while backlog:
        # move available tasks from backlog set to available set
        for t in (t for t in backlog.copy() if isAvailable(t)):
            moveTask(t, backlog, available)

        # select first available task in sorted order
        if (available):
            selected = min(available)
            # "perform" the task
            solution += selected
            moveTask(selected, available, completed)

    return solution

class Task:
    def __init__(self, id, duration, dependencies):
        self.id = id
        self.duration = duration
        self.remainingTime = duration
        self.dependencies = dependencies

    def move(self, source, dest):
        assert self in source
        source.remove(self)
        dest.add(self)

    def isConstrained(self):
        global completed, requires
        if self in completed or self not in requires:
            return False
        for req in requires[t]:
            if not req in completed:
                return True
        return False


class Worker:
    def __init__(self):
        self.reset()

    def reset(self):
        self.isIdle = True
        self.assignedTask = None
        self.remainingTime  = 0

    def assignTask(self, task, taskDuration):
        if task and taskDuration:
            self.assignedTask = task
            self.remainingTime  = taskDuration
            self.isIdle = False
            moveTask(task, available, wip)

    def work(self, elapsed):
        global solution
        assert(self.remainingTime >= elapsed)
        if self.remainingTime > 0:
            self.remainingTime -= elapsed
        if self.remainingTime == 0:
            # print("worker",i,"completed task",w.assignedTask)
            moveTask(self.assignedTask, wip, completed)
            solution += self.assignedTask
            self.reset()


solution = ''
def day07step2(numWorkers, baseDuration):

    def first_available_task():
        return min(available) if available else None

    def task_duration(char):
        return baseDuration + ord(char) - ord('A') + 1

    secs = 0
    workers  = {Worker() for _ in range(numWorkers)}

    while backlog or available or wip:

        # get shortest completion time so that iteration can fast-forward
        activeWorkers = {w for w in workers if not w.isIdle}
        if activeWorkers:
            timeIncrement = min(activeWorkers, key = lambda _ : _.remainingTime).remainingTime
        else:
            timeIncrement = 1

        # progress with workers fast-forwarding to next completion
        for w in activeWorkers:
            w.work(timeIncrement)

        # move available tasks from backlog set to available set
        for t in (t for t in backlog.copy() if isAvailable(t)):
            moveTask(t, backlog, available)

        # assign available tasks to idle workers
        for w in (w for w in workers if w.isIdle):
            t = first_available_task()
            if t:
                w.assignTask(t, task_duration(t))
            else:
                # as soon as there are no available tasks, exit the task assignment loop
                break

        print(secs, end='')
        for w in workers:
            print("  ", w.assignedTask if w.assignedTask else '.', end='')
        print("  ", solution)

        secs += timeIncrement

    return solution, secs-1

# Part 1

backlog   = set()  # all tasks to be performed
available = set()  # only tasks ready for execution, subset of backlog
completed = set()  # tasks already performed
requires  = {}

backlog_from_data(backlog)

print("Day 07 Part 1:")
part1sol = day07step1()
print(part1sol)
# part 1 could be solved also with day07step2(1, 0)

# Part 2
wip = set()  # work in progress tasks (for Part 2)
backlog_from_data(backlog)
available.clear()
completed.clear()

print("Day 07 Part 2:")
part2sol = day07step2(5, 60)
print(part2sol[1])