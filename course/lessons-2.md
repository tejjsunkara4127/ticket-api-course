# Return a ticket as JSON
Your `/hello` API returned text. Real APIs return data. Now you will return a `Ticket` object.

## Step 1: Add a sample ticket API
Add this method to `TicketController`, below `hello()`:

```java
    @GetMapping("/tickets/sample")
    public Ticket sample() {
        Ticket ticket = new Ticket();
        ticket.setId(1);
        ticket.setCustomerName("Ravi");
        ticket.setIssue("Call dropped");
        ticket.setStatus("OPEN");
        return ticket;
    }
```

The return type is now `Ticket`, your own class.

## Step 2: Run and test
Restart `TicketsApplication` and open `http://localhost:8080/tickets/sample`:

```json
{"customerName":"Ravi","id":1,"issue":"Call dropped","priority":0,"status":"OPEN"}
```

You never wrote any JSON. Spring called each getter and built it for you. `getCustomerName()` became `"customerName"`. The order of the fields does not matter.

Notice `"priority":0`. We did not set it, and an empty `int` is 0, not null.

## Step 3: Do the same in Postman
1. Open Postman and click **+** for a new request.
2. Leave the type as **GET**.
3. Enter `http://localhost:8080/tickets/sample` and click **Send**.
4. Look at the answer at the bottom, and at the status **200 OK** beside it.

**200** means it worked. Every response has a status code, and you will meet others soon.

## Exercise
Change the sample ticket to have priority 2 and your own name. Before you press Send, say what the JSON will look like.

+++ Show the solution
```java
        ticket.setCustomerName("Your name");
        ticket.setPriority(2);
```
+++

!! The JSON is empty or a field is missing || The getters are missing in `Ticket`. Generate them again (lesson 8, step 2).
!! Postman says `ECONNREFUSED` or "Could not send request" || The app is not running. Start it and try again.

?? Who turned the Ticket object into JSON? || Spring did, by calling the getters.
?? What does status 200 mean? || The request was successful.

# Add and view tickets
A sample ticket is not enough. Now the user will send tickets, and the app will remember them.

## The idea: a list
A **List** holds many items in order. `List<Ticket>` means "a list that holds only tickets". `ArrayList` is the most common kind of list.

| Code | What it does |
|---|---|
| `tickets.add(ticket)` | Adds an item |
| `tickets.size()` | Tells how many items there are |
| `tickets.remove(ticket)` | Removes an item |

## Step 1: Write the APIs
Delete the `sample()` method and make `TicketController` look like this:

```java TicketController.java
package com.example.tickets;

import java.util.ArrayList;
import java.util.List;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class TicketController {

    private List<Ticket> tickets = new ArrayList<>();
    private int nextId = 1;

    @GetMapping("/hello")
    public String hello() {
        return "Hello from my first API";
    }

    @PostMapping("/tickets")
    public Ticket add(@RequestBody Ticket ticket) {
        ticket.setId(nextId);
        nextId++;
        ticket.setStatus("OPEN");
        tickets.add(ticket);
        return ticket;
    }

    @GetMapping("/tickets")
    public List<Ticket> getAll() {
        return tickets;
    }
}
```

## Step 2: Understand the new parts
- `tickets` and `nextId` are fields, so they keep their values between requests.
- `@PostMapping` answers **POST** requests. GET reads data. POST sends new data.
- `@RequestBody Ticket ticket` means "take the JSON that was sent and turn it into a Ticket object".
- The server chooses the id and the status, not the user. That avoids two tickets with the same id.
- `nextId++` adds 1, so the next ticket gets the next number.
- Both methods use the path `/tickets`. Spring picks one by the request type, GET or POST.

## Step 3: Test the POST
Restart the app. In Postman:
1. Change the type from GET to **POST**.
2. Enter `http://localhost:8080/tickets`.
3. Open the **Body** tab, choose **raw**, and choose **JSON** in the list on the right.
4. Paste this and click **Send**:

```json
{ "customerName": "Ravi", "issue": "Call dropped", "priority": 1 }
```

You get the saved ticket back, now with an id and a status:

```json
{"customerName":"Ravi","id":1,"issue":"Call dropped","priority":1,"status":"OPEN"}
```

Send another one:

```json
{ "customerName": "Sita", "issue": "No sound" }
```

Now send a **GET** to `http://localhost:8080/tickets`. You see both tickets inside `[ ]`. Square brackets mean a list.

## Exercise
1. Add a GET API at `/tickets/count` that returns how many tickets there are.
2. Then restart the app and call it again. What is the number, and why?

+++ Show the solution
```java
    @GetMapping("/tickets/count")
    public int count() {
        return tickets.size();
    }
```
After a restart it returns `0`. The list lives in the computer's memory, and memory is cleared when the app stops. You will fix this with a database in lesson 15.
+++

!! Status 415 Unsupported Media Type || Postman sent plain text. In Body → raw, change **Text** to **JSON**.
!! Status 400 Bad Request || The JSON is broken. Check for a missing comma, quote or bracket.
!! Status 405 Method Not Allowed || The path is right, but the type is wrong. Check GET or POST.
!! IntelliJ offers two choices for `List` || Choose `java.util.List`, not `java.awt.List`.

?? What is the difference between GET and POST? || GET reads data. POST sends new data to be created.
?? What does `@RequestBody` do? || It turns the JSON in the request into a Java object.
?? Why do the tickets disappear after a restart? || They are kept only in memory.

# Find one ticket
Now you will find a ticket by its id, using a loop and an `if` in real work.

## Step 1: Add the API
Add this to `TicketController`:

```java
    @GetMapping("/tickets/{id}")
    public Ticket getById(@PathVariable int id) {
        for (Ticket ticket : tickets) {
            if (ticket.getId() == id) {
                return ticket;
            }
        }
        return null;
    }
```

`PathVariable` will be red. Click it and press Alt+Enter to import it.

## Step 2: Understand it
- `{id}` in the path is a blank that the user fills in. In `/tickets/2`, the id is 2.
- `@PathVariable int id` takes that value from the path and gives it to the method.
- `for (Ticket ticket : tickets)` reads as "for each ticket in tickets". It is a simpler loop for lists.
- When the id matches, `return` sends that ticket and stops looking.
- If the loop ends with no match, we return `null`, meaning nothing was found.

## Step 3: Test it
Restart, add two tickets with POST again, then send:

| Request | Result |
|---|---|
| GET `/tickets/2` | Sita's ticket |
| GET `/tickets/99` | An empty answer, but status 200 |
| GET `/tickets/abc` | Status 400, because `abc` is not a number |

Look at the second one. The ticket does not exist, but the server says 200, "all good". That is misleading. You will fix it in lesson 14.

## Exercise
Add a GET API at `/tickets/status/{status}` that returns **all** tickets with that status. `/tickets/status/OPEN` should return every open ticket.

+++ Hint
Create a new empty list. Loop through all tickets, and when the status matches, add the ticket to the new list. Return the new list after the loop. Remember that text is compared with `.equals()`.
+++
+++ Show the solution
```java
    @GetMapping("/tickets/status/{status}")
    public List<Ticket> getByStatus(@PathVariable String status) {
        List<Ticket> result = new ArrayList<>();
        for (Ticket ticket : tickets) {
            if (ticket.getStatus().equals(status)) {
                result.add(ticket);
            }
        }
        return result;
    }
```
+++

!! It always returns only one ticket || Your `return` is inside the loop. Move it below the loop's closing `}`.
!! `/tickets/status/open` returns an empty list || `"open"` and `"OPEN"` are different texts. Use capitals, or compare with `.equalsIgnoreCase()`.

?? In `/tickets/7`, how does the 7 reach your method? || `{id}` in the path captures it, and `@PathVariable` passes it to the parameter.
?? Why does this exercise need a new list when `getById` did not? || Many tickets can have the same status, so we must collect all the matches.

# Split the code: controller and service
Your controller now does two jobs. It receives requests, and it holds the ticket logic. In real projects these are kept apart.

| Class | Its job | In the restaurant |
|---|---|---|
| Controller | Receives the request, returns the response | Waiter |
| Service | Does the thinking: rules and logic | Kitchen |

This makes each file smaller, and you can change the logic without touching the web part.

## Step 1: Create the service
Create a new class called `TicketService`:

```java TicketService.java
package com.example.tickets;

import java.util.ArrayList;
import java.util.List;

import org.springframework.stereotype.Service;

@Service
public class TicketService {

    private List<Ticket> tickets = new ArrayList<>();
    private int nextId = 1;

    public Ticket add(Ticket ticket) {
        ticket.setId(nextId);
        nextId++;
        ticket.setStatus("OPEN");
        tickets.add(ticket);
        return ticket;
    }

    public List<Ticket> getAll() {
        return tickets;
    }

    public Ticket getById(int id) {
        for (Ticket ticket : tickets) {
            if (ticket.getId() == id) {
                return ticket;
            }
        }
        return null;
    }

    public List<Ticket> getByStatus(String status) {
        List<Ticket> result = new ArrayList<>();
        for (Ticket ticket : tickets) {
            if (ticket.getStatus().equals(status)) {
                result.add(ticket);
            }
        }
        return result;
    }

    public int count() {
        return tickets.size();
    }
}
```

It is the same logic you already wrote, without any web annotations.

## Step 2: Make the controller simple
Replace `TicketController` with this:

```java TicketController.java
package com.example.tickets;

import java.util.List;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class TicketController {

    private final TicketService service;

    public TicketController(TicketService service) {
        this.service = service;
    }

    @PostMapping("/tickets")
    public Ticket add(@RequestBody Ticket ticket) {
        return service.add(ticket);
    }

    @GetMapping("/tickets")
    public List<Ticket> getAll() {
        return service.getAll();
    }

    @GetMapping("/tickets/{id}")
    public Ticket getById(@PathVariable int id) {
        return service.getById(id);
    }

    @GetMapping("/tickets/status/{status}")
    public List<Ticket> getByStatus(@PathVariable String status) {
        return service.getByStatus(status);
    }

    @GetMapping("/tickets/count")
    public int count() {
        return service.count();
    }
}
```

## Step 3: Understand the new parts
- `@Service` tells Spring "create one object of this class and keep it ready".
- `public TicketController(TicketService service)` is a **constructor**. It has the same name as the class and no return type. It runs once, when the object is created.
- Nobody wrote `new TicketService()`. Spring sees that the controller needs one and hands it over. This is called **dependency injection**.
- `final` means the field is set once and never replaced.

## Step 4: Test it
Restart and repeat your earlier requests. Everything should behave exactly as before. Improving the code without changing what it does is called **refactoring**.

## Exercise
Remove the line `@Service`, run the app, and read the error. Then put it back.

+++ Show what happens
The app refuses to start. The message says that the controller **required a bean of type `TicketService` that could not be found**. A **bean** is an object that Spring creates and manages. Without `@Service`, Spring does not know it should create one.
+++

!! `required a bean of type ... could not be found` || `@Service` is missing, or the class is in a different package.

?? What is the controller's job, and what is the service's job? || The controller handles the request and response. The service handles the logic.
?? What is dependency injection, in simple words? || A class says what it needs, and Spring provides it, instead of the class creating it with `new`.

# Close and delete tickets
You can create and read tickets. Now you will update and delete them. Together these four actions are called **CRUD**: Create, Read, Update, Delete.

| Action | Request type | Our API |
|---|---|---|
| Create | POST | `/tickets` |
| Read | GET | `/tickets` and `/tickets/{id}` |
| Update | PUT | `/tickets/{id}/close` |
| Delete | DELETE | `/tickets/{id}` |

## Step 1: Add the logic to the service
Add these to `TicketService`, before the last `}`:

```java
    public Ticket close(int id) {
        Ticket ticket = getById(id);
        ticket.setStatus("CLOSED");
        return ticket;
    }

    public void delete(int id) {
        Ticket ticket = getById(id);
        tickets.remove(ticket);
    }
```

Both reuse `getById`, so the search code is written only once.

## Step 2: Add the APIs to the controller
```java
    @PutMapping("/tickets/{id}/close")
    public Ticket close(@PathVariable int id) {
        return service.close(id);
    }

    @DeleteMapping("/tickets/{id}")
    public void delete(@PathVariable int id) {
        service.delete(id);
    }
```

Use Alt+Enter to import `PutMapping` and `DeleteMapping`.

## Step 3: Test it
Restart and add two tickets. Then in Postman:
1. Send **PUT** to `http://localhost:8080/tickets/1/close`. No body is needed. The status becomes `CLOSED`.
2. Send **DELETE** to `http://localhost:8080/tickets/2`. The answer is empty, with status 200.
3. Send **GET** to `http://localhost:8080/tickets`. Only ticket 1 is left.

## Exercise
1. Without looking at the code above, add a PUT API `/tickets/{id}/reopen` that sets the status back to `OPEN`. You need one method in each class.
2. Then try to close ticket 99, which does not exist. What status do you get? Look in the IntelliJ window for the reason.

+++ Show the solution
In `TicketService`:
```java
    public Ticket reopen(int id) {
        Ticket ticket = getById(id);
        ticket.setStatus("OPEN");
        return ticket;
    }
```
In `TicketController`:
```java
    @PutMapping("/tickets/{id}/reopen")
    public Ticket reopen(@PathVariable int id) {
        return service.reopen(id);
    }
```
Closing ticket 99 gives **500 Internal Server Error**. The log shows a `NullPointerException`. `getById` returned `null`, and then we called `.setStatus()` on nothing. The next lesson fixes this.
+++

?? What does CRUD stand for? || Create, Read, Update, Delete.
?? Why can GET `/tickets/1` and DELETE `/tickets/1` use the same path? || Spring looks at the request type as well as the path.

# Handle errors properly
Right now a missing ticket gives an empty 200 or a confusing 500. A good API tells the caller clearly what went wrong.

| Code | Meaning | Whose problem |
|---|---|---|
| 200 | OK | Nobody's |
| 400 | Bad request: the data sent is wrong | The caller's |
| 404 | Not found | The caller asked for something that does not exist |
| 500 | Internal server error | Ours: the code crashed |

## The idea: exceptions
An **exception** is Java's way of saying "I cannot continue". When code **throws** one, the method stops immediately, and so does whoever called it, unless someone handles it. Here, Spring handles it and turns it into an error response.

## Step 1: Create your own exception
Create a class called `TicketNotFoundException`:

```java TicketNotFoundException.java
package com.example.tickets;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

@ResponseStatus(HttpStatus.NOT_FOUND)
public class TicketNotFoundException extends RuntimeException {

    public TicketNotFoundException(int id) {
        super("Ticket not found: " + id);
    }
}
```

- `extends RuntimeException` means "this is a kind of RuntimeException". Our class gets everything that one can do. This is called **inheritance**.
- `super(...)` passes the message to the parent class.
- `@ResponseStatus(HttpStatus.NOT_FOUND)` tells Spring to answer with 404.

## Step 2: Throw it
In `getById` in `TicketService`, replace `return null;` with:

```java
        throw new TicketNotFoundException(id);
```

Because `close`, `reopen` and `delete` all use `getById`, this one change fixes all of them.

## Step 3: Show the message
Spring hides error messages by default. For learning, turn them on by adding this line to `application.properties`:

```text
spring.web.error.include-message=always
```

## Step 4: Test it
Restart and send GET `/tickets/99`. The status is now **404**, and the answer explains why:

```json
{
  "timestamp": "2026-12-29T07:35:38.071Z",
  "status": 404,
  "error": "Not Found",
  "message": "Ticket not found: 99",
  "path": "/tickets/99"
}
```

## Exercise
A ticket without an issue makes no sense. If `issue` is missing or blank, answer with **400** and the message `Issue is required`.

+++ Hint
Create `InvalidTicketException` like the one above, with `HttpStatus.BAD_REQUEST` and a `String message` parameter. Check the issue at the top of `add` in the service. `text.isBlank()` is true when a text is empty or only spaces. Check for `null` first.
+++
+++ Show the solution
```java InvalidTicketException.java
package com.example.tickets;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

@ResponseStatus(HttpStatus.BAD_REQUEST)
public class InvalidTicketException extends RuntimeException {

    public InvalidTicketException(String message) {
        super(message);
    }
}
```
At the top of `add` in `TicketService`:
```java
        if (ticket.getIssue() == null || ticket.getIssue().isBlank()) {
            throw new InvalidTicketException("Issue is required");
        }
```
Why `null` first? With `||`, Java stops as soon as the first part is true. So `isBlank()` is never called on `null`. The next lesson uses this class, so add it now.
+++

!! The message is empty in the response || Check the spelling of the line in `application.properties`, and restart.
!! `missing return statement` in `getById` || The `throw` line must come after the loop's closing `}`, where `return null;` was.

?? What is the difference between 404 and 500? || 404: the thing asked for does not exist. 500: our code crashed.
?? What happens to the rest of a method after `throw`? || It does not run. The method stops there.

# Save tickets in a database
Tickets still disappear on every restart. A **database** keeps data in files on the disk, in tables with rows and columns.

You will use **H2**, a small database that runs inside your app, so there is nothing to install. The same Java code later works with MySQL or PostgreSQL by changing the settings and the driver.

A new layer joins the team:

| Class | Its job | In the restaurant |
|---|---|---|
| Controller | Request and response | Waiter |
| Service | Logic | Kitchen |
| Repository | Talks to the database | Store room keeper |

## Step 1: Add the dependencies
Stop the app. Open `pom.xml`, find the line `<dependencies>`, and paste this just below it:

```xml
		<dependency>
			<groupId>org.springframework.boot</groupId>
			<artifactId>spring-boot-starter-data-jpa</artifactId>
		</dependency>
		<dependency>
			<groupId>org.springframework.boot</groupId>
			<artifactId>spring-boot-h2console</artifactId>
		</dependency>
		<dependency>
			<groupId>com.h2database</groupId>
			<artifactId>h2</artifactId>
			<scope>runtime</scope>
		</dependency>
```

A small Maven icon appears at the top right of the editor. Click it to download them, and wait for it to finish.

**JPA** is the Java standard for saving objects in tables. It writes the SQL for you.

## Step 2: Add the settings
Make `application.properties` look like this:

```text application.properties
spring.application.name=tickets
spring.web.error.include-message=always

spring.datasource.url=jdbc:h2:file:./data/tickets
spring.datasource.username=sa
spring.datasource.password=
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.h2.console.enabled=true
```

- `datasource.url` says where the database is: a file in a `data` folder inside your project.
- `ddl-auto=update` creates or updates the table to match your class. It is good for learning. Real projects manage table changes more carefully.
- `show-sql=true` prints the SQL, so you can see what JPA does.

## Step 3: Turn Ticket into a table
At the top of `Ticket`, add the imports and annotations. The fields, getters and setters stay the same.

```java
package com.example.tickets;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

@Entity
public class Ticket {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private int id;
```

- `@Entity` means "store objects of this class in a table". Each field becomes a column, and each ticket becomes a row.
- `@Id` marks the column that identifies each row.
- `@GeneratedValue` lets the database choose the next id.

## Step 4: Create the repository
This time choose **Interface** instead of Class when you create it, and name it `TicketRepository`:

```java TicketRepository.java
package com.example.tickets;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

public interface TicketRepository extends JpaRepository<Ticket, Integer> {

    List<Ticket> findByStatus(String status);
}
```

- An **interface** is a list of what can be done, without the code that does it. Spring writes that code for you when the app starts.
- `JpaRepository<Ticket, Integer>` means "for Ticket objects, whose id is a whole number". You get `save`, `findAll`, `findById`, `delete` and `count` for free.
- `findByStatus` works because of its name. Spring reads "find by status" and builds the query.

## Step 5: Use it in the service
Replace `TicketService` with this. The list, `nextId` and the loops are gone:

```java TicketService.java
package com.example.tickets;

import java.util.List;

import org.springframework.stereotype.Service;

@Service
public class TicketService {

    private final TicketRepository repository;

    public TicketService(TicketRepository repository) {
        this.repository = repository;
    }

    public Ticket add(Ticket ticket) {
        if (ticket.getIssue() == null || ticket.getIssue().isBlank()) {
            throw new InvalidTicketException("Issue is required");
        }
        ticket.setId(0);
        ticket.setStatus("OPEN");
        return repository.save(ticket);
    }

    public List<Ticket> getAll() {
        return repository.findAll();
    }

    public Ticket getById(int id) {
        return repository.findById(id)
                .orElseThrow(() -> new TicketNotFoundException(id));
    }

    public List<Ticket> getByStatus(String status) {
        return repository.findByStatus(status);
    }

    public long count() {
        return repository.count();
    }

    public Ticket close(int id) {
        Ticket ticket = getById(id);
        ticket.setStatus("CLOSED");
        return repository.save(ticket);
    }

    public Ticket reopen(int id) {
        Ticket ticket = getById(id);
        ticket.setStatus("OPEN");
        return repository.save(ticket);
    }

    public void delete(int id) {
        Ticket ticket = getById(id);
        repository.delete(ticket);
    }
}
```

- `setId(0)` means "this is a new ticket", so the database gives it an id, even if the caller sent one.
- `findById` may find nothing. `.orElseThrow(...)` means "give me the ticket, or throw this exception".
- `() -> new TicketNotFoundException(id)` is a **lambda**: a tiny method without a name, which runs only if it is needed.

In `TicketController`, make one change. The repository counts with `long`, a bigger whole number than `int`:

```java
    public long count() {
```

Nothing else in the controller changes. That is the benefit of splitting the layers.

## Step 6: Test it
1. Restart the app and add two tickets.
2. Look at the IntelliJ window. You can see SQL lines starting with `insert into ticket`.
3. **Restart the app** and send GET `/tickets`. The tickets are still there.

## Step 7: Look inside the database
1. While the app is running, open `http://localhost:8080/h2-console`.
2. Set **JDBC URL** to `jdbc:h2:file:./data/tickets`, **User Name** to `sa`, and leave the password empty.
3. Click **Connect**, type this and click **Run**:

```sql
SELECT * FROM TICKET;
```

These rows are your tickets.

## Exercise
Send a POST in Postman, then run the SELECT again and find the new row. Next, close that ticket with PUT and run it once more. Which column changed?

+++ Show the answer
The `STATUS` column changed from `OPEN` to `CLOSED`. In the IntelliJ window you can also see the `update ticket` SQL that did it.
+++

!! Red code after editing `pom.xml` || Maven has not loaded the new dependencies. Right-click `pom.xml` and choose **Maven → Sync Project** (or **Reload project**).
!! `Database may be already in use` || Two copies of the app are running. Stop both and start one.
!! A message that `Ticket` has no identifier || You imported the wrong `Id`. It must be `jakarta.persistence.Id`.
!! The H2 console says the database was not found || The JDBC URL must match `application.properties` exactly.

?? What does `@Entity` do? || It tells JPA to store objects of the class as rows in a table.
?? Who wrote the code for `findAll()`? || Spring Data. We only wrote an interface.
?? Why did the controller hardly change? || It only talks to the service, so it does not know how tickets are stored.

# Watch a request travel through the code
This is the most important lesson. You will pause the app and follow one request through every layer.

## Step 1: Set breakpoints
A **breakpoint** pauses the app at a line. Click in the narrow space beside the line numbers, and a red dot appears. Set two:
1. In `TicketController`: the line `return service.add(ticket);`
2. In `TicketService`: the line `return repository.save(ticket);`

## Step 2: Run in debug mode
Stop the app. Click the **bug icon** instead of the green triangle.

## Step 3: Send a request and follow it
In Postman, POST a new ticket. Postman keeps waiting, because your app is paused. In IntelliJ:
1. You are stopped in the **controller**. Look at the `ticket` variable below. The JSON is already a Java object, and its id is 0.
2. Press **F9** (Resume) to go to the next breakpoint.
3. You are stopped in the **service**. The status is now `OPEN`, but the id is still 0.
4. Press **F8** (Step Over) to run this one line. The `insert` SQL appears in the console, because the **repository** has saved the ticket.
5. Press **F9** again. Postman receives the response, now with a real id.

On a Mac, the buttons in the debug window do the same as these keys.

## The full journey
1. Postman sends `POST /tickets` with JSON.
2. Tomcat receives it on port 8080 and gives it to Spring.
3. Spring finds the matching `@PostMapping` and turns the JSON into a `Ticket`.
4. The controller calls the service.
5. The service checks the issue, sets the status and calls the repository.
6. The repository runs the SQL, and the database saves the row and creates the id.
7. The ticket travels back: repository, service, controller.
8. Spring turns it into JSON and sends it with status 200.

## Exercise
Use breakpoints to follow GET `/tickets/99`. Where does it stop being normal, and does the controller ever get an answer back?

+++ Show the answer
The change happens in `getById` in the service, where `orElseThrow` throws `TicketNotFoundException`. The controller's `return` never completes. The exception passes through it, and Spring turns it into a 404 response.
+++

!! The app does not pause || You started it with the green triangle. Stop it and use the bug icon.
!! Postman seems frozen || The app is still paused at a breakpoint. Press F9.

?? Explain the full journey of a POST request without looking. || Compare with the eight steps above. If you can say most of them, you understand how a backend works.

# Final challenge
Build a complete feature on your own: **assign a ticket to an agent**.

## What to build
1. Each ticket has an `agentName`.
2. PUT `/tickets/{id}/assign/{agentName}` saves the agent's name on the ticket.
3. GET `/tickets/agent/{agentName}` returns all tickets for that agent.
4. A ticket that is `CLOSED` cannot be assigned. Answer with 400 and the message `Closed tickets cannot be assigned`.

## Work in this order
1. **Entity:** add the field, getter and setter.
2. **Repository:** add a find method, using the naming trick.
3. **Service:** add two methods, and put the rule about closed tickets here.
4. **Controller:** add two APIs.
5. **Postman:** test a normal case, a missing ticket and a closed ticket.

Try it for at least 30 minutes before you open the solution.

+++ Show the solution
`Ticket`:
```java
    private String agentName;

    public String getAgentName() {
        return agentName;
    }

    public void setAgentName(String agentName) {
        this.agentName = agentName;
    }
```
`TicketRepository`:
```java
    List<Ticket> findByAgentName(String agentName);
```
`TicketService`:
```java
    public Ticket assign(int id, String agentName) {
        Ticket ticket = getById(id);
        if (ticket.getStatus().equals("CLOSED")) {
            throw new InvalidTicketException("Closed tickets cannot be assigned");
        }
        ticket.setAgentName(agentName);
        return repository.save(ticket);
    }

    public List<Ticket> getByAgent(String agentName) {
        return repository.findByAgentName(agentName);
    }
```
`TicketController`:
```java
    @PutMapping("/tickets/{id}/assign/{agentName}")
    public Ticket assign(@PathVariable int id, @PathVariable String agentName) {
        return service.assign(id, agentName);
    }

    @GetMapping("/tickets/agent/{agentName}")
    public List<Ticket> getByAgent(@PathVariable String agentName) {
        return service.getByAgent(agentName);
    }
```
+++

## Can you explain these?
Record yourself answering, or explain them to a friend who works in Java.

?? What happens from the moment you click Send in Postman until the answer appears? || The eight steps in lesson 16.
?? Why do we have a controller, a service and a repository? || Each has one job: web, logic and storage. You can change one without breaking the others.
?? What are GET, POST, PUT and DELETE for? || Read, create, update and delete.
?? What is an annotation? Name four you used. || A label that gives Spring or JPA an instruction. For example `@RestController`, `@GetMapping`, `@Service` and `@Entity`.
?? What is the difference between a class, an object and an interface? || A class is the blank form, an object is a filled-in form, and an interface is a list of what can be done without the code.

## What to learn next
Take these one at a time, in the same project:
1. **Git and GitHub:** save versions of your code and share it.
2. **MySQL:** replace H2 with a separate database.
3. **Unit tests:** write code that checks your service, using JUnit.
4. **A second service:** build a small agent service and have the ticket service call it. This is the first step into **microservices**: many small apps that work together.
