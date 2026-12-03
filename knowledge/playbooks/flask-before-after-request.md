title: Run shared logic with Flask's before_request and after_request
keywords: flask before_request, after_request, istek oncesi islem, ortak flask mantigi
1. Register a function with @app.before_request to run code before every view handles a request.
2. Register one with @app.after_request to modify the response after every view returns.
3. Use before_request for tasks like authentication checks that apply across most routes.
4. Use after_request to add common headers to every response in one place.
Pitfalls: raising an exception inside before_request stops the view from ever running, which is sometimes the intended effect but can also hide bugs.
