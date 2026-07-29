# Task Tracker CLI

A simple command-line application to track and manage your tasks. Built as part of the [Task Tracker project](https://roadmap.sh/projects/task-tracker) on roadmap.sh.

Tasks are stored in a local `tasks.json` file so they persist between runs.

## Requirements

- Python 3

## Usage

```bash
python task_cli.py <command> [arguments]
```

### Adding a task

```bash
python task_cli.py add "Buy groceries"
```

### Updating a task

```bash
python task_cli.py update 1 "Buy groceries and cook dinner"
```

### Deleting a task

```bash
python task_cli.py delete 1
```

### Marking a task as in progress or done

```bash
python task_cli.py mark-in-progress 1
python task_cli.py mark-done 1
```

### Listing tasks

```bash
python task_cli.py list
python task_cli.py list done
python task_cli.py list todo
python task_cli.py list in-progress
```

## Task Properties

Each task stored in `tasks.json` has the following properties:

- `id` — unique identifier
- `description` — short description of the task
- `status` — `todo`, `in-progress`, or `done`
- `createdAt` — timestamp of creation
- `updatedAt` — timestamp of last update

## Project Source

This project is based on the [Task Tracker challenge](https://roadmap.sh/projects/task-tracker) from roadmap.sh.
