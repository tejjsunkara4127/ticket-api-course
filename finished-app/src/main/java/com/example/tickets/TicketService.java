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
}
