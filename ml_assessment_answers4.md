# ML Assessment - Question 4

## Question

If ML responses are slow, what is one way to handle this in the UI?

## Answer

One practical approach is to make the request asynchronous and show a non-blocking loading state.

Example:

- user submits request
- UI immediately shows `Processing...`
- backend returns a job id
- UI polls for completion or listens for updates
- when the result is ready, the UI replaces the loader with the final response

This avoids freezing the page and gives the user clear feedback that work is in progress.
