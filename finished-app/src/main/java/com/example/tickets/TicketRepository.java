package com.example.tickets;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

public interface TicketRepository extends JpaRepository<Ticket, Integer> {

    List<Ticket> findByStatus(String status);

    List<Ticket> findByAgentName(String agentName);
}
