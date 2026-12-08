# HTTP Debugging · Synthetic case study

> This is a fictional local example. It does not target a real service and contains no credentials.

## Problem

A client submits a JSON payload to an endpoint but receives **415 Unsupported Media Type**.

### Incorrect request

```http
POST /api/demo/claims HTTP/1.1
Host: localhost:8000
Accept: application/json

{"task_id":"demo-104","status":"complete"}
```

The request body is JSON, but the client did not declare its media type.

## Correction

```http
POST /api/demo/claims HTTP/1.1
Host: localhost:8000
Accept: application/json
Content-Type: application/json

{"task_id":"demo-104","status":"complete"}
```

## Expected result from the fictional endpoint

```http
HTTP/1.1 201 Created
Content-Type: application/json

{"ok":true,"claim_id":"demo-104"}
```

## Findings

1. **Cause:** missing `Content-Type: application/json`.
2. **Fix:** declare the request body's media type.
3. **Validation:** confirm the endpoint returns the documented success status and JSON response.
4. **Security:** never share live passwords, session cookies, API keys or private tokens for a review.

This example demonstrates a basic request review. Real debugging also checks the actual method, URL, redirects, cookies, CSRF requirements, response body and server-side expectations.
