# ML Assessment - Question 2

## Question

KeaBuilder uses a Node.js backend. How would you serve an ML model in production?

## Answer

I would keep the Node.js backend as the main product API and serve the ML model as a separate inference service.

### Production Setup

- Node.js handles authentication, business logic, rate limits, and request validation
- ML model runs in a separate Python service such as FastAPI or Flask
- Node.js calls the ML service over HTTP or gRPC
- For slow jobs, Node.js pushes requests to a queue and returns a job id
- Results are stored in the database or cache and sent back to the UI by polling or WebSocket

### Typical Stack

- `Node.js`: main app/backend
- `FastAPI` or `Flask`: model inference service
- `Redis` or `RabbitMQ`: queue
- `Postgres`: prediction metadata
- `Docker`: packaging
- `AWS/GCP`: deployment

This keeps the ML layer scalable and independent without forcing model code directly inside the Node.js app.
