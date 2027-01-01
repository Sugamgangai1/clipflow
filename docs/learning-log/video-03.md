# Video 03 — Path Parameters, Validation and Error Handling

## Concepts Covered

- **Path parameters:** Used dynamic URL values to retrieve individual content records.
- **Type validation:** Used Python type hints to let FastAPI validate path parameter types automatically.
- **HTTP exceptions:** Used `HTTPException` to return appropriate status codes and error details, including 404 Not Found.
- **Custom exception handlers:** Registered handlers for `StarletteHTTPException` and `RequestValidationError`.
- **API and browser error responses:** Returned JSON errors for API routes and rendered an HTML error page for browser routes.
- **Dynamic URL generation:** Used `url_for()` to generate links to individual content pages and dashboard navigation.

## ClipFlow Implementation

- Added `GET /api/content/{content_id}` to retrieve an individual content record as JSON.
- Added `GET /content/{content_id}` to display an individual content detail page.
- Connected dashboard content titles to their corresponding detail pages.
- Created a reusable `error.html` template extending `base.html`.
- Implemented custom HTTP exception handling for API and browser requests.
- Implemented custom request validation error handling.
- Tested successful retrieval, missing content (404), and invalid path parameter types (422).
- Added a light/dark theme toggle with browser-side preference persistence.

## Key Learnings

- Path parameters allow endpoints to identify and retrieve specific resources.
- FastAPI validates typed path parameters before executing the endpoint.
- Exceptions interrupt normal endpoint execution and are handled by registered exception handlers.
- `RequestValidationError` and HTTP exceptions represent different kinds of errors and require different handling.
- The same error can be presented differently depending on whether the request comes from an API consumer or a browser.

## Project Outcome

ClipFlow now supports individual content retrieval, detail pages, dynamic navigation, and custom error responses for both API and browser requests.

**Status:** Completed