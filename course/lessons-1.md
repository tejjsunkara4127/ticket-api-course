# What you will build
You will build one small application: a **Support Ticket API**. A customer calls with a problem, a ticket is created, and an agent can view it, close it or delete it. By the end it runs on your laptop and saves tickets in a real database.

You learn Java while building it. No Java knowledge is assumed.

## Five words you need first
- **Application (app):** a program that is running and doing a job.
- **Server:** an app that waits for requests and sends back answers. Your laptop will act as the server.
- **API:** the list of requests a server accepts. For example, "give me ticket 5" or "create a ticket".
- **Request and response:** the question sent to the server, and the answer it sends back.
- **JSON:** the text format used to send data between programs. It looks like this:

```json
{
  "customerName": "Ravi",
  "issue": "Call dropped"
}
```

Think of a restaurant. You (the client) give an order to the waiter (the API). The kitchen (the code) prepares it, using things from the store room (the database). You never enter the kitchen. You only need to know how to order.

## What Java and Spring Boot do
**Java** is the language you write the instructions in. **Spring Boot** is a ready-made toolkit for Java. It handles the hard parts, such as listening for requests and converting data to JSON, so you write only the ticket logic.

## How to work through each lesson
1. Read the idea.
2. Do the steps in order. Type the code yourself in the first lessons, because typing helps you remember it.
3. Run it and compare with the expected result.
4. Do the exercise before opening the solution.
5. Answer the check questions out loud, then open the answers.

## Using AI the right way
Use AI to explain things, not to skip them. Good things to ask:
- "Explain this line to a complete beginner: ..."
- "I got this error. What does it mean, and where should I look? ..."
- "Ask me three questions to check that I understand Java methods."

If AI writes code for you, do not move on until you can say what each line does.

?? What is an API, in one sentence? || The list of requests a server accepts, and the answers it gives back.
?? In the restaurant example, what is the database? || The store room, where things are kept. The kitchen goes there. The customer never does.

# Install the tools
You need three free tools. Install them in this order.

## Step 1: Java (the JDK)
The **JDK** (Java Development Kit) lets your computer understand and run Java code.
1. Open [adoptium.net](https://adoptium.net/temurin/releases/?version=21).
2. Choose version **21**, your operating system, and the **JDK** package. On Windows, pick the `.msi` file.
3. Run the installer and keep the default options.
4. Open a new Command Prompt (press the Windows key, type `cmd`, press Enter) and run:

```text
java -version
```

You should see a line that contains `21`.

## Step 2: IntelliJ IDEA
**IntelliJ IDEA** is the editor where you write and run code. An editor like this is called an **IDE**.
1. Open [jetbrains.com/idea/download](https://www.jetbrains.com/idea/download/).
2. Download and install it with the default options. The free features are enough for this course.

## Step 3: Postman
A browser can easily ask for data, but it is awkward for sending data. **Postman** can send every kind of request.
1. Open [postman.com/downloads](https://www.postman.com/downloads/) and install it.
2. Open it. You can sign in, or continue without an account if it offers that.

!! `java` is not recognized as a command || Close the Command Prompt and open a new one. If it still fails, run the JDK installer again and make sure "Add to PATH" is selected.
!! It shows another version, such as 17 or 24 || You have more than one Java installed. That is fine. You will choose 21 inside IntelliJ in the next lesson.

?? What is the JDK for? || It turns your Java code into something the computer can run, and then runs it.
?? Why do we need Postman if we have a browser? || The browser's address bar only sends GET requests. We also need to send POST, PUT and DELETE requests, with data.

# Create and run the project
You will not start from an empty folder. Spring has a website that creates a ready-to-run starter project.

## Step 1: Generate the project
1. Open [start.spring.io](https://start.spring.io).
2. Fill it in like this:

| Field | Choose |
|---|---|
| Project | Maven |
| Language | Java |
| Spring Boot | Keep the version already selected |
| Group | `com.example` |
| Artifact | `tickets` |
| Package name | `com.example.tickets` |
| Packaging | Jar |
| Java | 21 |

3. Click **Add Dependencies**, search for **Spring Web** and select it.
4. Click **Generate**. A file called `tickets.zip` downloads.
5. Right-click the zip, choose **Extract All**, and extract it to a simple place such as `C:\projects`.

A **dependency** is code written by someone else that your project uses. Spring Web is what lets your app receive requests.

## Step 2: Open it in IntelliJ
1. Choose **Open** and select the `tickets` folder that contains the file `pom.xml`.
2. If it asks, click **Trust Project**.
3. Wait for the progress bar at the bottom to finish. The first time takes a few minutes, because it downloads the dependencies.
4. Go to **File → Project Structure → Project** and set **SDK** to 21. If 21 is not listed, choose **Download JDK** there.

## Step 3: Know the important files
| File | What it is |
|---|---|
| `pom.xml` | The project's shopping list: Java version and dependencies |
| `src/main/java` | Your Java code goes here |
| `TicketsApplication.java` | The starting point of the app |
| `application.properties` | Settings for the app |
| `src/test/java` | Code that tests your code. Leave it for now |

**Maven** is the tool that reads `pom.xml` and downloads what is on the list.

## Step 4: Understand the starting file
Open `src/main/java/com.example.tickets/TicketsApplication.java`:

```java TicketsApplication.java
package com.example.tickets;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class TicketsApplication {

	public static void main(String[] args) {
		SpringApplication.run(TicketsApplication.class, args);
	}

}
```

- `package` is the folder this file belongs to.
- `import` brings in code from somewhere else so we can use it here.
- `@SpringBootApplication` is an **annotation**: a label that starts with `@`. This one tells Spring "this is a Spring Boot app, set it up for me".
- `public class TicketsApplication` is a class. In Java, all code lives inside classes. The file name must match the class name.
- `main` is the method Java runs first. Every Java program starts at `main`.
- `SpringApplication.run(...)` starts the server.
- Every `{` has a matching `}`. They mark where something begins and ends.

## Step 5: Run it
Click the green triangle next to `main` and choose **Run**. In the window at the bottom, look for these two messages:

```text
Tomcat started on port 8080 (http) with context path '/'
Started TicketsApplication in 3.2 seconds
```

**Tomcat** is the web server inside Spring Boot. **Port 8080** is the door number where your app listens. Your timing will be different.

Now open `http://localhost:8080` in the browser. `localhost` means "this computer". You will see an error page with **404**. That is correct. The server is running, but you have not written any API yet.

To stop the app, click the red square.

## Exercise
Open `application.properties` and add this line. Restart the app and find which port it uses now.

```text
server.port=9090
```

Then remove the line, because the rest of the course uses 8080.

+++ Show the answer
The log now says `Tomcat started on port 9090`, and the address becomes `http://localhost:9090`. You changed how the app behaves without touching any Java code.
+++

!! Port 8080 was already in use || Another copy of your app is still running. Click the red square to stop it, then run again.
!! There is no green triangle || IntelliJ is still loading, or you opened the wrong folder. Open the folder that directly contains `pom.xml`.
!! Code is red everywhere || Check the SDK in Project Structure. Then right-click `pom.xml` and choose **Maven → Sync Project** (called **Reload project** in some versions).

?? Which method does Java run first? || `main`.
?? What does `localhost:8080` mean? || This computer (`localhost`), door number 8080.
?? What is `pom.xml` for? || It lists the project's settings and dependencies. Maven reads it and downloads them.

# Your first API
Now you will make the server answer a request.

## Step 1: Create the class
1. In the left panel, right-click the package `com.example.tickets`.
2. Choose **New → Java Class**.
3. Type `TicketController` and press Enter.
4. Replace everything in the file with this:

```java TicketController.java
package com.example.tickets;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class TicketController {

    @GetMapping("/hello")
    public String hello() {
        return "Hello from my first API";
    }
}
```

## Step 2: Understand each line
- `@RestController` tells Spring "this class answers web requests".
- `@GetMapping("/hello")` means "when a GET request comes for `/hello`, run the method below". **GET** is the type of request used to read something.
- `public` means other code, such as Spring, is allowed to use this method.
- `String` is the type of the answer. A String is text.
- `hello()` is the method's name. A **method** is a named block of code that does one job.
- `return` sends the answer back. The text goes inside double quotes, and the line ends with a semicolon `;`.

## Step 3: Run and test
1. Stop the app if it is running, then run it again. **Java changes appear only after a restart.**
2. Open `http://localhost:8080/hello` in the browser.

```text
Hello from my first API
```

## What just happened
1. The browser sent a GET request to your computer, port 8080, path `/hello`.
2. Spring looked for a method labelled with `/hello` and found yours.
3. Spring ran the method.
4. The returned text went back to the browser as the response.

This same pattern is used in every API you will build.

## Exercise
Add a second API at `/city` that returns the name of your city. Do not remove `/hello`.

+++ Hint
Copy the three parts: the `@GetMapping` line, the method and its `return`. Change the path, the method name and the text. The new method must stay inside the last `}` of the class.
+++
+++ Show the solution
```java
    @GetMapping("/city")
    public String city() {
        return "Hyderabad";
    }
```
+++

!! The browser still shows 404 || Restart the app. Then check the spelling of the path, and check that `TicketController` is in the same package as `TicketsApplication`.
!! A word is red in the editor || The import is missing. Click the word and press Alt+Enter (Option+Enter on a Mac), then choose **Import class**.
!! `';' expected` || You missed a semicolon. Look at the line in the message, and at the line above it.

?? What does `@GetMapping("/hello")` do? || It connects GET requests for `/hello` to the method below it.
?? Why must you restart after changing the code? || The running app uses the code from when it started. Restarting builds and loads the new code.

# Java basics: variables
Before building real ticket APIs, you need a few Java basics. You will practise them in the same project, in a separate file that does not need the server.

## Step 1: Create a practice file
Create a new Java class called `Practice` in the same package:

```java Practice.java
package com.example.tickets;

public class Practice {

    public static void main(String[] args) {
        int ticketId = 101;
        String customerName = "Ravi";
        String issue = "Call dropped";
        boolean open = true;
        double waitMinutes = 4.5;

        System.out.println("Ticket " + ticketId + " from " + customerName);
        System.out.println("Issue: " + issue);
        System.out.println("Open? " + open);
        System.out.println("Waited " + waitMinutes + " minutes");
    }
}
```

Click the green triangle next to `main` in **this** file and run it:

```text
Ticket 101 from Ravi
Issue: Call dropped
Open? true
Waited 4.5 minutes
```

## Step 2: Understand it
A **variable** is a named box that holds a value. To create one, write the type, the name, `=` and the value.

| Type | Holds | Example |
|---|---|---|
| `int` | Whole numbers | `101` |
| `double` | Numbers with a decimal point | `4.5` |
| `boolean` | Only `true` or `false` | `true` |
| `String` | Text, in double quotes | `"Ravi"` |

- `System.out.println(...)` prints a line in the window at the bottom.
- `+` between texts joins them together.
- Names start with a small letter, and each new word starts with a capital: `customerName`.

## Step 3: Change a value
You write the type only once, when you create the variable. After that you use just the name:

```java
        ticketId = 102;
        System.out.println(ticketId);
```

## Exercise
Create variables for an agent's name and the number of calls taken today. Print a sentence like `Meena took 12 calls today`.

+++ Show the solution
```java
        String agentName = "Meena";
        int callsToday = 12;
        System.out.println(agentName + " took " + callsToday + " calls today");
```
+++

!! `incompatible types: String cannot be converted to int` || You put text in a number box, such as `int id = "101"`. Remove the quotes, or change the type to `String`.
!! The server started instead of printing || You ran `TicketsApplication`. Use the green triangle inside `Practice`.

?? Which type would you use for a phone number, and why? || `String`. You never do maths with it, and an `int` would lose a leading zero.
?? What is the difference between `101` and `"101"`? || The first is a number. The second is text that happens to contain digits.

# Java basics: decisions and loops
Programs become useful when they can decide and repeat.

## Step 1: Decisions with if
Add this inside `main` in `Practice`, after your other lines:

```java
        int priority = 1;

        if (priority == 1) {
            System.out.println("Urgent");
        } else if (priority == 2) {
            System.out.println("Normal");
        } else {
            System.out.println("Low");
        }
```

Read it like English: if priority is 1, print Urgent. Otherwise, if it is 2, print Normal. Otherwise, print Low. Run it, then change `1` to `2` and `3` and run it again.

| Symbol | Meaning |
|---|---|
| `==` | is equal to |
| `!=` | is not equal to |
| `>` and `<` | greater than, less than |
| `&&` | and |
| `\|\|` | or |

One `=` **puts** a value in a variable. Two `==` **compare** two values.

For text, use `.equals()` and not `==`:

```java
        String status = "OPEN";
        if (status.equals("OPEN")) {
            System.out.println("Ticket is open");
        }
```

## Step 2: Repeating with for
```java
        for (int i = 1; i <= 5; i++) {
            System.out.println("Ticket number " + i);
        }
```

The brackets have three parts:
1. `int i = 1` is where to start.
2. `i <= 5` means keep going while this is true.
3. `i++` adds 1 after each round.

```text
Ticket number 1
Ticket number 2
Ticket number 3
Ticket number 4
Ticket number 5
```

## Exercise
Print only the even ticket numbers from 1 to 10. You need a loop with an `if` inside it.

+++ Hint
`i % 2` gives the remainder after dividing by 2. For even numbers the remainder is 0.
+++
+++ Show the solution
```java
        for (int i = 1; i <= 10; i++) {
            if (i % 2 == 0) {
                System.out.println("Ticket " + i);
            }
        }
```
It prints tickets 2, 4, 6, 8 and 10.
+++

!! The program never stops || The loop condition is always true. Click the red square, then check that you have `i++` and the right comparison.
!! `variable priority is already defined` || You wrote the type twice for the same name. Remove `int` from the second one.

?? What is the difference between `=` and `==`? || `=` stores a value. `==` checks whether two values are equal.
?? How many times does `for (int i = 0; i < 3; i++)` run? || Three times: when `i` is 0, 1 and 2.

# Java basics: methods
You already wrote one method: `hello()`. Now you will see how methods take input and give output.

## Step 1: A method with input
Add this **below** the closing `}` of `main`, but before the last `}` of the class:

```java
    static void printTicket(int id, String name) {
        System.out.println("Ticket " + id + " from " + name);
    }
```

Then call it inside `main`:

```java
        printTicket(1, "Ravi");
        printTicket(2, "Sita");
```

```text
Ticket 1 from Ravi
Ticket 2 from Sita
```

- `int id, String name` are **parameters**: the input the method needs.
- `void` means the method gives nothing back. It only does something.
- `static` lets `main` call the method directly. You need it only in this practice file.
- You wrote the printing code once and used it twice. That is why methods exist.

## Step 2: A method with output
```java
    static String priorityLabel(int priority) {
        if (priority == 1) {
            return "Urgent";
        }
        return "Normal";
    }
```

Call it in `main` and keep the answer in a variable:

```java
        String label = priorityLabel(1);
        System.out.println(label);
```

- `String` before the name says this method gives back text.
- `return` gives the answer and ends the method immediately. So if the priority is 1, the last line never runs.

## Exercise
Write a method `totalWait` that takes two whole numbers (minutes) and returns their sum. Print the result for 5 and 10.

+++ Show the solution
```java
    static int totalWait(int first, int second) {
        return first + second;
    }
```
In `main`:
```java
        System.out.println(totalWait(5, 10));
```
It prints `15`.
+++

!! `illegal start of expression` || You placed the method inside `main`. Methods cannot be inside other methods. Move it below the `}` that closes `main`.
!! `missing return statement` || The method promises an answer, but some path through it does not return one.

?? What does `void` mean? || The method does not give anything back.
?? In `hello()` from lesson 4, what was the return type, and where did the answer go? || `String`. Spring took the answer and sent it to the browser.

# Java basics: classes and objects
A ticket has an id, a customer name, an issue and a status. Four separate variables per ticket would soon be a mess. A **class** lets you group them.

- A **class** is a blank form. It says what details a ticket has.
- An **object** is one filled-in form. Ravi's ticket is one object, and Sita's is another.

## Step 1: Create the Ticket class
Create a new Java class called `Ticket`:

```java
package com.example.tickets;

public class Ticket {

    private int id;
    private String customerName;
    private String issue;
    private String status;
}
```

These variables are called **fields**. `private` means only code inside `Ticket` can touch them directly.

## Step 2: Generate getters and setters
Other code still needs a controlled way to read and change the fields. A **getter** reads a field. A **setter** changes it.
1. Click on an empty line below `status`, inside the class.
2. Press **Alt+Insert** (Cmd+N on a Mac) and choose **Getter and Setter**.
3. Select all the fields (Ctrl+A) and click **OK**.

IntelliJ writes them for you. The file should now look like this:

```java Ticket.java
package com.example.tickets;

public class Ticket {

    private int id;
    private String customerName;
    private String issue;
    private String status;

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getCustomerName() {
        return customerName;
    }

    public void setCustomerName(String customerName) {
        this.customerName = customerName;
    }

    public String getIssue() {
        return issue;
    }

    public void setIssue(String issue) {
        this.issue = issue;
    }

    public String getStatus() {
        return status;
    }

    public void setStatus(String status) {
        this.status = status;
    }
}
```

In `this.id = id`, `this.id` is the object's own field, and `id` is the value that was passed in.

## Step 3: Create objects
In the `main` method of `Practice`:

```java
        Ticket first = new Ticket();
        first.setId(1);
        first.setCustomerName("Ravi");
        first.setIssue("Call dropped");

        Ticket second = new Ticket();
        second.setId(2);
        second.setCustomerName("Sita");

        System.out.println(first.getCustomerName());
        System.out.println(second.getCustomerName());
        System.out.println(second.getIssue());
```

```text
Ravi
Sita
null
```

- `new Ticket()` creates a fresh, empty form.
- The dot means "belonging to". `first.getCustomerName()` asks the first ticket for its name.
- We never set Sita's issue, so it is `null`. **null means "nothing here"**.

## Exercise
Add a `priority` field (a whole number) to `Ticket`, with a getter and a setter. Set it to 1 on the first ticket and print it.

+++ Show the solution
In `Ticket`:
```java
    private int priority;

    public int getPriority() {
        return priority;
    }

    public void setPriority(int priority) {
        this.priority = priority;
    }
```
In `Practice`:
```java
        first.setPriority(1);
        System.out.println(first.getPriority());
```
Keep this field. The rest of the course uses it.
+++

!! `id has private access in Ticket` || You wrote `first.id`. Use `first.getId()` or `first.setId(1)`.
!! `NullPointerException` || You used the dot on something that is `null`. The message says which variable was empty.

?? What is the difference between a class and an object? || The class is the blank form. An object is one filled-in form made from it with `new`.
?? Why make fields private? || So all changes go through methods. You can later add rules in one place, such as "status cannot be empty".
