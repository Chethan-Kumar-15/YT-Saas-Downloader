# Security Policy

This project implements several security measures by default:

- Input sanitization and URL validation for YouTube domains only
- Rate limiting (in-memory and Redis-ready implementations)
- Command injection prevention by avoiding shell=True and sanitizing inputs
- File name sanitization to prevent directory traversal
- Secure headers (CSP, XSS protection, X-Frame-Options, etc.)

If you discover a vulnerability, please open an issue or contact the maintainers. Provide steps to reproduce and an example payload.