# Ticket API course

A beginner course in Java and Spring Boot. In 17 lessons you build a support ticket API, from installing Java to saving tickets in a database.

## What is here

| Folder | What it holds |
|---|---|
| `course/` | The course page. Download the repo and open `course/index.html` in a browser |
| `finished-app/` | The complete app, including the final challenge. Use it to check your work |

## Run the finished app

You need JDK 21 or newer.

Windows:

```
cd finished-app
mvnw.cmd spring-boot:run
```

Mac or Linux:

```
cd finished-app
./mvnw spring-boot:run
```

Then open http://localhost:8080/tickets. An empty list, `[]`, means it is working.

## APIs

| Type | Path | What it does |
|---|---|---|
| POST | `/tickets` | Create a ticket |
| GET | `/tickets` | List all tickets |
| GET | `/tickets/{id}` | Find one ticket |
| GET | `/tickets/status/{status}` | List tickets by status |
| GET | `/tickets/agent/{agentName}` | List tickets by agent |
| GET | `/tickets/count` | Count tickets |
| PUT | `/tickets/{id}/close` | Close a ticket |
| PUT | `/tickets/{id}/reopen` | Reopen a ticket |
| PUT | `/tickets/{id}/assign/{agentName}` | Assign a ticket to an agent |
| DELETE | `/tickets/{id}` | Delete a ticket |

## Change the course

Edit `course/lessons-1.md` or `course/lessons-2.md`, then run `python course/build.py` from the main folder to rebuild `course/index.html`.
