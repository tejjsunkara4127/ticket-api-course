package com.example.tickets;

import java.util.List;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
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
    public long count() {
        return service.count();
    }

    @PutMapping("/tickets/{id}/close")
    public Ticket close(@PathVariable int id) {
        return service.close(id);
    }

    @PutMapping("/tickets/{id}/reopen")
    public Ticket reopen(@PathVariable int id) {
        return service.reopen(id);
    }

    @DeleteMapping("/tickets/{id}")
    public void delete(@PathVariable int id) {
        service.delete(id);
    }

    @PutMapping("/tickets/{id}/assign/{agentName}")
    public Ticket assign(@PathVariable int id, @PathVariable String agentName) {
        return service.assign(id, agentName);
    }

    @GetMapping("/tickets/agent/{agentName}")
    public List<Ticket> getByAgent(@PathVariable String agentName) {
        return service.getByAgent(agentName);
    }
}
