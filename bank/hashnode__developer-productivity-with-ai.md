# Developer productivity with AI

# How I Actually Use AI in My Daily Development Workflow (Without the Hype)

I spent an eight-hour shift tracking every line of code I wrote while implementing a resilient webhook delivery service in Go. The service needed exponential backoff, dead-letter queues, signature verification, and full Prometheus metrics. 

Instead of letting an assistant autocomplete whole files blindly, I systematically tested where an AI model saved time and where it actively created technical debt. 

The takeaway was clear: AI doesn't replace the mental architecture of engineering. It functions best as an ultra-fast, slightly careless junior developer sitting beside you. If you know how to direct it and verify its output, it cuts hours off mechanical tasks. If you trust it blindly, you spend double that saved time debugging edge cases in production.

Here is the exact setup, workflow, and boundaries I rely on daily.

---

## 1. High-Leverage Boilerplate: Table-Driven Tests

Writing test cases manually is essential, but generating repetitive structural scaffolding is an inefficient use of deep focus. This is where I see the highest return on investment.

When writing unit tests in Go, I design the first two test cases myself to establish the exact structure, assertion libraries, and mock interfaces. Once the pattern is set, I feed the struct and the function signature to the model.

### The Input Pattern

```go
// My function signature:
func DispatchWebhook(ctx context.Context, client HTTPClient, payload WebhookPayload, secret string) (*DeliveryResult, error)

// Target test structure:
func TestDispatchWebhook(t
