title: A web app with Node.js and Express
keywords: express, node web app, javascript server, npm start, web uygulaması node
1. Create a project with npm init -y and npm install express.
2. Serve static files with express.static and define routes; listen on a port from an environment variable.
3. Run with node index.js; make a systemd service with WorkingDirectory and Restart=on-failure.
4. Test with curl and in Chromium.
Pitfalls: listening on all interfaces without need; crashing on unhandled errors.
