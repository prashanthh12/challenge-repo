# Networking Basics: DNS, TCP/IP & HTTP

## 1. DNS (Domain Name System)

DNS translates human-readable domain names (e.g., `example.com`) into IP addresses that computers use to communicate.

- The browser or operating system checks its DNS cache first.
- If needed, a recursive DNS resolver checks its cache or queries root, TLD (`.com`) and authoritative DNS servers.
- The resolved IP address is returned and cached according to its TTL (Time to Live).

## 2. TCP/IP (Transmission Control Protocol / Internet Protocol)

TCP/IP is a suite of networking protocols used for communication over the internet.

| Protocol | Responsibility |
| --- | --- |
| IP | Addresses and routes packets between devices. |
| TCP | Provides reliable, ordered delivery of bytes using acknowledgements and retransmission. |

TCP establishes a connection through a three-way handshake: `SYN → SYN-ACK → ACK`.

## 3. HTTP Request Lifecycle

HTTP (Hypertext Transfer Protocol) defines how clients and servers exchange requests and responses. HTTPS secures HTTP communication using TLS.

When a user visits `https://example.com` over HTTP/1.1 or HTTP/2 with a new connection:

```mermaid
sequenceDiagram
    participant C as Browser (Client)
    participant D as DNS Resolver
    participant S as Web Server
    C->>D: Resolve example.com (if not cached)
    D-->>C: Return IP address
    C->>S: SYN
    S-->>C: SYN-ACK
    C->>S: ACK
    C->>S: TLS handshake begins
    S-->>C: TLS handshake completes (simplified)
    C->>S: HTTPS GET /
    Note over S: Process request
    S-->>C: HTTP response (200 OK, headers, body)
    Note over C: Parse HTML, fetch resources, render page
```

1. **DNS resolution:** Find the server's IP address.
2. **TCP connection:** Establish a reliable connection, typically on port 443 for HTTPS.
3. **TLS handshake:** Verify the server certificate and establish encryption keys.
4. **HTTP request:** Send the method, path, headers and an optional body.
5. **Server processing:** Execute application logic and access a database if required.
6. **HTTP response:** Receive a status code, headers and an optional body.
7. **Rendering:** The browser parses HTML and fetches any additional resources needed.

Connections may be reused, and cached resources can avoid some steps. HTTP/3 uses QUIC over UDP instead of TCP.

## Key Takeaway

DNS finds the destination, IP routes packets, TCP provides reliable delivery, TLS secures communication, and HTTP defines the request-response exchange.
